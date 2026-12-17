# Other brands — sources (dataset C)

Checked 2026-12-17 ~14:23–14:24 UTC. Specs and prices from official US store product pages only (ordinary page viewing). Unit-only prices; bundles/kits excluded. Warranty recorded as total years including registration extension where the page states a split (see notes column).

## Pecron

### E1000LFP — $399, out of stock
- Spec/price: https://www.pecron.com/products/pecron-e1000lfp-portable-power-station-2000w-1024wh
- Unconfirmed: ups_switchover_ms.

### E1500LFP V3 — $549 (list $1,299), out of stock
- Spec/price: https://www.pecron.com/products/pecron-e1500lfp-expandable-power-station-2200w-1536wh
- Cycle life 3,500 to 80% and UPS 8–20ms from official V3 user manual (linked from product page); recorded ups as 20.
- Conflict: page advertises "2+3 Years Warranty" but footer also says "12-month worry fee warranty". Recorded 5; verify before publishing warranty claims.
- Unconfirmed: none besides warranty conflict.

### E3600LFP — $999 unit w/o trolley ($1,048 with trolley), out of stock
- Spec/price: https://www.pecron.com/products/pecron-e3600lfp-portable-power-station-3600w-3072wh
- AC charge 3,200W requires 30A cable; 1,800W with 15A cable.
- Unconfirmed: ups_switchover_ms.

## OUPES

### Mega 1 Lite — $489 (list $599), in stock
- Spec/price: https://oupes.com/products/new-oupes-mega-1-lite-home-backup-portable-power-station-2000w-1024wh
- Cycle: spec table ">3,500 cycles to 80%"; marketing bullet says 4,000+. Recorded 3,500. UPS "<20ms" recorded as 20. No expansion-battery support (FAQ positions it against expandable Mega 1).
- Unconfirmed: none.

### Mega 2 V2 — $649 code auto-applied (list $1,599), in stock
- Spec/price: https://oupes.com/products/oupes-mega-2-v2-home-backup-portable-power-station-2500w-2048wh
- Price depends on discount code the page auto-applies; flag for display policy.
- Conflict: max expanded 18.34kWh (marketing) vs 18.43kWh (spec table, 8× B2/B2 V2). Recorded 18,340.
- Unconfirmed: none.

### Mega 3 — price NOT recorded
- Spec: https://oupes.com/products/new-oupes-mega-3-home-backup-portable-power-station-3600w-3072wh
- The opened page's variant prices ($1,999–$3,899) had no labels that could be matched to the unit-only option, so price_usd and in_stock left blank. Needs a recheck (possibly interactive variant selection).
- Note: a separate older Mega 3 URL is labelled end-of-life in search results; the "new-" URL above is the current one.

## FOSSiBOT

### F1800 — price NOT recorded
- Spec: https://us.fossibot.com/products/fossibot-f1800-solar-generator
- Official US page only exposed solar-kit bundle variants ($659 / $868 / $917); unit-only price unconfirmed, so price_usd and in_stock blank. (A 2026-11-27 official blog post listed $399, but that is not a current product-page price.)
- Conflict: surge 3,600W (spec table) vs 2,700W peak (FAQ). Recorded 3,600.
- Expansion: external lead-acid/lithium battery supported via app (max 15A, cable not included); max_expanded_wh unconfirmed.

### F2400 — $599, out of stock
- Spec/price: https://us.fossibot.com/products/fossibot-f2400
- Unconfirmed: none.

### F3600 Pro — $1,179, pre-order (restock expected 2026-12-18)
- Spec/price: https://us.fossibot.com/products/fossibot-f3600-pro
- Cycle life 6,500 is to 50%, not 80% — lifetime $/kWh comparisons must account for this.
- Unconfirmed: none.

## VTOMAN

### Jump 1800 (1408Wh new version) — $499 (list $1,359), est. shipping 2026-12-28
- Spec/price: https://vtoman.com/products/vtoman-jump-1800-portable-power-station
- Solar 220W max from the official comparison table on the same page (DC5521 input 400W total in spec table).
- Conflict: expandable to 2,956Wh (marketing, with Jump 1500 extra battery) vs 3,096Wh (comparison table). Recorded 2,956.
- FAQ: cannot be used as UPS (manual output switching) — ups blank.
- Unconfirmed: ac_charge_w, warranty_years (page says "5-year after-sales service", not a warranty term).
- FlashSpeed 1500 not included: US official unit price could not be confirmed from the US store page (only regional AU/EU pages and third-party trackers found).

## Goal Zero

### Yeti 700 — $699.95, in stock
- Spec/price: https://goalzero.com/products/yeti-700-portable-power-station-lfp-batteries
- Capacity 677.37Wh recorded as 677. AC fast charge 500W (spec section) vs 600W input mentioned in marketing text; recorded 500.
- Unconfirmed: expandable, max_expanded_wh, ups_switchover_ms.

### Yeti PRO 4000 — $3,999.95, out of stock
- Spec/price: https://goalzero.com/products/yeti-pro-4000-power-station
- Capacity 3,993.6Wh recorded as 3,994. Expandable with up to 4× Tank PRO 4000, "up to 20kWh" total; recorded max_expanded_wh 20,000 as approximate.
- Unconfirmed: cycle_life_to_pct, ups_switchover_ms, exact max_expanded_wh.

## DJI Power

### Power 1000 — $699, out of stock (DJI Official Online Store, US)
- Spec/price: https://app-store.dji.com/product/dji-power-1000
- Continuous 2,200W / max 2,600W / peak 4,400W; recorded continuous 2,200, surge 4,400.
- Solar requires the separate MPPT adapter module (400W cap per module, up to two modules) — solar_input_w left blank rather than guessing 400 vs 800.
- Expandable to 3,072Wh with DJI Power Expansion Battery 2000. Weight ~13kg converted to 28.7lb. Warranty "up to 5-year" when bought from DJI store; base/extended split unconfirmed.
- Unconfirmed: solar_input_w, cycle_life_to_pct, ups_switchover_ms.
- Note: third-party pages discuss a Power 1000 V2; specs/prices here are the official-store Power 1000 only.

## Zendure — excluded
- No current in-scope (500Wh–4kWh, LiFePO4, currently sold in US) model could be confirmed. SuperBase Pro 2000 appears sold out on the US store and its chemistry was not confirmed as LiFePO4; not included rather than forcing a row.

## Summary
- 13 models: Pecron 3, OUPES 3, FOSSiBOT 3, VTOMAN 1, Goal Zero 2, DJI Power 1, Zendure 0.
- Price confirmed: 11/13. Blank: OUPES Mega 3 (variant labels), FOSSiBOT F1800 (bundle-only page).
- Out of stock / pre-order at check: 8 rows with in_stock=false (Pecron ×3, F2400, F3600 Pro pre-order, Jump 1800 est. ship 12-28, Yeti PRO 4000, DJI Power 1000).
- Several prices are deep-sale or code-auto-applied (OUPES Mega 2 V2 especially); list prices noted in CSV notes.
