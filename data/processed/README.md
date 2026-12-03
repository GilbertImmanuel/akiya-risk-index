# Processed data

## Market panel

`market_panel.csv` is the long market panel: one row per municipal unit and year (2018 and 2023), 2,118 rows. `panel_with_market.csv` is the wide join to the vacancy and accessibility panel, 1,059 rows. `market_panel_pilot.csv` and `pilot_panel_v3.csv` are the 89-unit Tokyo, Nagano, and Kochi pilot.

### Fields

| Field | Definition |
|---|---|
| `region_code` | Five-digit municipal code for the 2023 analysis unit. Designated-city wards are mapped to their city; special wards stay separate. |
| `year` | 2018 or 2023. |
| `transaction_count_land` | Reported residential land-only transactions. |
| `transaction_count_house` | Reported residential land-and-building transactions. |
| `transaction_count_condo` | Reported residential condominium transactions. |
| `transaction_count` | Sum of the three transaction counts. |
| `transaction_land_median_unit_price_yen_m2` | Median land-only unit price, yen per square metre. |
| `transaction_house_median_price_yen` | Median land-and-building total price, yen. Not a unit price. |
| `transaction_condo_median_unit_price_yen_m2` | Median condominium unit price, yen per square metre. |
| `transaction_liquidity_per_1000_dwellings` | Reported residential transactions per 1,000 dwellings. |
| `l01_price_points` | Residential official land price points (地価公示). |
| `l01_price_median_yen_m2` | Median residential official land price, yen per square metre. |
| `l01_matched_sites` | L01 sites matched between 2018 and 2023. Defined for 2023; blank for 2018. |
| `l01_matched_change_5y_pct` | Median matched-site change, 2018 to 2023, percent. Defined for 2023 only. |
| `l02_price_points` | Residential prefectural land price survey points (都道府県地価調査). Robustness series. |
| `l02_price_median_yen_m2` | Median residential prefectural survey price, yen per square metre. |
| `l02_matched_sites` | L02 sites matched between 2018 and 2023. Defined for 2023; blank for 2018. |
| `l02_matched_change_5y_pct` | Median matched-site L02 change, 2018 to 2023, percent. Defined for 2023 only. |
| `land_price_thin` | Fewer than five L01 residential points. |
| `transaction_thin` | Fewer than ten reported residential transactions. |
| `market_thin` | `land_price_thin` or `transaction_thin`. |
| `has_market_data` | Any L01, L02, or transaction data. A measured zero is distinct from missing. |

### Coverage

The strict definition requires at least five L01 residential points in both years, at least three matched L01 sites in 2023, and at least ten reported residential transactions in 2023.

- **Strict:** 662 of 1,059 units, 62.5%.
- **Any market data:** 1,059 of 1,059 units.
- **Designated cities:** 19 of 20.
- **Special wards:** 19 of 23.
- **Cities:** 539 of 772.
- **Towns and villages:** 85 of 244, 34.8%.
- **Strongest prefectures:** Nara and Aichi at 100%; Osaka at 97.4%.
- **Weakest prefectures:** Oita at 13.3%; Kochi at 15.4%; Saga at 26.7%.

The 2018 row has no five-year change because 2013 land prices were not pulled. The matched change is a 2018 to 2023 measure and is defined only for 2023.

Twelve units have no residential L01 points in 2023. Two units have no reported residential transactions in 2023. The L02 survey covers all 1,059 units in 2023, but it is a robustness series, not the headline.

### Caveats

- XIT001 records are reported or administrative records, not a census of transactions. Rural counts are thin. Use transaction counts as a liquidity signal, not a precise volume.
- The market panel uses transaction prices only (`priceClassification=01`). Contract prices start in 2021 and are a different series.
- L01 2018 predates the 2019 open-data terms. It is free for commercial use with attribution under the older KSJ terms. The derived municipal medians are published with attribution.
- Do not combine land-only, land-and-building, and condominium prices in one median. They are different assets.

### Regeneration

```bash
uv run python src/08_download_ksj.py L01_2018 L01_2023 L02_2018 L02_2023
uv run python src/08_download_ksj.py L01_2024 L01_2026 L02_2024 L02_2026
uv run python src/13_market_pull.py --scope pilot
uv run python src/14_market_panel.py --scope pilot
uv run python src/13_market_pull.py --scope full
uv run python src/13_market_pull.py --scope full --years 2024 2025
uv run python src/14_market_panel.py --scope full
uv run python src/14_market_panel.py --forward
uv run python src/17_phase1_panel.py
uv run python src/05_index.py
uv run python src/run_phase1.py --offline
uv run pytest
```

Raw downloads are git-ignored. The manifests `data/raw/reinfolib_manifest.json` and `data/raw/ksj_manifest.json` are committed. The processed CSVs are committed.

Forward raw data for H3b are downloaded but are not yet in `market_panel.csv`. L01 and L02 2024 and 2026, and XIT001 2024 and 2025, are in `data/raw/`. The field-map check and coverage counts are in `../outputs/sprint0_forward_market_check.md`.

## Phase 1 panels

`market_panel_forward.csv` is the long forward market panel: one row per municipal unit and year, 3,177 rows for 2024, 2025, and 2026. L01 2024 and 2026 cover 1,048 units each; L02 covers 1,058 each; XIT001 2024 and 2025 cover 1,058 units each. The 2024-2026 L01 match has at least three sites in 897 units.

`panel_v1.csv` is the 1,059-unit analysis panel. It joins the 2018/2023 base panel, the forward market panel, the 2025 Census, FY2022 fiscal strength, and accessibility. It has 1,046 reportable risk values, 13 insufficient-evidence units, 1,040 persistence values, 34 persistent high-risk units, 662 strict 2023 market units, 397 thin units, and a 659-unit H3b sample for both outcomes.

The full column list, sources, and missing rules are in `../docs/data_dictionary.md`. QA is in `../outputs/panel_v1_qa.md`.

## Index and partition

`index_v1.csv` is the 1,059-row analysis index. It has no composite score. It carries the risk tier, the high-risk flags, the two price-change tiers, the analysis samples, and descriptive context.

- Risk tiers: 106 high, 306 middle, 647 low.
- High risk, level only: 67.
- High risk, trend inclusive: 106.
- H3a sample: 663.
- H3b price and transaction sample: 659 each.
- 2018-2023 price tiers: 311 falling, 114 flat, 232 rising, 402 not measured.
- 2024-2026 price tiers: 119 falling, 216 flat, 324 rising, 400 not measured.

`../outputs/market_partition.csv` is the long 3 risk by 4 outcome table for both windows. It has 24 rows and includes zero-count cells. Each window sums to 1,059 units.

## Validation outputs

`../outputs/validation_report.md` contains the pre-registered H3a and H3b results, sample flow, robustness checks, sign combination, and limits.

`../outputs/hypothesis_results.csv` is the machine-readable hypothesis table. It has seven rows: H3a equal, H3a weighted, H3a L02, H3b price equal, H3b price weighted, H3b price L02, and H3b transactions.

The primary quantity is the top-versus-bottom risk quintile difference. The report also shows the continuous model coefficient. H3a and H3b price point in the reflected direction. The H3b transaction test is inconclusive, so the overall lag question is inconclusive.

## Map data

`src/07_export_map.py` writes four browser files in `../docs/data/`:

- `municipalities.geojson`: class-only geometry.
- `panel.json`: six indicator values for 1,059 units.
- `index.json`: 17-field array for risk and market fields.
- `meta.json`: modes, classes, hatches, and coverage.

The four files total 1,773,172 bytes raw and 336,779 bytes gzip. The hard limits are 1,800,000 and 350,000. The export fails if the payload exceeds either limit.

### Attribution

Source: MLIT Real Estate Information Library; MLIT National Land Numerical Information L01 and L02; Statistics Bureau of Japan for total dwellings.

## Akiya-bank aggregates

`akiya_bank_trend.csv` is the national monthly series from the MLIT chart (March 2018 to October 2026). `akiya_bank_prefecture.csv` has the 47 prefecture participation rates. `akiya_bank_summary.csv` has the current counts.

### Fields

| File | Fields |
|---|---|
| `akiya_bank_trend.csv` | `month`, `participating_municipalities`, `listing_count` |
| `akiya_bank_prefecture.csv` | `prefecture_code`, `prefecture`, `participation_rate_pct` |
| `akiya_bank_summary.csv` | `as_of`, `participating_municipalities`, `listing_municipalities`, `latest_month_listings`, `chart_label_listings`, `cumulative_transactions`, `national_participation_rate_pct`, `note` |

### Counts as of October 2026

- **1,155** participating municipalities.
- **750** municipalities listing.
- **20,089** current listings on the chart label; the October 2026 month-end bar is **20,010**. Both are retained.
- **~29,000** cumulative transactions.
- National participation rate **65.5%**. Prefecture range: **12.2%** (Okinawa) to **100.0%** (Toyama and Oita). Rates are by municipality, not by population.

### Caveats

- Participation is not vacancy. Listings are marketed supply with owner consent, not a vacancy census.
- The municipal participation list is not included. AtHome returned **503 emergency maintenance** and LIFULL returned **403 CloudFront** on 2026-11-27; retried 2026-12-01, still blocked. The Wayback snapshots are stale and were not used as current. Do not scrape or bypass.
- The trend chart's month labels are part of the image; the script hard-codes the 53 labels. Update them when MLIT advances the PDF.

### Regeneration

```bash
uv run python src/15_akiya_bank.py
```

## Case-study candidates

`case_candidates.csv` covers all 1,741 municipalities. It flags the 1,059-unit panel, adds population and fiscal strength, carries the vacancy and market indicators where available, and assigns a provisional archetype hint. It is a selection aid, not a ranking. The selection memo, protocol, and eight case notes are in `../research/case_studies/`. The public page is `../docs/case-studies.qmd`.
