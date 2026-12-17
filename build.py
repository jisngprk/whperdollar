#!/usr/bin/env python3
"""WhPerDollar static site builder (Python standard library only).

Reads data/products.csv (schema: data/README.md) and writes static HTML to site/.
Usage:
    python3 build.py                                  # real data
    python3 build.py --csv data/fixture.csv --now 2026-12-17T15:00:00Z   # test data
"""
import argparse
import csv
import html
import os
import re
import sys
from datetime import datetime, timedelta, timezone

BASE_URL = "https://whperdollar.com"
USABLE_FACTOR = 0.85          # AC inverter efficiency assumption (see methodology page)
STALE_AFTER = timedelta(hours=72)
HIDE_AFTER = timedelta(days=7)

USE_CASES = [
    {
        "slug": "refrigerator",
        "name": "Refrigerator",
        "title": "Power Stations for a Refrigerator, Ranked by $ per Usable Wh",
        "avg_w": 100,
        "surge_w": 1200,
        "target_h": 12,
        "assumption": (
            "A typical full-size fridge draws 100-200 W while the compressor runs and "
            "cycles on and off, averaging roughly 100 W over a day. Compressor startup "
            "surge is commonly 3-5x running draw. We assume 100 W average, a 1,200 W "
            "startup requirement, and a 12-hour target (overnight plus a margin). "
            "Your fridge may differ a lot: check the nameplate inside the door and, if "
            "you can, measure it with a plug-in watt meter for 24 hours."
        ),
        "safety": (
            "Runtime estimates are planning numbers, not guarantees. Keep the fridge "
            "door closed during an outage, and do not rely on these estimates for "
            "medication storage without a thermometer and a backup plan."
        ),
    },
    {
        "slug": "cpap",
        "name": "CPAP",
        "title": "Power Stations for CPAP, Ranked by $ per Usable Wh",
        "avg_w": 50,
        "surge_w": 200,
        "target_h": 8,
        "assumption": (
            "A CPAP without heated humidification typically draws 30-60 W; heated "
            "humidifier and heated tube can push that to 60-90 W. We assume 50 W "
            "average (no heated humidification), a 200 W startup requirement, and an "
            "8-hour target (one night). Turning off heated humidification usually "
            "extends runtime more than any other single change. DC converter cables "
            "sold by CPAP makers skip the inverter loss and run longer than the AC "
            "estimates here."
        ),
        "safety": (
            "This is not medical advice and these are not guaranteed runtimes. Test "
            "your exact setup at home before relying on it during an outage or while "
            "traveling, and keep a second charged battery if therapy interruption is "
            "dangerous for you."
        ),
    },
    {
        "slug": "router-nas",
        "name": "Router + NAS",
        "title": "Power Stations for Router and NAS Backup, Ranked by $ per Usable Wh",
        "avg_w": 25,
        "surge_w": 100,
        "target_h": 24,
        "assumption": (
            "A home router draws about 5-15 W. A 2-bay NAS with spinning drives draws "
            "roughly 15-35 W depending on drive activity. We assume 25 W combined, a "
            "100 W startup requirement, and a 24-hour target. If you only need the "
            "router, divide the load by about three and runtimes roughly triple."
        ),
        "safety": (
            "A power station is not a UPS unless its switchover time is fast enough "
            "for your equipment; switchover figures are listed on each model page "
            "where the manufacturer publishes them. Shut a NAS down cleanly before "
            "the battery runs out to avoid filesystem damage."
        ),
    },
    {
        "slug": "furnace-blower",
        "name": "Furnace Blower",
        "title": "Power Stations for a Gas Furnace Blower, Ranked by $ per Usable Wh",
        "avg_w": 350,
        "surge_w": 1500,
        "target_h": 8,
        "assumption": (
            "A gas furnace burns gas for heat but needs electricity for the blower, "
            "controls, and igniter. Blower draw ranges from about 300 W (modern ECM "
            "motors) to 800 W or more (older PSC motors), and it cycles with the "
            "thermostat. We assume 350 W average while heating, a 1,500 W startup "
            "requirement, and an 8-hour target. The motor nameplate inside the "
            "furnace cabinet is the number to trust; a clamp meter reading while it "
            "runs is better."
        ),
        "safety": (
            "Never backfeed a house panel through a dryer outlet or similar. If you "
            "want to power a hardwired furnace, that requires a transfer switch or "
            "interlock installed by an electrician. Carbon monoxide detectors should "
            "have working batteries independent of any backup setup."
        ),
    },
    {
        "slug": "sump-pump",
        "name": "Sump Pump",
        "title": "Power Stations for a Sump Pump, Ranked by $ per Usable Wh",
        "avg_w": 150,
        "surge_w": 2200,
        "target_h": 12,
        "assumption": (
            "A 1/3 HP sump pump draws roughly 700-900 W while running and can surge "
            "to 2,000 W or more at startup, but it only runs in short bursts. Runtime "
            "depends almost entirely on how often it cycles, which depends on water "
            "inflow. We assume a 2,200 W startup requirement and 150 W average draw "
            "(pump running about 20% of the time) over a 12-hour target. In heavy "
            "inflow the same battery can last a fraction of that."
        ),
        "safety": (
            "Flooding can damage a home in under an hour of heavy inflow. A power "
            "station estimate is not flood protection: a dedicated battery backup "
            "sump system with its own pump and alarm, plus a high-water alarm, is "
            "the safer setup. Check your pump's nameplate amps and multiply by 120 "
            "for running watts before trusting any table, including this one."
        ),
    },
]

DISCLOSURE_SHORT = (
    "Disclosure: links to brand stores may be affiliate links. If you buy through "
    "one, we may earn a commission at no extra cost to you. Rankings are computed "
    "from the numbers on this page, not from commission rates. "
    '<a href="/disclosure/">Full disclosure</a>.'
)


def esc(value):
    return html.escape("" if value is None else str(value), quote=True)


def parse_float(value):
    try:
        return float(str(value).strip().replace(",", "").replace("$", ""))
    except (ValueError, AttributeError):
        return None


def parse_bool(value):
    if value is None:
        return None
    v = str(value).strip().lower()
    if v in ("true", "yes", "y", "1"):
        return True
    if v in ("false", "no", "n", "0"):
        return False
    return None


def parse_time(value):
    if not value:
        return None
    v = str(value).strip()
    try:
        dt = datetime.fromisoformat(v.replace("Z", "+00:00"))
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def slugify(text, fallback="model"):
    s = re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")
    return s or fallback


class Product:
    def __init__(self, row, now):
        self.raw = row
        self.model_id = (row.get("model_id") or "").strip()
        self.brand = (row.get("brand") or "").strip()
        self.model = (row.get("model") or "").strip()
        self.name = f"{self.brand} {self.model}".strip()
        self.slug = slugify(self.model_id or self.name)
        self.capacity_wh = parse_float(row.get("capacity_wh"))
        self.chemistry = (row.get("chemistry") or "").strip()
        self.ac_continuous_w = parse_float(row.get("ac_continuous_w"))
        self.ac_surge_w = parse_float(row.get("ac_surge_w"))
        self.solar_input_w = parse_float(row.get("solar_input_w"))
        self.ac_charge_w = parse_float(row.get("ac_charge_w"))
        self.expandable = parse_bool(row.get("expandable"))
        self.max_expanded_wh = parse_float(row.get("max_expanded_wh"))
        self.weight_lb = parse_float(row.get("weight_lb"))
        self.cycle_life = parse_float(row.get("cycle_life"))
        self.cycle_life_to_pct = parse_float(row.get("cycle_life_to_pct"))
        self.warranty_years = parse_float(row.get("warranty_years"))
        self.ups_switchover_ms = parse_float(row.get("ups_switchover_ms"))
        self.price_usd = parse_float(row.get("price_usd"))
        self.price_source = (row.get("price_source") or "").strip()
        self.price_url = (row.get("price_url") or "").strip()
        self.price_checked_at = parse_time(row.get("price_checked_at"))
        self.in_stock = parse_bool(row.get("in_stock"))
        self.affiliate_url = (row.get("affiliate_url") or "").strip()
        self.notes = (row.get("notes") or "").strip()

        # Price freshness state: fresh / stale (>72h) / hidden (>7d or unknown date)
        if self.price_usd is None:
            self.price_state = "hidden"
        elif self.price_checked_at is None:
            self.price_state = "hidden"
        else:
            age = now - self.price_checked_at
            if age > HIDE_AFTER:
                self.price_state = "hidden"
            elif age > STALE_AFTER:
                self.price_state = "stale"
            else:
                self.price_state = "fresh"
        self.price_visible = self.price_state != "hidden" and self.price_usd is not None

        # Derived metrics (price-derived ones only when price is visible)
        self.usable_wh = self.capacity_wh * USABLE_FACTOR if self.capacity_wh else None
        self.usd_per_usable_wh = (
            self.price_usd / self.usable_wh
            if self.price_visible and self.usable_wh else None
        )
        self.wh_per_usd = (
            self.capacity_wh / self.price_usd
            if self.price_visible and self.capacity_wh else None
        )
        self.lifetime_usd_per_kwh = (
            self.price_usd / ((self.capacity_wh / 1000.0) * self.cycle_life)
            if self.price_visible and self.capacity_wh and self.cycle_life else None
        )

    @property
    def store_url(self):
        return self.affiliate_url or self.price_url

    def runtime_h(self, avg_w):
        if not self.usable_wh or not avg_w:
            return None
        return self.usable_wh / avg_w

    def passes_surge(self, surge_w):
        return self.ac_surge_w is not None and self.ac_surge_w >= surge_w


def load_products(csv_path, now):
    products, warnings = [], []
    if not os.path.exists(csv_path):
        return products, [f"CSV not found: {csv_path} (building empty site)"]
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        lines = [ln for ln in f if not ln.lstrip().startswith("#")]
    reader = csv.DictReader(lines)
    seen_slugs = set()
    for i, row in enumerate(reader, start=2):
        if not row or not any((v or "").strip() for v in row.values()):
            continue
        p = Product(row, now)
        if not p.name:
            warnings.append(f"row {i}: missing brand/model, skipped")
            continue
        if p.slug in seen_slugs:
            warnings.append(f"row {i}: duplicate slug {p.slug}, skipped")
            continue
        seen_slugs.add(p.slug)
        if p.price_usd is not None and p.price_checked_at is None:
            warnings.append(f"{p.slug}: price without price_checked_at, price hidden")
        products.append(p)
    # Default ranking: $/usable Wh ascending, hidden-price models last.
    products.sort(key=lambda p: (p.usd_per_usable_wh is None,
                                 p.usd_per_usable_wh or 0, p.name.lower()))
    return products, warnings


# ---------- formatting helpers ----------

def fmt_money(v):
    return f"${v:,.0f}" if v is not None else "—"


def fmt_num(v, digits=0):
    if v is None:
        return "—"
    return f"{v:,.{digits}f}"


def fmt_hours(h):
    if h is None:
        return "—"
    if h < 1:
        return f"{h * 60:.0f} min"
    return f"{h:.1f} h"


def checked_label(p):
    if p.price_checked_at is None:
        return "not checked"
    return p.price_checked_at.strftime("%Y-%m-%d %H:%M UTC")


def price_cell(p):
    url = esc(p.store_url)
    if not p.price_visible:
        label = "Check price"
        if url:
            return (f'<a class="btn" href="{url}" rel="sponsored nofollow noopener" '
                    f'target="_blank">{label}</a>'
                    f'<div class="sub">price not verified in 7 days</div>')
        return '<span class="muted">Check price</span>'
    badge = ' <span class="badge stale">stale</span>' if p.price_state == "stale" else ""
    stock = (' <span class="badge oos">out of stock</span>'
             if p.in_stock is False else "")
    price = fmt_money(p.price_usd)
    if url:
        main = (f'<a class="price" href="{url}" rel="sponsored nofollow noopener" '
                f'target="_blank">{price}</a>')
    else:
        main = f'<span class="price">{price}</span>'
    source = esc(p.price_source) if p.price_source else "brand store"
    return (f"{main}{badge}{stock}"
            f'<div class="sub">{source} · checked {checked_label(p)}</div>')


def data_attrs(p):
    def num(v):
        return "" if v is None else f"{v:.6g}"
    return (
        f'data-brand="{esc(p.brand.lower())}" '
        f'data-capacity="{num(p.capacity_wh)}" '
        f'data-price="{num(p.price_usd if p.price_visible else None)}" '
        f'data-expandable="{1 if p.expandable else 0}" '
        f'data-stock="{1 if p.in_stock else 0}" '
        f'data-name="{esc(p.name.lower())}"'
    )


def sort_value(v):
    return "" if v is None else f"{v:.6g}"


CSS = """
:root{--bg:#fff;--fg:#1a1d21;--muted:#5b6470;--line:#dfe3e8;--card:#f6f8fa;
--accent:#0b5cad;--badge:#fff3cd;--badge-fg:#664d03;--oos:#f8d7da;--oos-fg:#842029}
@media (prefers-color-scheme:dark){:root{--bg:#12161b;--fg:#e6eaef;--muted:#9aa6b2;
--line:#2a323c;--card:#1a2129;--accent:#6cb3f5;--badge:#4d3f07;--badge-fg:#ffe69c;
--oos:#4d1a20;--oos-fg:#f1aeb5}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);
font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px 48px}
header{border-bottom:1px solid var(--line);margin-bottom:20px}
header .wrap{padding-top:14px;padding-bottom:12px;display:flex;flex-wrap:wrap;
gap:8px 20px;align-items:baseline}
.logo{font-weight:700;font-size:20px;color:var(--fg);text-decoration:none}
.logo span{color:var(--accent)}
nav{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:14px}
nav a{color:var(--muted);text-decoration:none}
nav a:hover{color:var(--accent);text-decoration:underline}
h1{font-size:26px;line-height:1.25;margin:8px 0 10px}
h2{font-size:19px;margin:28px 0 8px}
p{margin:8px 0}
.lede{color:var(--muted);max-width:72ch}
.disclosure{font-size:13px;color:var(--muted);background:var(--card);
border:1px solid var(--line);border-radius:6px;padding:8px 12px;margin:14px 0}
.fixture-banner{background:var(--oos);color:var(--oos-fg);font-weight:700;
text-align:center;padding:10px}
.filters{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:end;margin:16px 0 10px;
font-size:14px}
.filters label{display:flex;flex-direction:column;gap:3px;color:var(--muted)}
.filters select,.filters input{font:inherit;color:var(--fg);background:var(--bg);
border:1px solid var(--line);border-radius:6px;padding:6px 8px}
.filters .check{flex-direction:row;align-items:center;gap:6px;padding-bottom:7px}
.count{color:var(--muted);font-size:14px;margin:6px 0}
.table-scroll{overflow-x:auto;border:1px solid var(--line);border-radius:8px}
table{border-collapse:collapse;width:100%;min-width:920px;font-size:14px}
th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:right;
white-space:nowrap;vertical-align:top}
th{background:var(--card);font-weight:600}
th:first-child,td:first-child,th:nth-child(2),td:nth-child(2){text-align:left}
tbody tr:hover{background:var(--card)}
th button{font:inherit;font-weight:600;background:none;border:0;color:inherit;
cursor:pointer;padding:0}
th button:hover{color:var(--accent)}
th .arrow{font-size:11px;color:var(--accent)}
td .sub{font-size:12px;color:var(--muted);white-space:normal;max-width:220px}
.model-name{font-weight:600;color:var(--fg);text-decoration:none}
.model-name:hover{color:var(--accent);text-decoration:underline}
.price{font-weight:700;color:var(--accent);text-decoration:none}
.btn{display:inline-block;border:1px solid var(--accent);color:var(--accent);
border-radius:6px;padding:3px 10px;text-decoration:none;font-weight:600}
.badge{font-size:11px;font-weight:700;border-radius:4px;padding:1px 5px;
background:var(--badge);color:var(--badge-fg);vertical-align:middle}
.badge.oos{background:var(--oos);color:var(--oos-fg)}
.badge.ok{background:var(--card);color:var(--muted);border:1px solid var(--line)}
.muted{color:var(--muted)}
.spec{max-width:640px}
.spec table{min-width:0}
.spec th,.spec td{text-align:left}
.spec th{width:46%}
.assump{background:var(--card);border:1px solid var(--line);border-radius:8px;
padding:12px 16px;margin:14px 0}
.assump ul{margin:6px 0;padding-left:20px}
footer{border-top:1px solid var(--line);margin-top:40px;padding-top:16px;
font-size:13px;color:var(--muted)}
footer a{color:var(--muted)}
.empty{border:1px dashed var(--line);border-radius:8px;padding:28px;text-align:center;
color:var(--muted)}
code{background:var(--card);padding:1px 5px;border-radius:4px}
"""

JS = """
(function(){
  var table=document.getElementById('ranking');
  if(!table) return;
  var tbody=table.tBodies[0];
  var rows=Array.prototype.slice.call(tbody.rows);
  var countEl=document.getElementById('row-count');
  var fCap=document.getElementById('f-capacity');
  var fBudget=document.getElementById('f-budget');
  var fBrand=document.getElementById('f-brand');
  var fExp=document.getElementById('f-expandable');
  var fStock=document.getElementById('f-stock');
  var fSearch=document.getElementById('f-search');
  function applyFilters(){
    var cap=fCap.value, budget=parseFloat(fBudget.value),
        brand=fBrand.value, exp=fExp.checked, stock=fStock.checked,
        q=(fSearch.value||'').toLowerCase(), shown=0;
    rows.forEach(function(r){
      var c=parseFloat(r.dataset.capacity), p=parseFloat(r.dataset.price), ok=true;
      if(cap){var parts=cap.split('-'), lo=parseFloat(parts[0]),
              hi=parts[1]?parseFloat(parts[1]):Infinity;
              if(!(c>=lo&&c<hi)) ok=false;}
      if(!isNaN(budget)&&!(p<=budget)) ok=false;
      if(brand&&r.dataset.brand!==brand) ok=false;
      if(exp&&r.dataset.expandable!=='1') ok=false;
      if(stock&&r.dataset.stock!=='1') ok=false;
      if(q&&r.dataset.name.indexOf(q)===-1) ok=false;
      r.style.display=ok?'':'none';
      if(ok) shown++;
    });
    if(countEl) countEl.textContent='Showing '+shown+' of '+rows.length+' models';
  }
  [fCap,fBudget,fBrand,fExp,fStock].forEach(function(el){
    el.addEventListener('change',applyFilters);});
  fSearch.addEventListener('input',applyFilters);
  var sortState={};
  table.querySelectorAll('th button[data-sort]').forEach(function(btn){
    btn.addEventListener('click',function(){
      var idx=parseInt(btn.dataset.sort,10), type=btn.dataset.type||'num';
      var dir=sortState[idx]==='asc'?'desc':'asc';
      sortState={}; sortState[idx]=dir;
      table.querySelectorAll('.arrow').forEach(function(a){a.textContent='';});
      btn.querySelector('.arrow').textContent=dir==='asc'?' \\u25B2':' \\u25BC';
      var sorted=rows.slice().sort(function(a,b){
        var av=a.cells[idx].dataset.v, bv=b.cells[idx].dataset.v;
        var aEmpty=(av===''||av===undefined), bEmpty=(bv===''||bv===undefined);
        if(aEmpty&&bEmpty) return 0;
        if(aEmpty) return 1;           // missing values always last
        if(bEmpty) return -1;
        var cmp=type==='text'?String(av).localeCompare(String(bv))
                             :parseFloat(av)-parseFloat(bv);
        return dir==='asc'?cmp:-cmp;
      });
      sorted.forEach(function(r){tbody.appendChild(r);});
      rows=sorted;
    });
  });
  applyFilters();
})();
"""


def page_shell(title, description, path, body, fixture=False, extra_head=""):
    canonical = BASE_URL + path
    robots = '<meta name="robots" content="noindex">\n' if fixture else ""
    banner = ('<div class="fixture-banner">FIXTURE DATA — fake models for build '
              'testing. Do not publish.</div>') if fixture else ""
    nav_use = "".join(
        f'<a href="/for/{uc["slug"]}/">For {esc(uc["name"])}</a>' for uc in USE_CASES)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="impact-site-verification" value="5e4c48a9-8bf0-4870-bcf7-b83c0d359e5e">
<meta name="fo-verify" content="a63371e6-df7e-4b55-b4a0-ea5c6bfb82a5">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="WhPerDollar">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
{robots}<link rel="stylesheet" href="/style.css">
{extra_head}</head>
<body>
{banner}
<header><div class="wrap">
<a class="logo" href="/">Wh<span>Per</span>Dollar</a>
<nav>
<a href="/">Ranking</a>
{nav_use}
<a href="/methodology/">Methodology</a>
<a href="/disclosure/">Disclosure</a>
</nav>
</div></header>
<main class="wrap">
{body}
<footer>
<p>{DISCLOSURE_SHORT}</p>
<p>Prices are from manufacturer brand stores and are shown with the time they were
last checked. Prices change often; the store page is the final word. Specs come
from manufacturer spec sheets. We do not hands-on test these products — see
<a href="/methodology/">methodology</a>.</p>
<p>© WhPerDollar · <a href="/sitemap.xml">Sitemap</a></p>
</footer>
</main>
<script src="/app.js" defer></script>
</body>
</html>
"""


def ranking_table(products, columns_extra=None, start_rank=1):
    """columns_extra: optional (header, cell_fn) inserted after Model column."""
    headers = ["#", "Model"]
    if columns_extra:
        headers.append(columns_extra[0])
    headers += ["Price (brand store)", "$ / usable Wh", "Wh / $",
                "Lifetime $ / kWh", "Capacity", "Usable Wh", "AC output",
                "Weight", "Warranty", "Expandable"]
    text_cols = {1}
    ths = []
    for i, h in enumerate(headers):
        if i == 0:
            ths.append("<th>#</th>")
        else:
            t = "text" if i in text_cols else "num"
            ths.append(f'<th><button type="button" data-sort="{i}" data-type="{t}">'
                       f'{esc(h)} <span class="arrow"></span></button></th>')
    rows = []
    for rank, p in enumerate(products, start=start_rank):
        cells = [f'<td data-v="{rank}">{rank}</td>']
        chem = f'<div class="sub">{esc(p.chemistry)}</div>' if p.chemistry else ""
        cells.append(
            f'<td data-v="{esc(p.name.lower())}">'
            f'<a class="model-name" href="/models/{p.slug}/">{esc(p.name)}</a>{chem}</td>')
        if columns_extra:
            cells.append(columns_extra[1](p))
        cells.append(f'<td data-v="{sort_value(p.price_usd if p.price_visible else None)}">'
                     f'{price_cell(p)}</td>')
        cells.append(f'<td data-v="{sort_value(p.usd_per_usable_wh)}">'
                     f'{"$" + format(p.usd_per_usable_wh, ".3f") if p.usd_per_usable_wh else "—"}</td>')
        cells.append(f'<td data-v="{sort_value(p.wh_per_usd)}">'
                     f'{format(p.wh_per_usd, ".2f") if p.wh_per_usd else "—"}</td>')
        cells.append(f'<td data-v="{sort_value(p.lifetime_usd_per_kwh)}">'
                     f'{"$" + format(p.lifetime_usd_per_kwh, ".3f") if p.lifetime_usd_per_kwh else "—"}</td>')
        cells.append(f'<td data-v="{sort_value(p.capacity_wh)}">{fmt_num(p.capacity_wh)} Wh</td>')
        cells.append(f'<td data-v="{sort_value(p.usable_wh)}">{fmt_num(p.usable_wh)} Wh</td>')
        ac = "—"
        if p.ac_continuous_w:
            ac = f"{fmt_num(p.ac_continuous_w)} W"
            if p.ac_surge_w:
                ac += f'<div class="sub">surge {fmt_num(p.ac_surge_w)} W</div>'
        cells.append(f'<td data-v="{sort_value(p.ac_continuous_w)}">{ac}</td>')
        cells.append(f'<td data-v="{sort_value(p.weight_lb)}">'
                     f'{fmt_num(p.weight_lb, 1) + " lb" if p.weight_lb else "—"}</td>')
        cells.append(f'<td data-v="{sort_value(p.warranty_years)}">'
                     f'{fmt_num(p.warranty_years) + " yr" if p.warranty_years else "—"}</td>')
        exp = "—"
        if p.expandable is True:
            exp = "Yes"
            if p.max_expanded_wh:
                exp += f'<div class="sub">to {fmt_num(p.max_expanded_wh)} Wh</div>'
        elif p.expandable is False:
            exp = "No"
        cells.append(f'<td data-v="{1 if p.expandable else 0}">{exp}</td>')
        rows.append(f'<tr {data_attrs(p)}>' + "".join(cells) + "</tr>")
    return ('<div class="table-scroll"><table id="ranking"><thead><tr>'
            + "".join(ths) + "</tr></thead><tbody>"
            + "".join(rows) + "</tbody></table></div>")


def filters_html(products):
    brands = sorted({p.brand for p in products if p.brand})
    brand_opts = '<option value="">All brands</option>' + "".join(
        f'<option value="{esc(b.lower())}">{esc(b)}</option>' for b in brands)
    return f"""
<div class="filters">
<label>Capacity
<select id="f-capacity">
<option value="">All sizes</option>
<option value="0-750">Under 750 Wh</option>
<option value="750-1500">750–1,500 Wh</option>
<option value="1500-2500">1,500–2,500 Wh</option>
<option value="2500-">Over 2,500 Wh</option>
</select></label>
<label>Max budget (USD)
<input id="f-budget" type="number" min="0" step="50" placeholder="Any"></label>
<label>Brand
<select id="f-brand">{brand_opts}</select></label>
<label>Search
<input id="f-search" type="search" placeholder="Model name"></label>
<label class="check"><input id="f-stock" type="checkbox" checked> In stock only</label>
<label class="check"><input id="f-expandable" type="checkbox"> Expandable only</label>
</div>
<p class="count" id="row-count"></p>
"""


def build_home(products, fixture):
    n = len(products)
    priced = sum(1 for p in products if p.price_visible)
    body = f"""
<h1>Portable Power Stations Ranked by Watt-Hours per Dollar</h1>
<p class="lede">Every model below is ranked by <strong>$ per usable Wh</strong> —
the brand-store price divided by the energy you can actually pull through the AC
outlets (rated capacity × 0.85, see <a href="/methodology/">methodology</a>).
Wh per dollar and lifetime cost per kWh are shown alongside, because the cheapest
battery to buy is not always the cheapest to own. {n} models tracked,
{priced} with a price verified in the last 7 days.</p>
<p class="lede">Buying for a specific load? Start from the use case instead:
{", ".join(f'<a href="/for/{uc["slug"]}/">{esc(uc["name"].lower())}</a>' for uc in USE_CASES)}.
Those pages drop models that cannot handle the startup surge and estimate runtime.</p>
<div class="disclosure">{DISCLOSURE_SHORT}</div>
"""
    if products:
        body += filters_html(products) + ranking_table(products)
        body += """
<p class="muted">Click a column header to sort. Models whose price has not been
verified within 7 days show "Check price" and sort last; their price-derived
columns are hidden rather than shown stale. "Stale" means the price was checked
more than 72 hours ago.</p>
"""
    else:
        body += '<div class="empty">No models in the dataset yet. Check back soon.</div>'
    return page_shell(
        "Power Station $ per Wh Ranking — WhPerDollar",
        "Portable power stations ranked by dollars per usable watt-hour, with "
        "brand-store prices, lifetime cost per kWh, and use-case runtime estimates "
        "for refrigerators, CPAP, routers, furnace blowers, and sump pumps.",
        "/", body, fixture)


def build_use_case(uc, products, fixture):
    passing = [p for p in products if p.passes_surge(uc["surge_w"])]
    excluded = len(products) - len(passing)
    meets, short = [], []
    for p in passing:
        rt = p.runtime_h(uc["avg_w"])
        (meets if rt is not None and rt >= uc["target_h"] else short).append(p)

    def runtime_cell(p):
        rt = p.runtime_h(uc["avg_w"])
        badge = (' <span class="badge ok">meets target</span>'
                 if rt is not None and rt >= uc["target_h"] else "")
        return (f'<td data-v="{sort_value(rt)}"><strong>{fmt_hours(rt)}</strong>{badge}'
                f'<div class="sub">at {uc["avg_w"]} W average</div></td>')

    body = f"""
<h1>{esc(uc["title"])}</h1>
<div class="assump">
<strong>Assumptions used on this page</strong>
<ul>
<li>Average draw: <strong>{uc["avg_w"]} W</strong></li>
<li>Startup surge requirement: <strong>{fmt_num(uc["surge_w"])} W</strong>
(models with lower rated surge are excluded: {excluded} of {len(products)} tracked)</li>
<li>Runtime target: <strong>{uc["target_h"]} hours</strong></li>
<li>Usable energy = rated capacity × 0.85 (AC inverter loss allowance)</li>
</ul>
<p>{esc(uc["assumption"])}</p>
<p><strong>Safety:</strong> {esc(uc["safety"])}</p>
</div>
<div class="disclosure">{DISCLOSURE_SHORT}</div>
"""
    if meets:
        body += (f"<h2>Meets surge and {uc['target_h']}-hour target "
                 f"({len(meets)} models)</h2>")
        body += ranking_table(meets, columns_extra=("Est. runtime", runtime_cell))
    else:
        body += (f"<h2>Meets surge and {uc['target_h']}-hour target</h2>"
                 '<div class="empty">No tracked model meets both the surge '
                 'requirement and the runtime target under these assumptions.</div>')
    if short:
        body += (f"<h2>Starts it, shorter runtime ({len(short)} models)</h2>"
                 "<p>These clear the startup surge but run less than the target "
                 "under the stated average draw.</p>")
        # Second table: no id=ranking, so filters/sort JS does not attach.
        body += ranking_table(short, columns_extra=("Est. runtime", runtime_cell),
                              start_rank=len(meets) + 1).replace(
                                  'id="ranking"', 'class="ranking-plain"')
    body += """
<p class="muted">Rankings are by $ per usable Wh within each group. Runtime is
usable Wh divided by the assumed average draw; your appliance's real draw is the
number that matters.</p>
"""
    desc = (f"Power stations that can start and run a {uc['name'].lower()} "
            f"({uc['avg_w']} W average, {uc['surge_w']} W surge, {uc['target_h']} h "
            "target), ranked by dollars per usable watt-hour with runtime estimates.")
    return page_shell(uc["title"] + " — WhPerDollar", desc,
                      f"/for/{uc['slug']}/", body, fixture)


def spec_row(label, value):
    return f"<tr><th>{esc(label)}</th><td>{value}</td></tr>"


def build_model(p, fixture):
    rows = []
    rows.append(spec_row("Rated capacity", f"{fmt_num(p.capacity_wh)} Wh"))
    rows.append(spec_row("Usable AC energy (× 0.85)", f"{fmt_num(p.usable_wh)} Wh"))
    if p.chemistry:
        rows.append(spec_row("Battery chemistry", esc(p.chemistry)))
    if p.ac_continuous_w:
        rows.append(spec_row("AC output (continuous)", f"{fmt_num(p.ac_continuous_w)} W"))
    if p.ac_surge_w:
        rows.append(spec_row("AC surge", f"{fmt_num(p.ac_surge_w)} W"))
    if p.solar_input_w:
        rows.append(spec_row("Max solar input", f"{fmt_num(p.solar_input_w)} W"))
    if p.ac_charge_w:
        rows.append(spec_row("AC charging", f"{fmt_num(p.ac_charge_w)} W"))
    if p.expandable is not None:
        exp = "Yes" if p.expandable else "No"
        if p.expandable and p.max_expanded_wh:
            exp += f" (to {fmt_num(p.max_expanded_wh)} Wh)"
        rows.append(spec_row("Expandable", exp))
    if p.weight_lb:
        rows.append(spec_row("Weight", f"{fmt_num(p.weight_lb, 1)} lb"))
    if p.cycle_life:
        cyc = f"{fmt_num(p.cycle_life)} cycles"
        if p.cycle_life_to_pct:
            cyc += f" to {fmt_num(p.cycle_life_to_pct)}% capacity"
        rows.append(spec_row("Rated cycle life", cyc))
    if p.warranty_years:
        rows.append(spec_row("Warranty", f"{fmt_num(p.warranty_years)} years"))
    if p.ups_switchover_ms:
        rows.append(spec_row("UPS switchover", f"{fmt_num(p.ups_switchover_ms)} ms"))
    if p.price_visible:
        rows.append(spec_row("$ / usable Wh", f"${p.usd_per_usable_wh:.3f}"))
        rows.append(spec_row("Wh / $", f"{p.wh_per_usd:.2f}"))
        if p.lifetime_usd_per_kwh:
            rows.append(spec_row("Lifetime $ / kWh",
                                 f"${p.lifetime_usd_per_kwh:.3f}"))
    if p.notes:
        rows.append(spec_row("Notes", esc(p.notes)))

    uc_rows = []
    for uc in USE_CASES:
        if p.passes_surge(uc["surge_w"]):
            rt = p.runtime_h(uc["avg_w"])
            verdict = f"{fmt_hours(rt)} at {uc['avg_w']} W average"
            if rt is not None and rt >= uc["target_h"]:
                verdict += ' <span class="badge ok">meets target</span>'
        else:
            verdict = (f'<span class="muted">surge below {fmt_num(uc["surge_w"])} W '
                       "requirement</span>")
        uc_rows.append(f'<tr><th><a href="/for/{uc["slug"]}/">{esc(uc["name"])}</a></th>'
                       f"<td>{verdict}</td></tr>")

    body = f"""
<h1>{esc(p.name)}</h1>
<div class="disclosure">{DISCLOSURE_SHORT}</div>
<p>{price_cell(p)}</p>
<h2>Specs and computed values</h2>
<div class="spec"><div class="table-scroll"><table>{''.join(rows)}</table></div></div>
<h2>Estimated runtime by use case</h2>
<div class="spec"><div class="table-scroll"><table>{''.join(uc_rows)}</table></div></div>
<p class="muted">Specs are from the manufacturer's published spec sheet. We have
not hands-on tested this unit; runtime figures are arithmetic from rated capacity
using the assumptions on each use-case page. Price source:
{esc(p.price_source or "brand store")}, last checked {checked_label(p)}.</p>
<p><a href="/">Back to the full ranking</a></p>
"""
    desc = (f"{p.name}: {fmt_num(p.capacity_wh)} Wh rated, "
            f"{fmt_num(p.usable_wh)} Wh usable"
            + (f", ${p.usd_per_usable_wh:.3f} per usable Wh" if p.usd_per_usable_wh
               else "")
            + ". Specs, price check date, and runtime estimates by use case.")
    return page_shell(f"{p.name} — $ per Usable Wh — WhPerDollar", desc,
                      f"/models/{p.slug}/", body, fixture)


def build_methodology(fixture):
    uc_rows = "".join(
        f'<tr><th><a href="/for/{uc["slug"]}/">{esc(uc["name"])}</a></th>'
        f'<td>{uc["avg_w"]} W</td><td>{fmt_num(uc["surge_w"])} W</td>'
        f'<td>{uc["target_h"]} h</td></tr>' for uc in USE_CASES)
    body = f"""
<h1>Methodology</h1>
<p class="lede">This site is a calculator over manufacturer specs and brand-store
prices. Everything below is the whole method; there is no scoring model beyond it.</p>

<h2>Usable watt-hours</h2>
<p>Rated capacity is the battery's DC energy. What reaches an AC appliance is less:
the inverter wastes some as heat, and most units shut down before the battery is
completely empty. Inverter efficiency for this class of product is typically
85-90% at moderate loads and worse at very light loads. We use a single factor
for every model so comparisons stay apples-to-apples:</p>
<p><code>usable Wh = rated Wh × 0.85</code></p>
<p>That is a planning assumption, not a measurement. A unit with a better inverter
will beat its estimate; running a 20 W load off a 3,000 W inverter will miss it,
because idle draw matters at light loads. DC outputs (USB, 12 V) skip the inverter
and usually deliver closer to rated capacity.</p>

<h2>Ranking metrics</h2>
<ul>
<li><code>$ / usable Wh = price ÷ usable Wh</code> — the default ranking, lower is better.</li>
<li><code>Wh / $ = rated Wh ÷ price</code> — the same information flipped; higher is better.</li>
<li><code>lifetime $ / kWh = price ÷ ((rated Wh ÷ 1000) × rated cycle life)</code> —
what a kilowatt-hour of throughput costs over the battery's rated life, ignoring
electricity cost and capacity fade. It rewards long cycle life, which is why
LiFePO4 models usually win it.</li>
</ul>
<p>Rankings are arithmetic, not recommendations. Weight, outlets, charging speed,
noise, support quality, and whether the thing fits your car are not in the formula.</p>

<h2>Prices and freshness</h2>
<ul>
<li>Prices come from manufacturer brand stores, checked by hand or from affiliate
product feeds, and are shown with source and check time.</li>
<li>A price checked more than <strong>72 hours</strong> ago is marked
<span class="badge stale">stale</span>.</li>
<li>A price not verified within <strong>7 days</strong> is hidden entirely,
including every metric derived from it, and replaced with a check-price link.
Showing an old sale price as if it were current is how comparison sites mislead
people; we would rather show nothing.</li>
<li>Power station pricing is promotion-driven, so a price is a snapshot. The
store page is always the final word.</li>
</ul>

<h2>Use-case assumptions</h2>
<div class="spec"><div class="table-scroll"><table>
<tr><th>Use case</th><th>Average draw</th><th>Surge required</th><th>Target</th></tr>
{uc_rows}
</table></div></div>
<p>A model is excluded from a use case if its rated AC surge is below the
requirement, no matter how cheap its watt-hours are: a fridge that will not start
has infinite cost per usable Wh. Runtime is usable Wh divided by the assumed
average draw. Each use-case page states its assumptions and safety notes in full.</p>

<h2>What we do not do</h2>
<ul>
<li><strong>No hands-on testing.</strong> We have not bought, charged, or discharged
these units. Specs are manufacturer-published; if a manufacturer overstates
capacity or surge, our table inherits the error.</li>
<li>No fake reviews, no "editor's choice" awards, no ranking adjustments for
commission rates.</li>
<li>Unknown specs stay blank. We do not estimate a missing surge rating or cycle
life to fill a cell.</li>
</ul>
<p>Found a wrong spec or price? The check time next to each price shows how old
our information is; brand stores change prices without notice.</p>
"""
    return page_shell(
        "Methodology — WhPerDollar",
        "How WhPerDollar computes usable watt-hours (rated capacity × 0.85), "
        "dollars per usable Wh, lifetime cost per kWh, price freshness rules, and "
        "use-case runtime assumptions.",
        "/methodology/", body, fixture)


def build_disclosure(fixture):
    body = """
<h1>Affiliate Disclosure</h1>
<p>WhPerDollar is reader-supported. Links from this site to manufacturer brand
stores may be affiliate links: if you click one and buy, the brand may pay us a
commission. The price you pay is the same either way.</p>
<ul>
<li>Commissions do not change rankings. Every ranking on this site is computed
from the published formula on the <a href="/methodology/">methodology</a> page
using price, capacity, surge, and cycle life. A brand paying a higher commission
does not move up the table.</li>
<li>We do not accept payment for placement, reviews, or awards, and we do not
hands-on test the products listed.</li>
<li>Prices are snapshots from brand stores with the check time shown. A price
can change or a promotion can end after we check it; confirm on the store page
before buying.</li>
<li>Outbound store links carry <code>rel="sponsored nofollow"</code>.</li>
</ul>
<p>If a link on this site ever earns us money in a way not covered above, this
page will say so before the link goes live.</p>
"""
    return page_shell(
        "Affiliate Disclosure — WhPerDollar",
        "How WhPerDollar earns money: affiliate commissions from brand stores that "
        "do not affect rankings, which are computed from a published formula.",
        "/disclosure/", body, fixture)


def write_page(out_dir, path, content):
    # path like "/" or "/for/refrigerator/"
    rel = path.strip("/")
    dest = os.path.join(out_dir, rel, "index.html") if rel else os.path.join(out_dir, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(content)
    return dest


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build the WhPerDollar static site.")
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--csv", default=os.path.join(here, "data", "products.csv"))
    ap.add_argument("--out", default=os.path.join(here, "site"))
    ap.add_argument("--now", default=None,
                    help="ISO 8601 build time override (for fixture tests)")
    args = ap.parse_args(argv)

    now = parse_time(args.now) if args.now else datetime.now(timezone.utc)
    if now is None:
        print(f"error: cannot parse --now {args.now!r}", file=sys.stderr)
        return 2
    fixture = "fixture" in os.path.basename(args.csv).lower()

    products, warnings = load_products(args.csv, now)
    for w in warnings:
        print(f"warning: {w}", file=sys.stderr)

    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    with open(os.path.join(args.out, "app.js"), "w", encoding="utf-8") as f:
        f.write(JS)

    paths = ["/"]
    write_page(args.out, "/", build_home(products, fixture))
    for uc in USE_CASES:
        path = f"/for/{uc['slug']}/"
        write_page(args.out, path, build_use_case(uc, products, fixture))
        paths.append(path)
    for p in products:
        path = f"/models/{p.slug}/"
        write_page(args.out, path, build_model(p, fixture))
        paths.append(path)
    write_page(args.out, "/methodology/", build_methodology(fixture))
    paths.append("/methodology/")
    write_page(args.out, "/disclosure/", build_disclosure(fixture))
    paths.append("/disclosure/")

    lastmod = now.strftime("%Y-%m-%d")
    urls = "".join(
        f"<url><loc>{BASE_URL}{p}</loc><lastmod>{lastmod}</lastmod></url>\n"
        for p in paths)
    with open(os.path.join(args.out, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + urls + "</urlset>\n")
    with open(os.path.join(args.out, "robots.txt"), "w", encoding="utf-8") as f:
        if fixture:
            f.write("User-agent: *\nDisallow: /\n")
        else:
            f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    priced = sum(1 for p in products if p.price_visible)
    print(f"built {len(paths)} pages ({len(products)} models, {priced} priced) "
          f"into {args.out}" + (" [FIXTURE]" if fixture else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
