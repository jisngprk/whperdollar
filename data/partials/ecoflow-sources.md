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
