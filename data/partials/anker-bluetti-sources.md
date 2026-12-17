# Anker SOLIX / BLUETTI dataset sources

Checked 2026-12-17 ~14:23–14:24 UTC. Prices are standalone-unit prices displayed on the
official US stores only (ankersolix.com, bluettipower.com). No Amazon prices, no scraping —
ordinary page viewing. `in_stock=false` covers sold-out, preorder, and delayed-shipping
listings (ship timing in CSV notes); only the AC180 was immediately in stock.

Lineup basis: Anker SOLIX US portable-power-station collection and BLUETTI US
power-stations collection as displayed at check time. Excluded: Anker F2000/F2600 and
original C1000 (no longer sold new in the US; C1000 only refurbished), BLUETTI AC200L
(official page marks it Discontinued).

General conventions:
- BLUETTI "Power Lifting" is a resistive-load rating, not a motor-startup surge rating.
  `ac_surge_w` is left blank where only lifting/peak-resistive figures exist, except where
  the official page/FAQ explicitly states surge (Elite 100 V2 FAQ 3,600W; AC180 spec table
  2,700W). Elite 200 mini 3,000W entered as surge per official "peak output for
  short-duration demands" wording.
- `max_expanded_wh` is single-unit maximum; multi-unit marketing totals are noted, not entered.
- Weights converted from official kg figures where noted.

## Anker SOLIX

### C300 — $429.99, sold out
- Spec/price: https://www.ankersolix.com/products/c300
- Unconfirmed: ac_charge_w, weight_lb, cycle_life, cycle_life_to_pct.
- Note: 288Wh, below the 500Wh focus range; included as the C300 family example.

### C1000 Gen 2 — $529.99, preorder (ships 3–7 weeks)
- Spec/price: https://www.ankersolix.com/products/c1000-gen2
- Chemistry/cycle/warranty cross-check: https://www.ankersolix.com/au/c1000-c2000-gen2
  (LiFePO4, 4,000 cycles retaining ≥80%, 5-year warranty, UPS 10ms).
- ac_charge_w: 1,600 entered (UltraFast); standard mode is 1,200W.

### S2000 — $699.99, preorder
- Spec/price: https://www.ankersolix.com/products/s2000-portable-power-station
- Cycle life dual rating: 6,000 to 80% entered; also rated 10,000 to 60%.
- UPS stated "<10 ms"; 10 entered. AC input default cap 1,150W entered;
  UltraFast maximum not confirmed.

### C2000 Gen 2 — $999.99, preorder (8–15 weeks for orders on/after Dec 1)
- Spec/price: https://www.ankersolix.com/products/c2000-gen2
- Chemistry/cycle/warranty cross-check: https://www.ankersolix.com/au/c1000-c2000-gen2
- Weight 41.7 lb from official 18.9 kg. Expandable to 4,096Wh with BP2000 Gen 2.

### F3000 — $1,899.99, sold out
- Spec/price: https://www.ankersolix.com/products/f3000
- 3,600W continuous is via TT-30R; household NEMA outlets cap at 2,400W.
- ac_charge_w 1,800 entered (standard cable); up to 3,600W via TT-30/EV adapter.
- Expansion conflict: official material cites 12,288Wh (3× BP3000, entered) and a
  24kWh figure that appears to involve a multi-unit system.
- Unconfirmed: cycle_life_to_pct.

### F3800 Plus — $2,999.99, sold out
- Spec/price: https://www.ankersolix.com/products/f3800-plus
- Capacity 3,840Wh per title/spec table (one FAQ line says 3,480Wh — treated as typo).
- Weight 136.7 lb from spec table (FAQ says 135.6 lb).
- Max expanded 26,880Wh = unit + 6× BP3800; 53.8kWh marketing figure is multi-unit.
- Unconfirmed: ac_surge_w (third-party 10,200W not used), cycle_life_to_pct.

## BLUETTI

### Elite 100 mini — $399 (compare-at $429), ships from Jan 19
- Spec/price: https://www.bluettipower.com/products/elite-100-mini-portable-power-station
- Unconfirmed: ac_surge_w, expandable, warranty_years, cycle_life_to_pct.

### Elite 100 V2 — $549, ships late December
- Spec/price: https://www.bluettipower.com/products/elite-100-v2-portable-power-station
- Surge 3,600W from official FAQ; Power Lifting 2,700W noted in CSV.
- B80 connection in Power Bank Mode per FAQ; max_expanded_wh not confirmed.
- Weight 25.3 lb (FAQ; comparison table rounds to 25 lb).

### AC180 — $499, in stock
- Spec/price: https://www.bluettipower.com/products/ac180
- Weight 35.27 lb from spec table (marketing also states ~37 lb / 17 kg).
- UPS 20ms from official comparison table on the Elite 100 V2 page.
- Unconfirmed: expandable.

### Elite 200 mini — $899, ships from Jan 18
- Spec/price: https://www.bluettipower.com/products/elite-200-mini-200w
  (bundle-titled URL slug; page shows the $899 standalone unit price — clean
  standalone slug not found, verify before publishing links).
- Unconfirmed: expandable.

### Elite 200 V2 — $949, ships Jan 20
- Spec/price: https://www.bluettipower.com/products/elite-200-v2-portable-power-station
- Price conflict: legacy official URL
  https://www.bluettipower.com/products/bluetti-elite-200-v2-portable-power-station
  showed a stale $1,399; current collection/product price $949 used.
- Capacity 2,073.6Wh entered; marketing rounds to 2,080Wh.
- UPS 15ms from official comparison article. Power Lifting 3,900W resistive only.
- Unconfirmed: ac_surge_w, expandable.

### Apex 200 — $1,399, ships early March
- Spec/price: https://www.bluettipower.com/products/apex-200-expandable-power-station
- ac_continuous_w 3,200 entered (standalone); 3,600W requires expansion battery
  or supported input conditions. Solar 3,000W is combined dual input.
- Max expanded 33,280Wh = unit + 6× B500K (99.84kWh figure needs three Apex 200 units).
- Warranty 5 years corroborated by secondary sources; not stated in the official
  page excerpt read — re-verify on official page before publishing.
- Unconfirmed: ac_surge_w (lifting 5,400W resistive), ac_charge_w, cycle_life count
  (official note gives 70% basis only).

### Apex 300 — $1,699, out of stock
- Spec/price: https://www.bluettipower.com/products/apex-300-home-battery-backup
- Solar 2,400W direct via dual XT60; higher figures require SolarX equipment.
- ac_charge_w 1,800 entered; official FAQ: standard up to 1,440W, Turbo up to
  3,840W under conditions.
- Max expanded 19,353.6Wh with 6× B300K.
- Unconfirmed: ac_surge_w (lifting 7,680W resistive), ups_switchover_ms.

### Elite 300 — $1,299, ships early February
- Spec/price: https://www.bluettipower.com/products/elite-300-portable-power-station
- Warranty 5 years per official BLUETTI blog:
  https://blog.bluettipower.com/blog/BLUETTI-Elite-300:-The-Ultimate-Home-Backup-System-for-Power-Outages.html
- Weight 58.0 lb converted from official 26.3 kg. No native expansion port.
- Unconfirmed: ac_surge_w (lifting 4,800W resistive).

### Elite 400 — $1,499, out of stock
- Spec/price: https://www.bluettipower.com/products/elite-400-portable-power-station
- Chemistry LiFePO4 per official collection page.
- Unconfirmed: ac_surge_w (lifting 3,900W resistive), expandable, cycle_life,
  cycle_life_to_pct.
