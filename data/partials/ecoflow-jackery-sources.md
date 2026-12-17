# EcoFlow·Jackery 출처 (2026-12-17 확인)

# EcoFlow sources

Checked 2026-12-17T14:24:00Z via browser.search + browser.open of official EcoFlow US product pages. Prices are the standalone (non-bundle, non-members-only) variant price shown on us.ecoflow.com at check time. Specs are from the official product page Specs section unless noted.

## Lineup adjustment
- RIVER 3 Plus (286Wh): excluded. Its former US listing `https://us.ecoflow.com/products/ecoflow-river-3-plus-portable-power-station-flash-sale` returned HTTP 404 on 2026-12-17, and no current US standalone listing was found (replaced by RIVER Gen4 line). Substituted RIVER 520 Gen4 (512Wh, current US listing) as the small model; no sub-500Wh model included.
- DELTA 3 1500: excluded (discontinued in US; page redirects to DELTA 3).
- DELTA Pro Ultra: excluded per task (too large).

## Per model

### RIVER 520 Gen4 — $309, in stock
- Spec/price: https://us.ecoflow.com/products/river-520-gen-4
- Note: opened page text exposed footnotes (10ms UPS, 6000 cycles to 70%) and price/stock; spec-table values (512Wh, 500W/1000W surge, 110W solar, 550W AC input, 10.1 lb, 4000 cycles to 80%, 3y warranty = 2+1 registration) corroborated by search snippets quoting the official US spec table verbatim.
- Unconfirmed: none in schema. Expandable=false (no extra-battery support listed).

### DELTA 3 Classic — $529, in stock
- Spec/price: https://us.ecoflow.com/products/delta-3-classic-portable-power-station
- Unconfirmed: cycle_life / cycle_life_to_pct (not stated on official page; only ~15y lifespan estimate). Weight 26.7 lb converted from official 12.1kg. Expandable=false (no expansion listed).

### DELTA 3 — $629, in stock
- Spec/price: https://us.ecoflow.com/products/delta-3-portable-power-station
- Unconfirmed: none. max_expanded_wh 5120 from official "expandable up to 5kWh". UPS stated <10ms, recorded as 10.

### DELTA 3 Plus — $719, in stock
- Spec/price: https://us.ecoflow.com/products/delta-3-plus-portable-power-station
- Unconfirmed: none. Solar 1000W = 2x500W ports. UPS stated <10ms, recorded as 10.

### DELTA 3 Max — $949, in stock
- Spec/price: https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh
- Surge 4800W from official EcoFlow product copy (comparison block on Max Plus page / ZA listing); US Specs tab lists 2400W + X-Boost 3400W only.
- Unconfirmed: cycle_life / cycle_life_to_pct (not published). Weight 44.8 lb converted from official 20.3kg. Expandable=false (XT60 only). Members-only $899 variant excluded from price.

### DELTA 3 Max Plus — $1,199, sold out
- Spec/price: https://us.ecoflow.com/products/ecoflow-delta-3-max-plus-portable-power-station-2048wh
- Unconfirmed: cycle_life / cycle_life_to_pct (not published). Weight 48.7 lb converted from official 22.1kg. max_expanded_wh 10240 from official "2-10kWh expandable" (2x DELTA Pro 3 extra battery via adapter).

### DELTA 2 Max — $1,049, sold out
- Spec/price: https://us.ecoflow.com/products/delta-2-max-portable-power-station
- Unconfirmed: ups_switchover_ms (not stated on official US page). max_expanded_wh 6144 from official "expandable up to 6kWh / up to two extra batteries".

### DELTA Pro 3 — $2,799, sold out
- Spec/price: https://us.ecoflow.com/products/delta-pro-3-portable-power-station
- AC charge 2000W from official FAQ on same page (120V grid charging; 240V EV adapter up to 4000W not used). Cycle life 6000 to 70% from Specs tab (FAQ also mentions 4000 cycles to 80% SoH).
- Unconfirmed: none. max_expanded_wh 12288 from official "12kWh (2x DP3 Extra Battery)".

---

# Jackery sources (checked 2026-12-17T14:24:25Z)

All specs/prices from official Jackery US product pages (jackery.com) opened 2026-12-17, plus official Jackery "Basic Information" FAQ pages where the product-page Tech Specs table only lists amps (not watts) for AC input. Prices are standalone (BASIC / lowest color variant) only; panel/battery bundles excluded. Color-variant price differences are in CSV notes.

## Lineup decisions
- Included 8 current LiFePO4 models: Explorer 1000 v2, HomePower 1000 v2, HomePower 1000 Plus v2, Explorer 2000 v2, HomePower 2000 Plus v2, HomePower 3000, HomePower 3600 Plus, HomePower 3600 Pro Max.
- Explorer 1000 Plus (1264Wh) excluded: no current US standalone product page found; Jackery US blog points buyers to HomePower 1000 Plus v2 as the alternative/replacement.
- Explorer 1500 v2 excluded: official page says "We're sold out of 1500 v2" and steers to HomePower 2000 Plus v2.
- Explorer 5000 Plus excluded (>4kWh, per brief). Explorer 300 v2 excluded (<500Wh, per brief). Old NMC models excluded.

## Per model

### Explorer 1000 v2 — $559, pre-order
- https://www.jackery.com/products/jackery-explorer-1000-v2
- https://www.jackery.com/blogs/jackery-faqs/explorer-1000-v2-basic-information (AC max input 1000W±50, solar dual-port 400W max, 4000 cycles ≥70%)
- Unconfirmed/conflict: headline capacity 1024Wh vs compare-table 1070Wh (30.4Ah/35.2V) on same official page; used 1024 per brief/headline. Weight 23.8 lb from compare table (1070Wh version); newer 1024Wh variant weight not separately confirmed on US page.
- Stock: "Pre-order · Order ships by Dec. 29" → in_stock=false.

### HomePower 1000 v2 — $649, sold out
- https://www.jackery.com/products/jackery-homepower-1000-v2
- https://faq.jackery.com/hc/en-us/articles/57131002838299-HomePower-1000-V2-Basic-Information (solar 400W max)
- Unconfirmed: ac_charge_w (official lists AC input 100-120V 15A max and 1200W minimum required, no charge wattage) → blank.
- Stock: "Can't wait? Consider HomePower 1000 Plus v2" banner = sold-out steering → in_stock=false.

### HomePower 1000 Plus v2 — $749, in stock
- https://www.jackery.com/products/jackery-homepower-1000-plus-v2
- AC wall charging 1600W and solar up to 400W stated on product page. Expansion: up to five 2kWh Battery Pack 2000 Plus v2, official "to 11kWh"; max_expanded_wh=11264 derived as 1024 + 5×2048.
- Stock: no sold-out/pre-order banner for standalone → in_stock=true.

### Explorer 2000 v2 — $999, in stock
- https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station
- Solar/DC input 400W max, weight 39.5 lb, 4000 cycles to 70%+, not expandable (FAQ).
- Unconfirmed: ac_charge_w (no wattage on US page; only charge time ~1.7h) → blank.
- Stock: no sold-out/pre-order banner on page as opened → in_stock=true. (Stock has flipped repeatedly in Dec 2026; recheck before publishing.)

### HomePower 2000 Plus v2 — $1199, standalone sold out
- https://www.jackery.com/products/homepower-2000-plus-v2
- Solar/DC input 800W max, weight 41.45 lb, 6000 cycles to 70%+. Expansion up to five Battery Pack 2000 Plus v2, official "to 12kWh"; max_expanded_wh=12288 derived as 2048 + 5×2048.
- Unconfirmed: ac_charge_w (AC input 15A max only) → blank.
- Stock: standalone sold out in mid-Dec checks; page banner only offers battery-bundle pre-order → in_stock=false.

### HomePower 3000 — $1499, sold out
- https://www.jackery.com/products/jackery-homepower-3000
- https://www.jackery.com/blogs/jackery-faqs/homepower-3000-basic-information (AC max input 1720W±50, solar dual-port 1000W max)
- Conflict: headline "10ms Seamless UPS" vs FAQ "switches within 20ms"; CSV uses 10, flagged in notes.
- Stock: "Can't wait? Consider HomePower 3600 Plus" banner → in_stock=false.

### HomePower 3600 Plus — $1899 BASIC, standalone sold out
- https://www.jackery.com/products/homepower-3600-plus
- https://faq.jackery.com/hc/en-us/articles/52303688383387-HomePower-3600-Plus-Basic-Information (AC max input 1720W±50, solar dual-port 1000W max)
- Expansion: official "expandable to 21kWh" per unit; max_expanded_wh=21504 derived as 3584×6 (unit + 5 packs).
- Stock: panel bundles pre-order (ships by Jan 18 / Jan 23); standalone sold out in mid-Dec checks → in_stock=false.

### HomePower 3600 Pro Max — $2099, sold out
- https://www.jackery.com/products/homepower-3600-pro-max
- https://faq.jackery.com/hc/en-us/articles/52303751654555-HomePower-3600-Pro-Max-Basic-Information (solar dual-channel 1200W max)
- Output is voltage-dependent: 4000W/8000W surge at 240V, 2000W/4000W at 120V; CSV uses 240V figures, flagged in notes.
- Expansion: official "up to 21.5kWh for a single unit"; max_expanded_wh=21504 derived as 3584×6.
- Unconfirmed: ac_charge_w for standard wall charging (15A max / 1800W minimum required only; 4000W is via optional 40A cable on AC expansion port, not used) → blank.
- Stock: "Can't wait? Consider HomePower 3600 Plus" banner → in_stock=false.

## Common conventions
- warranty_years=5 for all (official "3+2 years" / 5-year warranty at jackery.com).
- cycle_life_to_pct=70 for all (official "cycles to 70%+ capacity").
- ups_switchover_ms uses the official bound (e.g. "<10ms" → 10, "<20ms" → 20).
- affiliate_url and amazon_asin left blank per brief.
