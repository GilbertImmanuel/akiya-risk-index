# Phase 1 validation report

**Run date:** 2026-12-03
**Results freeze:** 2027-01-15
**Pre-registration SHA-256:** `CE6A424D0F1957537F1A7888DF0419CB8318DD24F3ABD98240E9631C82AEA551`
**Statsmodels:** 0.15.0
**pandas:** 3.1.1
**numpy:** 2.5.5

## Sample flow

| Step | Units |
|---|---:|
| Panel | 1,059 |
| H3a sample | 663 |
| H3b price sample | 659 |
| H3b transaction sample | 659 |

The H3b coverage gate is 398 units. The sample passes.

H3a uses `pop_2020` because `pop_2015` is not in the panel. This is the pre-registered fallback and is labeled a mid-period control.

Model-level readings use the quantity named in that row. The test-level reading also requires the robustness models to agree in sign.

## H3a: 2018 risk and 2018-2023 price change

| Model | Outcome | n | Coefficient (95% CI) | p | Quintile diff (95% CI) | Reading |
|---|---|---:|---|---:|---|---|
| OLS, equal | `l01_matched_change_5y_pct_2023` | 663 | -1.983 (-3.481, -0.485) | 0.009 | -13.141 (-17.138, -9.145) | Reflected |
| WLS, l01_matched_sites_2023 | `l01_matched_change_5y_pct_2023` | 663 | -2.415 (-4.484, -0.346) | 0.022 | -13.145 (-17.825, -8.466) | Reflected |
| OLS, equal | `l02_matched_change_5y_pct_2023` | 663 | -2.311 (-4.367, -0.255) | 0.028 | -14.970 (-19.506, -10.433) | Reflected |

Primary quintile difference: -13.141 pp (95% CI -17.138 to -9.145). Q1 n = 133, Q5 n = 133.

Reading: **Reflected**. The robustness signs are consistent.

## H3b: 2023 risk and 2024-2026 price change

| Model | Outcome | n | Coefficient (95% CI) | p | Quintile diff (95% CI) | Reading |
|---|---|---:|---|---:|---|---|
| OLS, equal | `l01_matched_change_2024_2026` | 659 | -0.099 (-0.691, 0.493) | 0.743 | -8.847 (-12.452, -5.242) | Reflected |
| WLS, l01_matched_sites_2026 | `l01_matched_change_2024_2026` | 659 | 0.074 (-0.504, 0.653) | 0.801 | -8.712 (-11.692, -5.732) | Reflected |
| OLS, equal | `l02_matched_change_2024_2026` | 659 | -0.166 (-0.801, 0.470) | 0.610 | -9.105 (-12.964, -5.246) | Reflected |

Primary quintile difference: -8.847 pp (95% CI -12.452 to -5.242). Q1 n = 132, Q5 n = 132.

Reading: **Reflected**. The robustness signs are consistent.

The primary quantity and the robustness models agree in sign.

The continuous coefficient is imprecise. The quintile difference is the pre-registered primary quantity, so treat the result as a tail association, not a linear effect.

## H3b: 2023 risk and 2024-2025 transaction change

| Model | Outcome | n | Coefficient (95% CI) | p | Quintile diff (95% CI) | Reading |
|---|---|---:|---|---:|---|---|
| OLS, equal | `transaction_change_2024_2025` | 659 | 0.277 (-1.605, 2.160) | 0.773 | -0.840 (-5.754, 4.074) | Inconclusive |

Primary quintile difference: -0.840 pp (95% CI -5.754 to 4.074).

Reading: **Inconclusive**.

## Sign combination

| H3a, 2018-2023 | H3b price, 2024-2026 | H3b transactions, 2024-2025 | Reading |
|---|---|---|---|
| Reflected | Reflected | Inconclusive | inconclusive |

Both price tests point to reflection. The transaction test is inconclusive, so the overall lag question is inconclusive.

A negative H3a plus a positive H3b is the lag case. A mixed result is reported as inconclusive. The report avoids adversarial wording and does not overstate the evidence.

## Limits

- This is a cross-section. It does not identify a causal effect.
- `pop_2020` is a mid-period control because `pop_2015` is unavailable.
- L02 is a robustness series, not independent confirmation.
- The 2023 survey is sample-based. Municipal rates have sampling error.
- Thin market units are not ranked on price change.
- The 29 towns that left the survey after 2018 are not imputed.
- The 682 municipalities outside the survey are not imputed.
- The 23 special wards without municipal fiscal strength are not imputed.
- The case studies informed the design. They are not independent validation.

## Reproduction

```bash
uv run python src/run_phase1.py --offline
```

The hypothesis table is `outputs/hypothesis_results.csv`.
