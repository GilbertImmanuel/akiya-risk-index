# Phase 1 pre-registration

**Date:** 2026-12-02
**Status:** Drafted before the first Phase 1 model run
**Hash:** see `outputs/pre_registration_hash.txt`

This file fixes the H3a and H3b models, samples, decision rules, and sign readings before the regression is run. Do not change the model or sample after the hash is recorded. If a change is unavoidable, record a dated amendment and report both versions.

## H3a: price-risk association, 2018 to 2023

**Question:** Did high-risk places in 2018 see weaker price growth through 2023?

**Sample**

- 2018 L01 residential points at least 5.
- 2018 reported residential transactions at least 10.
- 2018 dilapidated other-vacant dwellings at least 20.
- n = 663.

**Model**

```
l01_matched_change_5y_pct_2023
  ~ risk_rate_2018
  + log(l01_price_median_yen_m2_2018)
  + log(pop_2015)
  + log(transaction_count_2018 + 1)
  + prefecture fixed effects
```

**Estimation**

- Equal-weighted primary.
- Matched-site-weighted robustness.
- Prefecture-clustered standard errors.
- L02 matched change as a robustness check, not independent confirmation.
- If 2015 population is unavailable, use 2020 population and label it a mid-period control.

**Primary quantity**

The top-versus-bottom risk quintile difference in 2018-2023 L01 matched change, in percentage points.

**Decision rule**

- Negative and precise: consistent with the market reflecting the risk over the period.
- Positive and precise: consistent with the risk not being reflected. Lag candidate.
- Near zero or wide: inconclusive.
- Precise means a 95% interval that excludes zero and a top-bottom difference of at least 2 percentage points.
- The same sign must hold in L01 and L02 and in the equal-weighted and matched-site-weighted models. If not, the result is inconclusive.

## H3b: market-lag test, 2023 to 2026

**Question:** Is current risk still not reflected in prices and transactions?

**Timing**

The 2023 risk is measured in October 2023. L01 2024 refers to January 2024. L01 2026 refers to January 2026. Do not use L01 2023, because January 2023 precedes the risk measure.

**Sample**

- 2023 dilapidated other-vacant dwellings at least 20.
- 2023 reported residential transactions at least 10.
- 2024 L01 residential points at least 5.
- 2026 L01 residential points at least 5.
- At least 3 L01 sites matched between 2024 and 2026.
- Coverage gate: at least 398 units, or 60% of the 662 strict units. The gate is not the final estimation sample. The final n is reported after the joins.

**Outcome 1: price change**

```
l01_matched_change_2024_2026
  ~ risk_rate_2023
  + log(l01_price_median_yen_m2_2024)
  + log(pop_2020)
  + log(transaction_count_2023 + 1)
  + prefecture fixed effects
```

**Outcome 2: transaction change**

```
transaction_change_2024_2025
  ~ risk_rate_2023
  + log(transaction_count_2023 + 1)
  + log(pop_2020)
  + prefecture fixed effects
```

**Estimation**

- Equal-weighted primary.
- Matched-site-weighted robustness for the price model.
- Prefecture-clustered standard errors.
- L02 2024-2026 as a robustness check.
- 2026 Q1-Q2 XIT001 is an optional update, not the headline.

**Primary quantity**

The top-versus-bottom risk quintile difference in each outcome, in percentage points.

**Decision rule**

- Positive and precise: consistent with a lag. Lag candidate.
- Negative and precise: consistent with the market already adjusting. Reflected.
- Near zero or wide: inconclusive.
- Precise means a 95% interval that excludes zero and a top-bottom difference of at least 2 percentage points.

## Sign combinations

| H3a, 2018-2023 | H3b price, 2024-2026 | H3b transactions, 2024-2025 | Reading |
|---|---|---|---|
| Negative | Positive | Positive or flat | Lag: risk reflected through 2023, current risk not yet reflected |
| Negative | Negative | Negative | Reflected throughout |
| Positive | Positive | Positive | Not reflected throughout |
| Mixed | Mixed | Mixed | Inconclusive; report each estimate |
| Not testable | Not testable | Not testable | H3a association only; lag question not testable |

A negative H3a plus a positive H3b is the core lag story, not a contradiction.

## Freeze rules

- The pre-registration hash is recorded before the first H3a or H3b run.
- The model and sample are frozen on 2027-01-08.
- The results are frozen on 2027-01-15.
- No post-hoc control, sample, or window change after the first run.
- If a data problem forces a change, record a dated amendment and report both versions.
- The case studies informed the design. They are not independent validation.

## Data and code

- Panel: `data/processed/panel_v1.csv`
- Index: `data/processed/index_v1.csv`
- Validation: `src/06_validate.py`
- Results: `outputs/validation_report.md`, `outputs/hypothesis_results.csv`
