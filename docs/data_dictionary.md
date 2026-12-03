# Data dictionary

**Version:** Phase 1 v1
**Last updated:** 2026-12-03

This file documents the analysis panel and the forward market panel. The index file `index_v1.csv` is added in Sprint 2.

Read municipal and prefecture codes as strings. Leading zeros are meaningful.

## `data/processed/panel_v1.csv`

One row per municipal analysis unit. 1,059 rows. Key: `region_code`.

### Identity

| Column | Type | Definition |
|---|---|---|
| `region_code` | string | Five-digit municipal code for the 2023 analysis unit. Designated-city wards are mapped to their city. Special wards stay separate. |
| `region_name_2023` | string | Municipal name in the 2023 analysis unit. |
| `level` | string | `city`, `designated_city`, `special_ward`, or `town_village`. |
| `prefecture_code` | string | Two-digit prefecture code. |
| `prefecture_name` | string | Prefecture name. |
| `in_panel` | boolean | True for all 1,059 units. |
| `has_2018` | boolean | True when the unit has 2018 vacancy data. |
| `change_2023_only` | boolean | True for 上富田町 and 川越町, which have 2023 data but no 2018 comparison. |
| `special_ward` | boolean | True for the 23 special wards. |

### Vacancy 2023

Source: 2023 Housing and Land Survey, tables 34-2 and 1-2-1, via e-Stat.

| Column | Type | Definition |
|---|---|---|
| `vacant_total_2023` | integer | All vacant dwellings. |
| `vacant_other_2023` | integer | Vacant dwellings classified as "other vacant". |
| `vacant_other_dilapidated_2023` | integer | Dilapidated other-vacant dwellings. |
| `total_dwellings_2023` | integer | Total dwellings. |
| `vacancy_rate_2023` | percent | `vacant_total_2023 / total_dwellings_2023 * 100`. |
| `other_vacancy_rate_2023` | percent | `vacant_other_2023 / total_dwellings_2023 * 100`. |
| `dilapidated_other_rate_2023` | percent | `vacant_other_dilapidated_2023 / total_dwellings_2023 * 100`. |

### Vacancy 2018

Source: 2018 Housing and Land Survey, tables 35-2 and 1-2-1, via e-Stat.

| Column | Type | Definition |
|---|---|---|
| `vacant_total_2018` | integer, nullable | All vacant dwellings. |
| `vacant_other_2018` | integer, nullable | Other-vacant dwellings. |
| `vacant_other_dilapidated_2018` | integer, nullable | Dilapidated other-vacant dwellings. |
| `total_dwellings_2018` | integer, nullable | Total dwellings. |
| `dilapidated_other_rate_2018` | percent, nullable | 2018 dilapidated other-vacant rate. |
| `dilapidated_other_rate_change_2018_2023` | percentage points, nullable | 2023 rate minus 2018 rate. |

The two units without 2018 data have null values, not zeros.

### Risk

| Column | Type | Definition |
|---|---|---|
| `risk_count_2023` | integer | Same as `vacant_other_dilapidated_2023`. |
| `risk_rate_2023` | percent, nullable | 2023 dilapidated other-vacant rate. Null when `risk_count_2023 < 20`. |
| `risk_flag_2023` | boolean | True when `risk_count_2023 >= 20`, so the rate is reportable. 1,046 units. |
| `insufficient_risk` | boolean | True when the risk rate is suppressed. 13 units. |
| `risk_count_2018` | integer, nullable | Same as `vacant_other_dilapidated_2018`. |
| `risk_persistence_rate_2018` | percent, nullable | 2018 rate, available only when both 2018 and 2023 counts are at least 20. 1,040 units. |
| `persistent_high_risk` | boolean | True when both 2018 and 2023 rates are at least 5%, with at least 20 dilapidated dwellings in both years. 34 units. |
| `near_5pp` | boolean | True when `risk_rate_2023` is within 0.5 percentage points of 5%. 32 units. |
| `near_2pp` | boolean | True when `risk_rate_2023` is within 0.5 percentage points of 2%. 238 units. |

The 20-dwelling minimum is an analyst rule, not a statutory threshold. The 5% and 2% lines are analyst thresholds used for display and discussion.

### Market 2018 and 2023

Sources: MLIT L01 and L02 official land prices and XIT001 transaction records. L01 is a January 1 reference. L02 is a July 1 reference.

| Column | Type | Definition |
|---|---|---|
| `l01_price_points_2018` | integer | Residential L01 points in 2018. |
| `l01_price_points_2023` | integer | Residential L01 points in 2023. |
| `l01_price_median_yen_m2_2018` | yen per square metre, nullable | Median residential L01 price in 2018. |
| `l01_price_median_yen_m2_2023` | yen per square metre, nullable | Median residential L01 price in 2023. |
| `l01_matched_sites_2023` | integer | L01 sites matched between 2018 and 2023. |
| `l01_matched_change_5y_pct_2023` | percent, nullable | Median matched-site L01 change, 2018 to 2023. |
| `l02_matched_change_5y_pct_2023` | percent, nullable | Median matched-site L02 change, 2018 to 2023. Robustness series. |
| `transaction_count_2018` | integer | Reported residential transactions in 2018. |
| `transaction_count_2023` | integer | Reported residential transactions in 2023. |
| `market_strict_2023` | boolean | True when 2018 and 2023 L01 points are at least 5, at least 3 L01 sites match, and 2023 transactions are at least 10. 662 units. |
| `market_thin_2023` | boolean | True when `market_strict_2023` is false. 397 units. |
| `thin_market` | boolean | Alias for `market_thin_2023` in v1. |

### Market 2024 to 2026

Sources: MLIT L01 and L02 2024 and 2026, and XIT001 2024 and 2025.

| Column | Type | Definition |
|---|---|---|
| `l01_price_points_2024` | integer | Residential L01 points in 2024. |
| `l01_price_points_2026` | integer | Residential L01 points in 2026. |
| `l01_price_median_yen_m2_2024` | yen per square metre, nullable | Median residential L01 price in 2024. H3b control. |
| `l01_matched_sites_2026` | integer | L01 sites matched between 2024 and 2026. |
| `l01_matched_change_2024_2026` | percent, nullable | Median matched-site L01 change, 2024 to 2026. H3b price outcome. |
| `l02_matched_change_2024_2026` | percent, nullable | Median matched-site L02 change, 2024 to 2026. Robustness series. |
| `transaction_count_2024` | integer | Reported residential transactions in 2024. |
| `transaction_count_2025` | integer | Reported residential transactions in 2025. |
| `transaction_change_2024_2025` | percent, nullable | `(2025 count - 2024 count) / 2024 count * 100`. Null when the 2024 count is zero. H3b transaction outcome. |
| `market_strict_forward` | boolean | True when 2024 and 2026 L01 points are at least 5, at least 3 L01 sites match, and 2023 transactions are at least 10. 665 units. |
| `forward_market_flag` | boolean | True when `market_strict_forward` and `risk_flag_2023` are both true. This is the H3b price sample. 659 units. |
| `forward_transaction_flag` | boolean | True when `forward_market_flag` and both 2024 and 2025 transactions are greater than zero. This is the H3b transaction sample. 659 units. |

The H3b sample does not require the 2018 L01 threshold. That is why it is 659 units, not 662 or 665.

### Census

Source: 2025 Census, tables 1-1 and 1-2, via e-Stat.

| Column | Type | Definition |
|---|---|---|
| `pop_2020` | integer | Population in 2020. |
| `pop_2025` | integer | Population in 2025. |
| `households_2020` | integer | Households in 2020. |
| `households_2025` | integer | Households in 2025. |
| `pop_change_rate_5y` | percent | Population change, 2020 to 2025. |
| `household_change_rate_5y` | percent | Household change, 2020 to 2025. |

`pop_2015` is not included. H3a uses `pop_2020` as the pre-registered fallback control. `age65_share_2025` is not included because the 2025 age table was not verified in Sprint 1. Age context is dropped from v1.

### Fiscal strength

Source: FY2022 Social and Demographic Statistics System, via e-Stat.

| Column | Type | Definition |
|---|---|---|
| `fiscal_strength_index` | ratio, nullable | Own-source revenue relative to standard fiscal demand. Higher is stronger. 1,036 units. |
| `fiscal_flag` | boolean | True when `fiscal_strength_index` is available. False for the 23 special wards and other missing units. |

This is fiscal strength, not full response capacity. It does not measure staffing, plan depth, akiya-bank conversion, or administrative capacity.

### Accessibility

Source: KSJ N02 rail data and S12 station passengers, FY2023.

| Column | Type | Definition |
|---|---|---|
| `station_count` | integer | Heavy-rail stations assigned to the unit. |
| `station_density_per_100km2` | float | Stations per 100 square kilometres. |
| `passengers_per_capita` | float, nullable | Annual station passengers divided by population. Missing where passenger data are insufficient. |
| `passenger_data_share` | float | Share of station passenger records available. |

## `data/processed/index_v1.csv`

One row per municipal analysis unit. 1,059 rows. Key: `region_code`. The index has no composite score.

### Identity, risk, and tiers

| Column | Type | Definition |
|---|---|---|
| `region_code` | string | Five-digit municipal code. |
| `region_name_2023` | string | Municipal name. |
| `level` | string | `city`, `designated_city`, `special_ward`, or `town_village`. |
| `prefecture_code` | string | Two-digit prefecture code. |
| `prefecture_name` | string | Prefecture name. |
| `risk_count_2023` | integer | Dilapidated other-vacant dwellings in 2023. |
| `risk_rate_2023` | percent, nullable | 2023 dilapidated other-vacant rate. Null below 20 dwellings. |
| `risk_flag_2023` | boolean | True when the 2023 rate is reportable. 1,046 units. |
| `insufficient_risk` | boolean | True when the 2023 rate is suppressed. 13 units. |
| `risk_count_2018` | integer, nullable | Dilapidated other-vacant dwellings in 2018. |
| `risk_persistence_rate_2018` | percent, nullable | 2018 rate when both counts are at least 20. 1,040 units. |
| `persistent_high_risk` | boolean | Both 2018 and 2023 rates at least 5%, with at least 20 dwellings in both years. 34 units. |
| `dilapidated_other_rate_change_2018_2023` | percentage points, nullable | 2023 rate minus 2018 rate. |
| `high_risk_level_2023` | boolean | 2023 rate at least 5%. 67 units. |
| `high_risk_trend_2023` | boolean | 2023 rate at least 5%, or rate at least 3% and 2018-2023 change at least +1 pp. 106 units. |
| `risk_tier` | string | `high` for trend-inclusive high risk, `mid` for a rate of 2% to below 5% that is not high, `low` otherwise. 106 high, 306 middle, 647 low. |

### Market and price tiers

| Column | Type | Definition |
|---|---|---|
| `market_strict_2023` | boolean | Strict 2023 market unit. 662 units. |
| `market_thin_2023` | boolean | Fails the strict 2023 definition. 397 units. |
| `l01_matched_change_5y_pct_2023` | percent, nullable | 2018-2023 L01 matched change. |
| `l02_matched_change_5y_pct_2023` | percent, nullable | 2018-2023 L02 matched change. |
| `market_strict_forward` | boolean | Forward strict market unit. 665 units. |
| `forward_market_flag` | boolean | H3b price sample. 659 units. |
| `forward_transaction_flag` | boolean | H3b transaction sample. 659 units. |
| `l01_matched_change_2024_2026` | percent, nullable | 2024-2026 L01 matched change. |
| `transaction_change_2024_2025` | percent, nullable | 2024-2025 transaction change. |
| `price_tier_2018_2023` | string | `falling` below -1%, `flat` from -1% to +1%, `rising` above +1%, or `not_measured`. |
| `price_tier_2024_2026` | string | Same cuts for the forward window. |

### Samples and context

| Column | Type | Definition |
|---|---|---|
| `h3a_sample` | boolean | 2018 L01 points at least 5, 2018 transactions at least 10, 2018 dilapidated count at least 20. 663 units. |
| `pop_2020` | integer | Population in 2020. |
| `pop_2025` | integer | Population in 2025. |
| `pop_change_rate_5y` | percent | Population change, 2020 to 2025. |
| `household_change_rate_5y` | percent | Household change, 2020 to 2025. |
| `fiscal_strength_index` | ratio, nullable | FY2022 fiscal strength. 1,036 units. |
| `fiscal_flag` | boolean | True when fiscal strength is available. |
| `station_density_per_100km2` | float | Stations per 100 square kilometres. |
| `passengers_per_capita` | float, nullable | Annual station passengers divided by population. |
| `passenger_data_share` | float | Share of station passenger records available. |

## `outputs/market_partition.csv`

Long 3 risk by 4 outcome table. 24 rows: two windows, three risk tiers, four outcome tiers.

| Column | Type | Definition |
|---|---|---|
| `window` | string | `2018_2023` or `2024_2026`. |
| `risk_tier` | string | `high`, `mid`, or `low`. |
| `outcome_tier` | string | `falling`, `flat`, `rising`, or `not_measured`. |
| `count` | integer | Units in the cell. Includes zero-count cells. |

Each window sums to 1,059 units.

## `data/processed/market_panel_forward.csv`

One row per municipal unit and year. 3,177 rows. Key: `region_code` and `year`.

| Column | Type | Definition |
|---|---|---|
| `region_code` | string | Five-digit municipal code. |
| `year` | integer | 2024, 2025, or 2026. |
| `transaction_count_land` | integer, nullable | Reported residential land-only transactions. |
| `transaction_count_house` | integer, nullable | Reported residential land-and-building transactions. |
| `transaction_count_condo` | integer, nullable | Reported residential condominium transactions. |
| `transaction_land_median_unit_price_yen_m2` | yen per square metre, nullable | Median land-only unit price. |
| `transaction_house_median_price_yen` | yen, nullable | Median land-and-building total price. |
| `transaction_condo_median_unit_price_yen_m2` | yen per square metre, nullable | Median condominium unit price. |
| `transaction_count` | integer, nullable | Sum of the three transaction counts. Null for 2026. |
| `l01_price_points` | integer, nullable | Residential L01 points. Null for 2025. |
| `l01_price_median_yen_m2` | yen per square metre, nullable | Median residential L01 price. Null for 2025. |
| `l01_matched_sites` | integer, nullable | L01 sites matched between 2024 and 2026. Defined on the 2026 row. |
| `l01_matched_change_2024_2026` | percent, nullable | Median matched-site L01 change, 2024 to 2026. Defined on the 2026 row. |
| `l02_price_points` | integer, nullable | Residential L02 points. Null for 2025. |
| `l02_price_median_yen_m2` | yen per square metre, nullable | Median residential L02 price. Null for 2025. |
| `l02_matched_sites` | integer, nullable | L02 sites matched between 2024 and 2026. Defined on the 2026 row. |
| `l02_matched_change_2024_2026` | percent, nullable | Median matched-site L02 change, 2024 to 2026. Defined on the 2026 row. |
| `transaction_change_2024_2025` | percent, nullable | Transaction change from 2024 to 2025. Defined on the 2025 row. |

## Missing data rules

- No values are imputed for the 682 municipalities outside the survey, the 29 towns dropped after 2018, or the 23 special wards without municipal fiscal strength.
- Counts below 20 suppress the risk rate and the persistence rate.
- Special wards keep risk and market values but have null fiscal strength.
- Thin market units keep their risk values but are not ranked on price change.
- `data/processed/market_panel_forward.csv` uses null for years where a series does not exist, not zero.

## Attribution

Housing and Land Survey, 2025 Census, and FY2022 fiscal data: Statistics Bureau of Japan and e-Stat.

Land prices and transactions: MLIT Real Estate Information Library and National Land Numerical Information.

Boundaries and rail data: MLIT National Land Numerical Information.
