# Phase 1 design: a defensible v1

**Author:** GilbertImmanuel
**Date:** 2026-12-02
**Status:** Approved by the project owner on 2026-12-02
**Scope:** 1,059 municipal units; 2018 to 2023 vacancy core; 2024 to 2026 market-lag test

## 1. Decision summary

Phase 1 v1 is a diagnostic atlas of current structural vacancy risk and market adjustment. It is not a four-lens policy index. The design keeps the primary question and drops the parts that the evidence cannot support in the available time.

**v1 ships**

- A 1,059-unit panel with flags and a data dictionary.
- A headline risk measure: the 2023 dilapidated other-vacant rate, with a 20-dwelling minimum.
- A 2018 to 2023 price-risk association test (H3a).
- A 2023 to 2026 market-lag test (H3b) using L01 2024 and 2026 and XIT001 2024 and 2025.
- A forward market table, plus a separate 2018-2023 adjustment table.
- Descriptive activation, fiscal strength, and demographic context.
- One new map mode: market change, with thin units hatched.
- A 10 to 15 page report, a methods note, and open data.

**v1 defers to v1.1**

- The scored pressure lens and supply-inertia block.
- The four-quadrant policy typology.
- A six-layer map.
- H4, H5, and H6 as formal tests.
- PCA and policy weights as headline alternatives.
- Monte Carlo and leave-one-prefecture-out sensitivity.

**Coverage at a glance**

| Gap | Size | Treatment |
|---|---:|---|
| Municipalities outside the survey | 682 | Coverage appendix; no imputation |
| The 29 towns in 2018 but not 2023 | 29, a subset of the 682 | 2018 values listed; no 2023 imputation |
| Special wards without municipal fiscal strength | 23 | Fiscal strength not available; no Tokyo-wide value |
| Units that fail the strict market definition | 397 | Market not measurable; hatched |
| Units with fewer than 20 dilapidated dwellings | 13 | Risk rank suppressed; not zero |
| Units with 2023 but no 2018 vacancy data | 2 | 2023 risk only; no persistence |

**Stage F compliance**

| Stage F condition | How v1 meets it |
|---|---|
| 1. 1,059 units; no all-Japan ranking; no imputation for the 682 | Index universe fixed at 1,059; coverage appendix; no imputation |
| 2. 2018-2023 core; 2013/2008 context; 2 units flagged 2023-only | Methods note; 上富田町 and 川越町 flagged |
| 3. Akiya-bank dummy only with a definitive status for 1,006 units | No dummy; aggregates only |
| 4. 397 strict-market units flagged; no rank on thin price cells | Thin flag and market not measurable hatch |
| 5. No fiscal imputation for the 23 special wards | Fiscal strength marked not available |
| 6. Sample-based uncertainty; no causal claims | Approximate survey band; association language |
| 7. Cover the 682 in an appendix and cases; state 5.6% and 10.0% | Coverage appendix; both shares stated |
| 8. Case studies illustrate, not validate | Cases linked, not used as validation |
| 9. State 2013/2008 limits; level correlation and boundary flags | Methods note: 812/815 and 805/815; 1 and 35 boundary changes; 0.9951 and 0.9899 level correlation |
| 10. Retry the akiya list; add dummy and rerun if it passes | Retry by 2027-01-08; add descriptive dummy and rerun if the 1,006-unit test passes |
| 11. Deliver the index, validation note, report, map update, and open data | All five are in the v1 contract |

The scope change is evidence-led, not a schedule excuse. The four lenses are strongly correlated. The policy typology's reuse cell is too small to interpret. Housing starts cover none of the 244 towns and villages. The six-layer map would exceed the page payload. A smaller v1 answers the primary question and leaves a credible path to v1.1.

## 2. Problem and constraints

The project asks two questions:

1. Which municipalities face persistent structural vacancy risk?
2. Is that risk already reflected in local housing markets, or is it accumulating where prices and transactions have not yet adjusted?

The second question is the contribution. A ranking alone is not enough.

The design must keep the Stage F conditions in the table above. It also has three data constraints:

- The 1,057 balanced panel is a 2023-survivor cohort. Persistence and change must be labeled as survivor estimates.
- The market test must have the correct time order. A risk score that contains the 2023 endpoint cannot test whether 2023 risk is priced.
- The pressure lens must not treat missing housing starts as zero. Housing starts cover all 815 cities and wards but none of the 244 towns and villages.

## 3. Terms

- **L01:** MLIT official land price survey (地価公示), a January 1 price reference.
- **L02:** MLIT prefectural land price survey (都道府県地価調査), a July 1 price reference and a robustness series.
- **XIT001:** MLIT Real Estate Information Library transaction records.
- **Strict market unit:** at least five L01 residential points in 2018 and 2023, at least three L01 sites matched between 2018 and 2023, and at least ten reported residential transactions in 2023.
- **Thin market unit:** a unit that fails the strict definition. There are 397.
- **H3a:** the 2018 risk to 2018-2023 price-change association.
- **H3b:** the 2023 risk to 2024-2026 price-change and 2024-2025 transaction-change lag test.
- **H1:** high total vacancy with low other vacancy is dominated by secondary residences.
- **H2:** demand contraction explains the level of structural vacancy, and supply inertia explains persistence.
- **H4:** akiya-bank participation and listing intensity versus risk.
- **H5:** prefecture policy designations versus risk.
- **H6:** a risk and activation typology.
- **SSDSE:** the e-Stat Social and Demographic Statistics System, the source of the FY2022 fiscal strength index.
- **KSJ:** MLIT National Land Numerical Information, the source of boundaries, rail, and station passenger data.
- **Persistent high risk:** the 2018 rate and the 2023 rate are both at or above 5%, for units with at least 20 dilapidated dwellings in both years. This is a context flag, not a score.
- **Fiscal strength:** the FY2022 fiscal strength index, own-source revenue relative to standard fiscal demand. It is not staffing, plan depth, akiya-bank conversion, or response capacity.

## 4. Evidence and source audit

### 4.1 Verified inputs

| Input | Source | Year | Coverage | Status |
|---|---|---|---:|---|
| Vacancy and dwellings | Housing and Land Survey via e-Stat, tables 34-2 and 1-2-1 | 2023 | 1,059/1,059 | Verified |
| Vacancy and dwellings | Housing and Land Survey via e-Stat, tables 35-2 and 1-2-1 | 2018 | 1,057/1,059 | Verified |
| Population and households | 2025 Census via e-Stat, tables 1-1 and 1-2 | 2025 | 1,059/1,059 | Verified |
| Population, 2015 | 2015 Census via e-Stat | 2015 | To verify | Candidate |
| Fiscal strength | FY2022 SSDSE via e-Stat | 2022 | 1,036/1,059 | Verified |
| Accessibility | KSJ N02 and S12 | 2023 | 1,059/1,059 | Verified |
| Market prices and transactions | MLIT L01, L02, XIT001 | 2018, 2023 | 662/1,059 strict | Verified |
| Forward transactions | MLIT XIT001 | 2024, 2025, 2026 Q1-Q2 | 47 prefectures available; municipal coverage to verify | Available |
| Forward land prices | MLIT L01 and L02 | 2024, 2025, 2026 | Files available; municipal coverage to verify | Available |

### 4.2 Candidate and deferred inputs

| Input | Source | Coverage | Decision |
|---|---|---|---|
| Age structure | 2025 Census age table, or 2020 Census fallback | To verify | Descriptive only |
| IPSS projections | IPSS FY2023 municipal projections | 1,728 municipalities | Defer to v1.1 |
| Housing starts | e-Stat Building Starts Survey, table 16 | 815/1,059; 0/244 towns and villages | Defer |
| Old stock | 2023 Housing and Land Survey construction-year table | To verify | Defer |
| Migration | 2025 Census residence five years ago, or resident register migration | To verify | Defer |
| DID share | 2020 Census DID table | To verify | Defer |
| Municipal vacant-house plans | MLIT survey, 2025-03-31 | 1,541/1,741; summary PDF only | Descriptive only |
| Support corporations | MLIT list, 2026-01-31 | 103 municipalities | Descriptive only |
| Akiya-bank municipal list | AtHome and LIFULL | Blocked | No dummy unless the 1,006-unit test passes |

Housing starts are the clearest example of why the pressure lens waits. Table 16 covers all 815 cities and wards but none of the 244 towns and villages. A scored pressure index would drop every town or treat missing starts as zero. Both are wrong.

Plan adoption and support corporations are also too sparse to score. Fiscal strength is the only capacity-related variable with broad coverage. The report calls it **fiscal strength**, not response capacity.

## 5. Headline risk measure

### 5.1 Formula

For unit `i`:

```
risk_rate_2023_i = 100 * vacant_other_dilapidated_2023_i / total_dwellings_2023_i
```

The headline is the 2023 dilapidated other-vacant rate. It is not a composite. The measure is direct, reproducible, and already used by the public map.

### 5.2 Minimum-count rule

A rate built from a handful of houses is unstable. The design suppresses the rank when the unit has fewer than 20 dilapidated other-vacant dwellings in 2023.

- 13 units have fewer than 20 in 2023.
- 10 of those have zero.
- 1,046 units receive a headline risk value.
- The 13 suppressed units are shown as insufficient evidence, not zero.
- Five units have fewer than 20 in 2018, and two have no 2018 value. One of the five overlaps with the 2023 low-count group. This is why persistence covers 1,040 units, not 1,046.

The 20-dwelling cut is an analyst threshold chosen before scoring. It is not a statutory or policy threshold. The report shows the count beside the rate and states the cut.

### 5.3 Map classes

The risk map uses the raw rate, not a percentile rank. Fixed classes, with half-open intervals:

| Class | Rate |
|---|---|
| 1 | below 1% |
| 2 | 1% to below 2% |
| 3 | 2% to below 3% |
| 4 | 3% to below 5% |
| 5 | 5% to below 7% |
| 6 | 7% or more |

The 5% line is an analyst threshold used for discussion. It is not a legal or national policy cut. The report says "67 units, 6.3% of the panel" when it uses the level-only label.

### 5.4 Two high-risk definitions

The design uses two definitions and states which one is in use.

**Level-only high risk:** 2023 rate at or above 5%.

- 67 units, 6.3% of the panel.
- 15 have a strict market score.
- 52 are thin market units.
- This is the map's top class and the simplest level cut.

**Trend-inclusive high risk:** 2023 rate at or above 5%, or 2023 rate at or above 3% and the 2018-2023 change at least +1 percentage point.

- 106 units, 10.0% of the panel.
- 30 have a strict market score.
- 76 are thin market units.
- This is the report's high-risk label. It includes 会津坂下町 (4.05%, +1.99 pp) and 山陽小野田市 (3.62%, +1.61 pp), which the case studies treat as lag candidates.

The report uses the trend-inclusive definition for the high-risk count and the forward market table. It shows the level-only definition as a supplementary cut. The map's 5% class remains a display break.

### 5.5 Persistence context

Persistence is a context column, not part of the headline score. The design reports the 2018 dilapidated other-vacant rate for units with at least 20 dilapidated dwellings in both years.

- 1,040 units have both counts.
- The 2018 rate is shown beside the 2023 rate.
- The persistent high-risk flag is 2018 rate at or above 5% and 2023 rate at or above 5%. There are 34 such units.
- The report does not rank units on a weighted level-plus-change score.

The reason is arithmetic. Level, persistence, and change overlap. A weighted score with 2023 level, 2018 level, and 2018-2023 change is mostly the 2023 level. A direct rate is more honest than a composite that hides its own weights.

### 5.6 The 2023-survivor caveat

The 1,057 balanced panel is not a random sample of the 2018 universe. Twenty-nine towns were in the 2018 survey but not the 2023 survey, likely because they fell below the 15,000 population threshold. They are a subset of the 682.

| Group | n | Mean 2018 rate | Median | 75th percentile | Share at or above 5% |
|---|---:|---:|---:|---:|---:|
| 29 dropped towns | 29 | 4.10% | 3.28% | 4.71% | 24.1% |
| 1,057 panel, 2018 values | 1,057 | 2.27% | 1.91% | 3.04% | 7.0% |
| 1,059 panel, 2023 values | 1,059 | 2.04% | 1.55% | 2.77% | 6.3% |

The full 2018 cohort of 1,086 units has a high-risk share of 7.5%, versus 7.0% in the 1,057 panel and 6.3% in the 2023 panel. The aggregate difference is small, but the tail is not. The places that left the survey were more likely to be high-risk.

The design adds a coverage and attrition appendix with the 29 towns and their 2018 rates. It does not impute 2023 values. The report says the 7.0% to 6.3% decline is an **upper bound on improvement**. Part of the decline may be attrition, not repair.

## 6. Market tests

The design replaces the original H3 with two tests. Both are pre-specified before the Phase 1 regression. A pre-registration file records the models, samples, and decision rules, and is committed with a SHA-256 hash before the first model run. The case studies informed the design, so the report discloses that the cases are not independent validation.

### 6.1 Sign logic

The project defines "reflected" and "not reflected" as follows:

- **Reflected:** high-risk places have weaker price growth. This is consistent with the market having adjusted, but the design does not identify causality.
- **Not reflected:** high-risk places have flat or rising prices. This is consistent with risk not yet being reflected. It is the lag candidate, not proof.
- **Inconclusive:** the estimate is near zero or too imprecise to separate the two.

This is the reading used in the case synthesis. Falling prices in a high-risk place are not evidence that the market is ignoring risk. A positive price change in a high-risk place is the lag-like signal.

### 6.2 H3a: price-risk association, 2018 to 2023

**Question:** Did high-risk places in 2018 see weaker price growth through 2023?

**Sample:** units with 2018 L01 points at least 5, 2018 transactions at least 10, and at least 20 dilapidated other-vacant dwellings in 2018. n = 663. The sample is defined on 2018 data only. It does not select on 2023 market thickness.

**Model:**

```
l01_matched_change_5y_pct_2023
  ~ risk_rate_2018
  + log(l01_price_median_yen_m2_2018)
  + log(pop_2015)
  + log(transaction_count_2018 + 1)
  + prefecture fixed effects
```

- Equal-weighted primary.
- Matched-site-weighted robustness.
- Prefecture-clustered standard errors.
- L02 matched change as a robustness check, not independent confirmation.
- Station density is not a control. It is a 2023 variable and would be post-treatment. It stays in the descriptive context.
- If 2015 population is not available, use 2020 population and label it a mid-period control.

**Reading:**

- Negative and precise: consistent with the market reflecting the risk over the period.
- Positive and precise: consistent with the risk not being reflected. Lag candidate.
- Near zero or wide: inconclusive.

H3a is an association test. It cannot prove that the market was slow. The 2018 price level control reduces, but does not remove, the possibility that the 2018 price already contained the risk.

### 6.3 H3b: market-lag test, 2023 to 2026

**Question:** Is current risk still not reflected in prices and transactions?

**Timing:** the 2023 risk is measured in October 2023. L01 2024 refers to January 2024, after the risk measure. L01 2026 refers to January 2026. The window is clean. Do not use L01 2023, because January 2023 precedes the October 2023 risk measure.

**Sample:** units with at least 20 dilapidated other-vacant dwellings in 2023, at least 10 reported transactions in 2023, at least 5 L01 points in 2024 and 2026, and at least 3 matched L01 sites between 2024 and 2026. The sample is defined on 2023 baseline data and 2024-2026 price points, not on 2025 transactions.

The flow is 1,059 units, 1,046 with a reportable 2023 risk rate, 659 with the pre-registered 2023 baseline and 2024/2026 L01 sample, and N with complete outcomes. The estimation sample must contain at least 398 units. If N is below 398, H3b is not testable. The validation report shows the flow table and the final n.

**Outcomes:**

1. L01 matched change, 2024 to 2026.
2. XIT001 transaction change, 2024 to 2025.

The transaction outcome is why the design says "prices and transactions." The transaction count is not only a sample gate.

**Model for prices:**

```
l01_matched_change_2024_2026
  ~ risk_rate_2023
  + log(l01_price_median_yen_m2_2024)
  + log(pop_2020)
  + log(transaction_count_2023 + 1)
  + prefecture fixed effects
```

**Model for transactions:**

```
transaction_change_2024_2025
  ~ risk_rate_2023
  + log(transaction_count_2023 + 1)
  + log(pop_2020)
  + prefecture fixed effects
```

- Equal-weighted primary.
- Matched-site-weighted robustness for the price model.
- Prefecture-clustered standard errors.
- L02 2024 and 2026 as a robustness check.
- 2026 Q1-Q2 XIT001 is an optional update, not the headline.

**Reading:**

- Positive and precise: high current risk with flat or rising prices or transactions. Consistent with a lag; lag candidate.
- Negative and precise: consistent with the market already adjusting. Reflected.
- Near zero or wide: inconclusive.

### 6.4 Decision rule and sign combinations

The primary quantity is the top-versus-bottom risk quintile difference, not a significance test on a coefficient. The rule:

- A difference of at least 2 percentage points in the expected direction.
- A 95% interval that excludes zero.
- The same sign in L01 and L02.
- A stable sign in the equal-weighted and matched-site-weighted models.

If the sign is unstable, the result is inconclusive. The report does not use the word "contradicted." It says "not consistent with the lag hypothesis in this cross-section."

The four sign combinations are pre-specified:

| H3a, 2018 to 2023 | H3b, 2023 to 2026 | Reading |
|---|---|---|
| Negative | Positive | Risk reflected through 2023, current risk not yet reflected. This is the core lag story. |
| Negative | Negative | Risk reflected throughout the period. |
| Positive | Positive | Risk not reflected throughout the period. |
| Positive | Negative | Adjustment reversed. Report as a descriptive reversal, not a lag. |
| Either null | Either null | Inconclusive. |

A negative H3a plus a positive H3b is not a contradiction. It is the case the project is looking for.

Decision truth table:

| H3a, 2018-2023 | H3b price, 2024-2026 | H3b transactions, 2024-2025 | Reading |
|---|---|---|---|
| Negative, precise | Positive, precise | Positive or flat | Lag: risk reflected through 2023, current risk not yet reflected |
| Negative, precise | Negative, precise | Negative | Reflected throughout |
| Positive, precise | Positive, precise | Positive | Not reflected throughout |
| Mixed | Mixed | Mixed | Inconclusive; report each estimate |
| Not testable | Not testable | Not testable | H3a association only; lag question not testable |

The model, sample, and decision rules are frozen on 2027-01-08 before the first run. The results are frozen on 2027-01-15.

### 6.5 Hypothesis-results table

The report includes this table before the results narrative:

| Test | Sample | Estimate | 95% interval | Reading |
|---|---:|---:|---|---|
| H3a, 2018 risk to 2018-2023 change | 663 | To fill | To fill | Reflected / not reflected / inconclusive |
| H3b price, 2023 risk to 2024-2026 change | To fill | To fill | To fill | Lag / reflected / inconclusive / not testable |
| H3b transactions, 2023 risk to 2024-2025 change | To fill | To fill | To fill | Lag / reflected / inconclusive / not testable |
| L02 robustness | To fill | To fill | To fill | Robustness only |

The report also includes a "not tested in v1" table for H1, H2, H4, H5, and H6, with the reason and the descriptive evidence that is still shown.

## 7. Market tables

The design replaces the four-quadrant typology with a 3 risk by 4 outcome partition table on all 1,059 units. It is not a 3x2 table. The fourth outcome column, "not measured," keeps the thin units and low-count units in the frame. Risk tiers use the trend-inclusive definition:

- High: 2023 rate at or above 5%, or 2023 rate at or above 3% and change at least +1 pp.
- Middle: 2023 rate 2% to below 5%, not high.
- Low: 2023 rate below 2%.

Price tiers for strict units:

- Falling: below -1%.
- Flat: -1% to +1%.
- Rising: above +1%.
- Not measured: thin market or fewer than 20 dilapidated dwellings.

The 2018-2023 adjustment table, on all 1,059 units:

| Risk tier | Falling | Flat | Rising | Not measured | Total |
|---|---:|---:|---:|---:|---:|
| High | 23 | 6 | 1 | 76 | 106 |
| Middle | 114 | 21 | 16 | 155 | 306 |
| Low | 174 | 87 | 215 | 171 | 647 |
| Total | 311 | 114 | 232 | 402 | 1,059 |

This table is a partition. It is the 2018-2023 adjustment view, not the lag test. The high row has 30 strict units and 76 thin units. The low "not measured" column includes 166 thin units and 5 strict units with fewer than 20 dilapidated dwellings.

The forward table for the lag test uses 2023 risk tiers and 2024-2026 price change. It will be filled after the forward data pull. It has the same partition structure. The report does not call the 2018-2023 table a lag test.

The 5% level-only cut is shown as a supplementary table: 67 total, 15 strict, 52 thin. It is not the main high-risk definition.

## 8. Descriptive context

The design reports context variables without scoring them. The review found that risk, activation, and fiscal strength are strongly correlated, and that the typology's reuse cell is too small to interpret.

### 8.1 Activation context

- Heavy-rail station density per 100 km2.
- Station passengers per capita, with a coverage flag. Passenger data are non-null for 913 of 1,059 units; 257 have less than 50% station coverage.
- L01 median residential land price, 2023.
- Transaction liquidity per 1,000 dwellings, 2023.

Price change is not an activation input. It is the H3 outcome. Including it in activation would make the lag test circular.

The report shows activation as a context table and a scatter against risk. It does not create an activation score or a map layer. The report uses "activation context," not "activation potential."

### 8.2 Fiscal strength context

- FY2022 fiscal strength index, continuous.
- 1,036 units have a value.
- 23 special wards have no municipal fiscal-strength index and are marked not available.
- 359 units are below 0.5, 305 are between 0.5 and 0.7, and 372 are at or above 0.7.

The report does not use 0.5 or 0.7 as policy cuts. It shows the distribution and labels the bands "display bands." The FY2022 value is five years before release. The direction of bias is unknown. Treat it as a slow-moving proxy for revenue capacity, not a current budget measure. Update to FY2024 or FY2025 if available before release.

### 8.3 Pressure context

The scored pressure lens is deferred. The report includes two descriptive columns if the data pass the audit:

- Population change, 2020 to 2025 from the 2025 Census.
- Age 65 and over share, 2025, or 2020 if the 2025 age table is not available.

Housing starts, old stock, migration, and the demolition proxy are not scored. Housing starts cover 815 of 1,059 units and none of the 244 towns and villages. The demolition proxy is a residual of two sample estimates and is not reliable at municipal scale.

### 8.4 Descriptive akiya and policy context

- 47 prefecture akiya-bank participation rates, 2026.
- No municipal dummy unless the 1,006-unit test passes.
- Prefecture policy designations if a current table is available, descriptive only.
- No formal H4 or H5 test in v1. The report labels them "not tested; descriptive context."

## 9. Coverage and missing data

The report has a named limits section with five subsections. The decision summary also carries the coverage table.

### 9.1 Akiya-bank gap

- 1,155 participating municipalities, 750 listing, 20,089 chart-label listings, 20,010 October month-end, about 29,000 cumulative transactions.
- The municipal list is blocked. AtHome 503 and LIFULL 403 on 2026-12-02.
- No municipal dummy unless a current list gives a definitive status for at least 1,006 of 1,059 units.
- National and prefecture aggregates are descriptive context only.

### 9.2 682 missing municipalities

- 682 towns and villages outside the survey.
- 500,360 of 9,001,600 vacant dwellings, 5.6%.
- 89,240 of 895,300 dilapidated other-vacant dwellings, 10.0%.
- These are national-minus-covered residuals, not direct counts.
- The 29 dropped towns are a subset of the 682. They are the only part with 2018 values in the crosswalk; the other 653 have no 2018 match.
- The report includes a coverage appendix. It does not impute.

### 9.3 29 dropped towns

- 29 towns in the 2018 survey but not the 2023 survey.
- 2018 mean dilapidated rate 4.10%, versus 2.27% in the 1,057 panel.
- 24.1% were at or above 5%, versus 7.0% in the panel.
- The coverage appendix lists them and their 2018 rates. No 2023 imputation.
- The 7.0% to 6.3% decline is an upper bound on improvement. Attrition may explain part.

### 9.4 Special wards

- 23 special wards have no municipal fiscal-strength index.
- They remain in the risk and market panels.
- Fiscal strength is marked not available on the map and in the table. No Tokyo-wide value is imputed.

### 9.5 Thin market and low-count units

- 662 units pass the strict market definition.
- 397 fail the full strict definition.
- 391 are thin by the 2023 L01 and transaction thresholds.
- The 397 are shown as market not measurable in the market mode. They are not ranked on price change.
- 13 units have fewer than 20 dilapidated dwellings in 2023. They are shown as insufficient evidence in the risk mode.
- 2 units, 上富田町 and 川越町, have 2023 vacancy data but no 2018 comparison. They are flagged as 2023-only.

## 10. Uncertainty

The design uses three checks, not a false confidence interval.

1. **Minimum count.** The risk rank is suppressed below 20 dilapidated dwellings. The count is shown beside the rate.
2. **Approximate survey band.** The Housing and Land Survey has published target standard errors of about 5% for cities and 10% for towns and villages. The report uses these as an approximate relative error band for the rate, labeled "approximate survey band." It is not a municipal confidence interval. The band is displayed in the risk table and used to flag units within 0.5 percentage points of the 5% and 2% cuts. There are 238 units within 0.5 percentage points of the 2% cut, so the 2% cut also needs a threshold-adjacent flag.
3. **Reference-set sensitivity.** The report shows how the top and bottom 10% of the risk ranking change under a 1,000-draw unit bootstrap with seed `20261202`, percentile intervals, and the same 20-dwelling minimum count in every draw. It labels this "rank stability," not "confidence interval." It does not use the 20-rank flag. The review found that flag would mark 93% of the panel.

## 11. Publication

### 11.1 Map v2

The v1 map already shows six indicators. Map v2 adds one mode, not six layers.

**New mode: market change, 2018 to 2023**

- L01 matched five-year change.
- Values only for strict units.
- Fixed classes, half-open: below -10%, -10% to below -5%, -5% to below 0%, 0% to below 5%, 5% to below 10%, 10% or more.
- The 397 thin units are hatched "market not measurable." They are visible in the mode, not blank.
- The 13 low-count risk units are hatched "insufficient evidence" in the risk mode.
- Two hatch patterns, not one.
- The special wards are visible in the risk and market modes. The fiscal layer marks them "not available."

The existing six indicators remain. The risk mode is the existing dilapidated other-vacancy layer, with the 20-dwelling minimum count applied and the 5% to 7% and 7% or more classes added.

**Data architecture:** keep `municipalities.geojson` class-only and keep the existing `panel.json` for the six v1 indicators. Put the new risk and market fields in a compact `docs/data/index.json` as a columnar array with a header row. Do not use keyed objects. The GeoJSON feature property is `code`; join `feature.properties.code` to `region_code` in `panel.json` and `index.json`. The map loads geometry once and joins the index by municipal code.

Header order, 17 fields:

```
region_code, risk_rate_2023, risk_count_2023, risk_flag_2023, risk_class,
persistent_high_risk, market_strict_2023, market_thin_2023,
l01_change_2023, market_class_2023, forward_l01_change,
forward_transaction_change, forward_flag, fiscal_strength,
fiscal_flag, station_density, passengers_per_capita
```

Rates and changes are rounded to three decimals. Flags are 0 or 1. The file has 1,059 rows and no header object per row.

Map data flow:

1. Fetch `municipalities.geojson`, `panel.json`, `meta.json`, and `index.json` in parallel.
2. Build a lookup from `index.json` by `region_code`, and a lookup from `panel.json` by `region_code`.
3. Join both lookups onto the GeoJSON features once, before drawing.
4. The mode selector switches between the existing six indicators, the risk mode, and the market-change mode.
5. The mode state updates the style function, legend, popup, summary, and rank list together.
6. Two SVG patterns are registered once: `thin-market` and `insufficient-evidence`.
7. URL state stores the mode and indicator. It does not store a search string, because there is no search box.

**Data payload budget:** 1.8 MB uncompressed and 0.35 MB gzip for the four data files together: `municipalities.geojson`, `panel.json`, `index.json`, and `meta.json`. The current three files are 1.697 MB and 0.312 MB gzip. A prototype 17-field columnar index measured about 73 KB, which brings the four files to about 1.770 MB and 0.337 MB gzip. The headroom is about 30 KB uncompressed and 13 KB gzip. The build fails if the payload exceeds the budget. If it does, drop descriptive fields from the index first, then drop the market mode.

**Legend and labels:** one classification scheme per mode. The legend states that colour is within-mode only. The legend includes a 682-municipality coverage banner. The map does not use grey for zero. The map keeps URL state. It does not have a search box, so the design does not claim one.

### 11.2 Report

10 to 15 pages plus methods. Page allocation:

| Section | Pages |
|---|---:|
| Question, contribution, coverage box | 1 |
| Data and coverage, including 682, 29, 23, 397 | 1.5 |
| Headline risk measure and minimum count | 2 |
| H3a and H3b, hypothesis table | 3 |
| Market tables and thin units | 2 |
| Descriptive activation and fiscal strength | 1.5 |
| Case studies summary | 1 |
| Diagnostic implications for policy review | 1 |
| Limits, gaps, and what the study does not support | 1 |
| Methods, reproduction, data dictionary pointer | 1 |
| Total | 15 |

Charts are Python-generated SVG or PNG. They do not depend on a browser runtime. The H3a scatter uses 2018 risk on the x-axis and 2018-2023 price change on the y-axis. The H3b scatter uses 2023 risk and 2024-2026 price change. Thin units are open grey markers and are not included in the fitted line.

The report order uses "Results" after the market tests. "Findings" is not a separate section. The "Diagnostic implications for policy review" section lists questions the atlas can help screen and questions it cannot answer. It does not attach recommendations to fiscal strength.

### 11.3 Open data

- `data/processed/panel_v1.csv`
- `data/processed/index_v1.csv`
- `docs/data_dictionary.md`
- `outputs/validation_report.md`
- `outputs/hypothesis_results.csv`
- `outputs/coverage_attrition.md`
- `outputs/build_manifest.json`
- `research/coverage-appendix.md`
- `research/phase1-pre-registration.md`
- `DATA_LICENCES.md`
- scripts and manifests
- release tag `v1.0`

The release includes the report, map, and open data together.

## 12. Implementation plan

### 12.1 Pipeline entry point

**`src/run_phase1.py`**

- One command for the full pipeline: panel, index, validation, map export.
- `--offline` uses committed processed files and the committed GeoJSON. This is the clean-checkout and CI path.
- `--rebuild-data` uses the raw and interim files and the API. This is the release-data path.
- Calls the scripts in order and stops on the first failure.
- Prints the output paths and the payload check.

### 12.2 Panel build

**`src/00_config.py`**

- Add `RANDOM_SEED = 20261202`.

**`src/17_phase1_panel.py`**

- Read `data/processed/panel_with_market.csv` (wide 2018/2023), `data/processed/market_panel_forward.csv` (long 2024-2026), `data/interim/census_2025.csv`, `data/interim/fiscal_2022.csv`, `data/processed/accessibility_2023.csv`, `data/interim/vacancy_2018.csv`, and `data/interim/vacancy_2023.csv`.
- Use `region_code` as the five-digit string key.
- Join all inputs on `region_code`.
- Add risk counts, risk rate, 20-dwelling flag, 2018 count, persistence flag, and special-ward flag.
- Add strict market flag, thin flag, L01 matched sites, forward strict flag, and forward matched sites.
- Add descriptive activation and fiscal context.
- Write `data/processed/panel_v1.csv`.
- Write a QA summary to `outputs/panel_v1_qa.md`.

**Panel schema contract**

| Group | Required columns |
|---|---|
| Identity | `region_code`, `region_name_2023`, `level`, `prefecture_code`, `prefecture_name` |
| Vacancy 2023 | `vacant_total_2023`, `vacant_other_2023`, `vacant_other_dilapidated_2023`, `total_dwellings_2023`, `vacancy_rate_2023`, `other_vacancy_rate_2023`, `dilapidated_other_rate_2023` |
| Vacancy 2018 | `vacant_total_2018`, `vacant_other_2018`, `vacant_other_dilapidated_2018`, `total_dwellings_2018`, `dilapidated_other_rate_2018` |
| Risk | `risk_count_2023`, `risk_rate_2023`, `risk_flag_2023`, `risk_count_2018`, `risk_persistence_rate_2018`, `persistent_high_risk` |
| Market 2018/2023 | `l01_price_points_2018`, `l01_price_points_2023`, `l01_price_median_yen_m2_2018`, `l01_price_median_yen_m2_2023`, `l01_matched_sites_2023`, `l01_matched_change_5y_pct_2023`, `l02_matched_change_5y_pct_2023`, `transaction_count_2018`, `transaction_count_2023`, `market_strict_2023`, `market_thin_2023` |
| Market 2024-2026 | `l01_price_points_2024`, `l01_price_points_2026`, `l01_price_median_yen_m2_2024`, `l01_matched_sites_2026`, `l01_matched_change_2024_2026`, `l02_matched_change_2024_2026`, `transaction_count_2024`, `transaction_count_2025`, `transaction_change_2024_2025`, `market_strict_forward` |
| Census | `pop_2015`, `pop_2020`, `pop_2025`, `households_2020`, `households_2025`, `pop_change_rate_5y`, `household_change_rate_5y`, `age65_share_2025` |
| Fiscal | `fiscal_strength_index`, `fiscal_flag` |
| Accessibility | `station_count`, `station_density_per_100km2`, `passengers_per_capita`, `passenger_data_share` |
| Flags | `in_panel`, `special_ward`, `change_2023_only`, `insufficient_risk`, `thin_market`, `forward_market_flag`, `near_5pp`, `near_2pp` |

All rate columns are float percentages. All counts are integers. All flags are booleans. The panel has 1,059 rows and no duplicate `region_code`.

### 12.3 Forward market data

**`src/13_market_pull.py`**

- Add a `--years` argument. Keep 2018 and 2023 as defaults.
- Pull XIT001 for 2024 and 2025, and optionally 2026.
- Write to `data/raw/reinfolib_XIT001_<pref>_<year>.json`.
- Update the manifest.

**`src/08_download_ksj.py`**

- Add L01 2024 and 2026.
- Add L02 2024 and 2026.
- Update the manifest.

**`src/14_market_panel.py`**

- Add 2024, 2025, and 2026. Keep 2018 and 2023.
- Use the verified 2024 and 2026 field maps. L01 changed in 2024: `L01_001` code, `L01_028` use, `L01_008` price, and site parts `L01_002` and `L01_003`. L02 keeps `L02_020` and `L02_025`. See `outputs/sprint0_forward_market_check.md`.
- Compute 2024-2026 matched change and 2024-2025 transaction change.
- Write `data/processed/market_panel_forward.csv` with one row per region-year. The panel build pivots it to wide.

### 12.4 Index and validation

**`src/05_index.py`**

- Read `data/processed/panel_v1.csv`. Stop if it is missing.
- Build `data/processed/index_v1.csv`.
- Columns: risk rate, risk count, risk flag, persistence rate, persistent flag, strict market flag, thin flag, L01 change, L02 change, forward L01 change, forward transaction change, activation context, fiscal strength.
- Build the 3 risk by 4 outcome partition table and write `outputs/market_partition.csv`.
- No composite score.

**`src/06_validate.py`**

- Read `data/processed/panel_v1.csv` and `data/processed/index_v1.csv`.
- Run H3a and H3b with the pre-specified models.
- Run L02 robustness, equal-weighted and matched-site-weighted versions.
- Cluster standard errors at prefecture.
- Write `outputs/validation_report.md`.
- Write the hypothesis-results table to `outputs/hypothesis_results.csv`.
- Compute the 2018 cohort attrition table and write `outputs/coverage_attrition.md`.
- Verify the pre-registration hash before running.

### 12.5 Map and report

**`src/07_export_map.py`**

- Read `data/processed/panel_v1.csv` and `data/processed/index_v1.csv`, not the interim files.
- Read the committed `docs/data/municipalities.geojson` for geometry. Do not rebuild boundaries from the 164 MB gpkg.
- Keep the existing six indicators in `docs/data/panel.json`.
- Write market change, thin flag, risk count, risk flag, and the new risk classes to `docs/data/index.json` as a columnar array with a header row.
- Add the 5% to 7% and 7% or more risk classes.
- Add the market-change classes.
- Write mode definitions, classes, and hatch meanings to `docs/data/meta.json`.
- Keep 1,059 features.
- Check the four-file data payload and fail the build if it exceeds 1.8 MB uncompressed or 0.35 MB gzip.

**`src/19_figures.py`**

- Generate the risk distribution, H3a scatter, H3b scatter, and market partition table as SVG or PNG in `docs/figures/`.
- Use the same data as the report.

**`docs/map.js`**

- Load `index.json` once and join it to `panel.json` and the GeoJSON by `region_code`.
- Add the market-change mode.
- Add two hatch patterns.
- Add the coverage banner.
- Update the legend, popup, summary, and ranks for both modes.
- Keep URL state.
- Do not add a search box.

**`docs/map.qmd`**

- Add the market-change option to the existing six-option selector.
- Update the legend and the coverage note.
- Replace "fixed policy breaks" with "analyst display breaks."
- Replace "capacity to respond" with "fiscal strength context."

**`docs/methodology.qmd`**

- Add the methods note: risk measure, minimum count, H3a, H3b, market table, uncertainty, coverage, 2013/2008 context.
- The 2013/2008 note states 812/815 and 805/815 city and ward coverage, 1 and 35 boundary changes, and that neither year enters the index. They are context only.

**`docs/report.qmd`**

- Add the report with the page allocation above.
- Use the static figures.
- Link to the methods note and the open data.

**`docs/index.qmd`**

- Update the status and the map description.
- Replace the subtitle "Municipal housing vacancy risk and activation in Japan" with "Municipal housing vacancy risk and market adjustment in Japan."
- Replace "fiscal capacity" with "fiscal strength" in the description.
- Replace "three lenses" with "risk and market adjustment, with fiscal strength and demographic context."
- Remove "response capacity," "activation potential," "policy breaks," and "Build the risk, activation, and capacity indices."
- Replace "capacity to respond" with "fiscal strength context."

### 12.6 Tests and CI

**`tests/test_panel_schema.py`**

- 1,059 rows, unique codes, required columns, flag counts.

**`tests/test_index.py`**

- Risk rate formula, 13 insufficient units, 1,046 ranked, 1,040 persistence, 3x4 partition totals.

**`tests/test_validation.py`**

- H3a sample 663, H3b coverage gate 398, prefecture clusters, hypothesis table fields, pre-registration hash.

**`tests/test_market_forward.py`**

- XIT001 2024/2025 schema, L01 2024/2026 schema, 2024-2026 matched change.

**`tests/test_map_export.py`**

- 1,059 features, market mode attributes, columnar index, payload size.

**`tests/test_phase1_pipeline.py`**

- `src/run_phase1.py --offline` completes on the committed processed files and writes the expected outputs.
- No script depends on an interim file that the panel build does not create.

**`.github/workflows/ci.yml`**

- Run pytest.
- Run `uv run python src/run_phase1.py --offline`.
- Run the payload check.
- Fail if `git diff --check` reports whitespace errors.
- Fail if the public pages contain "response capacity," "fiscal capacity," "activation potential," or "Build the risk, activation, and capacity indices."

### 12.7 Documentation and metadata

**`research/phase1-design.md`** (this file)

- Design of record.

**`research/phase1-pre-registration.md`**

- H3a and H3b models, samples, decision rules, and sign combinations.
- SHA-256 hash committed before the first model run.

**`research/coverage-appendix.md`**

- 682 municipalities, 29 dropped towns, 23 special wards, 397 thin units, 2 2023-only units.

**`docs/data_dictionary.md`**

- Every panel and index column, type, source, and missing rule.

**`outputs/build_manifest.json`**

- File hashes, row counts, package versions, build date.

**`research/plan.md`**

- Update the Phase 1 scope and freeze dates.

**`research/log.md`**

- Record the design decisions, the forward market pull, and the release.

**`README.md`**

- Update the status and the map description.

## 13. Schedule and freeze dates

| Date | Work |
|---|---|
| 2026-12-11 | Design approved |
| 2026-12-12 to 2026-12-18 | Forward market pull; L01 2024/2026 schema check |
| 2026-12-18 | L01 schema decision. If unstable, drop H3b |
| 2026-12-19 to 2026-12-24 | Panel v1, QA, age-table fallback |
| 2026-12-24 | Age-table decision. Use 2020 or drop age context |
| 2026-12-25 to 2027-01-07 | Risk measure, index, partition table |
| 2027-01-08 | Akiya list cut-off; pre-registration and model freeze |
| 2027-01-08 to 2027-01-15 | H3a and H3b runs |
| 2027-01-15 | Results freeze |
| 2027-01-16 to 2027-01-22 | Validation, coverage appendix, uncertainty |
| 2027-01-22 | Feature freeze |
| 2027-01-23 to 2027-02-12 | Map v2, report draft, open data |
| 2027-02-12 | Report draft |
| 2027-02-13 to 2027-02-26 | Review, accessibility, release |
| 2027-02-26 | v1.0 release |

The forward pull has five working days. The report has three weeks. If the forward pull takes more than five days, H3b is dropped and the report says the lag question is not testable. If the report draft slips, cut the descriptive context sections, not the risk measure or the market tests.

## 14. Risks and stop rules

| Risk | Effect | Stop rule |
|---|---|---|
| Forward market coverage fails | H3b cannot answer the lag question | If the final H3b sample is below 398 units, report H3b as not testable and keep H3a as an association. Show the flow table |
| L01 2024/2026 schema differs | 2024-2026 change is wrong | Check field maps by 2026-12-18. If unstable, use XIT001 only or drop H3b |
| Partial prefecture coverage | H3b is biased to well-covered prefectures | If any prefecture has less than 50% of its strict units in the H3b sample, report the gap; if more than 20% of all units are missing, H3b is not testable |
| Age table unavailable | Pressure context is thinner | Use 2020 age share by 2026-12-24 or drop the age column |
| Pressure audit expands | Schedule slips | Pressure stays descriptive. Do not score it in v1 |
| Map payload exceeds budget | Page is slow | Drop descriptive fields from the index first, then drop the market mode. Do not add a tile stack |
| Akiya list arrives late | Model churn | If a current list passes the 1,006-unit test before 2027-01-08, add a descriptive dummy and rerun H3a and H3b per Stage F. After 2027-01-08, the list is v1.1 |
| H3a and H3b signs conflict | Confusing result | Use the pre-specified sign table. A negative H3a plus positive H3b is the core lag story, not a contradiction |
| Report draft slips | Late release | Cut descriptive context sections. Keep risk, H3a, H3b, coverage, and open data |
| Case study contradicts the index | Credibility risk | Report the contradiction. Do not hide it |
| Clean-checkout CI fails | The release cannot be reproduced | Fix the offline path before release. Do not ship with a broken pipeline |

## 15. Alternatives considered

- **Four-lens composite and policy typology.** Rejected by author: the lenses are strongly correlated, and the typology's high-risk reuse cell is too small to interpret. The exact counts are 106 trend-inclusive high-risk units, 30 strict, 76 thin; the level-only cut has 67, 15 strict, 52 thin.
- **Scored pressure lens in v1.** Rejected by author: housing starts cover 0 of 244 towns, and three of the five proposed pressure inputs are unverified. Population change and age share remain descriptive.
- **Six-layer map.** Rejected by author: the page already loads 1.697 MB and 0.312 MB gzip, and four proposed layers duplicate existing indicators.
- **Bootstrap confidence intervals.** Rejected by author: the unit bootstrap measures reference-set sensitivity, not survey error. The design uses approximate survey bands and rank stability instead.
- **PCA and policy weights.** Rejected by author: the headline is a single indicator, so weight sensitivity does not apply. The composite is deferred.
- **Median typology splits.** Rejected by author: the fixed 5% and 2% cuts are analyst thresholds, and the partition table is more direct.
- **2023-2025 H3b window.** Rejected by author: L01 2023 is January 2023, before the October 2023 risk measure. Use L01 2024 to 2026.
- **Keyed `index.json`.** Rejected by author: a keyed file measured 1.873 MB, over budget. Use a columnar array.
- **Multiple imputation for missing pressure inputs.** Rejected by author: it would create false precision.
- **MapLibre or PMTiles.** Rejected by author: the Leaflet payload fits the revised budget. Revisit only if the market mode pushes the data payload over 1.8 MB or 0.35 MB gzip.

## 16. Acceptance criteria

- The design is approved by the project owner.
- The panel has 1,059 rows and a complete data dictionary.
- The risk measure has 1,046 ranked units and 13 insufficient-evidence units.
- Persistence has 1,040 units and a survivor caveat.
- The trend-inclusive high-risk group has 106 units, 30 strict, 76 thin.
- H3a has 663 units and a pre-specified model.
- H3b has at least 398 units or is reported as not testable.
- The partition table covers all 1,059 units: 657 strict eligible, 402 not measured.
- The report states the akiya-bank gap, the 682 coverage gap, the 29 dropped towns, the 23 special wards, the 397 thin units, and the 2 2023-only units.
- The map has 1,059 features, one new market-change mode, two hatch patterns, a 682 coverage banner, a special-ward fiscal "not available" treatment, and a data payload within 1.8 MB and 0.35 MB gzip.
- The full pipeline runs with `uv run python src/run_phase1.py --offline`.
- The tests pass.
- No causal claim appears in the report.
- No value is imputed for the 682, the 29, or the 23 special wards.

## 17. Decision record

- **Decision:** Phase 1 v1 is a risk and market-adjustment atlas. Pressure scoring and the policy typology move to v1.1.
- **Decision owner:** Project owner.
- **Status:** Approved by the project owner on 2026-12-02.
- **Reason:** The four-lens design was not defensible with the available data and time. The smaller v1 answers the primary question and keeps the Stage F conditions.
- **Revisit:** If the forward market coverage fails, if the akiya list arrives before 2027-01-08, or if the owner wants the pressure lens in v1.
