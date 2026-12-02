---
title: "Phase 0 go/no-go"
subtitle: "Conditional go for Phase 1"
description: "Stage F decision memo for The Empty House Atlas."
date: 2026-12-02
format:
  html:
    toc: true
    toc-depth: 2
---

## Decision

Phase 0 passes five of six gates. The akiya-bank gate is partial. The project should proceed to Phase 1 under the conditions in this memo.

The core panel is sufficient to start Phase 1 and build the current-risk core. Phase 1a will add the pressure and capacity inputs named in the Phase 1 plan. The akiya-bank gap limits the response-capacity lens, not the current-risk core. Phase 1 will exclude a municipal akiya-bank dummy, keep the national trend and 47 prefecture rates as context, and retry the operator lists before the final report.

## How to read the gates

- **Pass** means the target is met with a verified file or dated source.
- **Partial** means usable evidence exists but a stated component is missing. Proceed only with a condition.
- **Limit** means a known constraint that must be disclosed. It is not a gate failure.
- **Core** means the gate is required for the current-risk index.
- **Descriptive** means the gate supports a secondary lens or context.

The decision rule is fixed. Conditional go requires every core gate to pass and the descriptive akiya-bank gate to be partial. If two or more gates are partial, or any core gate fails, revise the Phase 1 scope. Gates 1 to 5 are the plan's five criteria. Gate 6 is added because the current-risk index must be reproducible.

## Gate table

| Gate | Class | Target | Verified result | Status | Evidence |
|---|---|---|---|---|---|
| Core join coverage | Core | At least 90% across vacancy, census, and fiscal | Vacancy 2023 1,059/1,059; vacancy 2018 1,057/1,059 (99.8%); total dwellings 2023 1,059/1,059; total dwellings 2018 1,057/1,059; census 1,059/1,059; fiscal 1,036/1,059 (97.8%); accessibility 1,059/1,059 | Pass | `data/processed/panel_with_market.csv`; `data/interim/census_2025.csv`; `data/interim/fiscal_2022.csv`; `data/processed/accessibility_2023.csv` |
| Market coverage | Core | At least 60% strict, or a defensible pooling strategy | 662/1,059 strict (62.5%); 1,059/1,059 with any market data; towns and villages 85/244 strict (34.8%) | Pass | `data/processed/market_panel.csv`; `data/processed/README.md` |
| 2013/2008 comparability | Core | Decision recorded | 2013 812/815; 2008 805/815; 1 and 35 boundary changes; level correlation 0.9951 and 0.9899; context only | Pass | `data/processed/vacancy_context_2008_2023.csv`; `outputs/vacancy_comparability.txt` |
| Akiya-bank | Descriptive | Compilable without scraping | 53-month national trend and 47 prefecture rates; municipal list blocked; no current list used | Partial | `data/processed/akiya_bank_trend.csv`; `data/processed/akiya_bank_prefecture.csv`; `data/processed/akiya_bank_summary.csv` |
| Case studies | Core | 6 to 8 municipalities feasible | 8 built; 7 regions; 2 outside the panel; 6 towns; 2 small cities; all six archetypes | Pass | `research/case_studies/` |
| Code and test reproducibility | Core | Code, tests, and provenance | 19 commits at the start of Stage F; 10 passing tests; committed processed data; manifests and source notes; no full data rebuild in Stage F | Pass | repository; `src/`; `tests/`; `data/raw/*manifest*` |

## Limits on the decision

| Limit | Size | Why it matters | Evidence |
|---|---:|---|---|
| Missing municipalities | 682 towns and villages; 500,360 of 9,001,600 vacant dwellings (5.6%); 89,240 of 895,300 dilapidated other-vacant dwellings (10.0%) | The uncovered counts are national-minus-covered residuals, not direct counts of the 682. The risk measure has a larger gap than the vacancy count. | `data/interim/vacancy_2023.csv` |
| Thin market cells | 391 units thin in 2023; 397 units fail the full strict definition; towns and villages are 34.8% strict | A price change built from a few matched sites is a hint, not a finding. | `data/processed/market_panel.csv`; `data/processed/panel_with_market.csv` |
| Special-ward fiscal capacity | 23 units | The source reports no municipal fiscal-strength index for the special wards. The capacity lens must show this as not available. | `data/interim/fiscal_2022.csv` |
| Survey uncertainty | Municipal estimates come from a sample survey | Small-area changes can move for reasons other than real stock change. | 2023 Housing and Land Survey; `research/data-sources.md` |
| Context years | 2013 and 2008 cover city and ward units only; 1 and 35 boundary changes | The context series is not a municipal panel. | `data/processed/vacancy_context_2008_2023.csv`; `outputs/vacancy_comparability.txt` |

## What passed

**The core panel is complete enough to start Phase 1.** The panel has 1,059 units. The 2023 vacancy, total dwellings, 2025 Census population, and accessibility cover all 1,059. The 2018 vacancy and total dwellings cover 1,057. 上富田町 and 川越町 enter the 2023 cross-section but not the 2018 change measures, so the balanced panel is 1,057. Fiscal strength covers 1,036. The 23 missing fiscal values are the special wards, which do not have a municipal fiscal-strength index in the source. The join gate is met.

**The market gate is met.** The long panel has 2,118 rows, one for each unit and year. Strict coverage is 662 units, or 62.5%. Every unit has at least one market source. The strict rate is 19/20 designated cities, 19/23 special wards, 539/772 cities, and 85/244 towns and villages. The rural rate is the weak point, so the thin-cell limit applies to Phase 1.

**The context decision is recorded.** The 2013 and 2008 tables cover 812 and 805 of 815 city and ward units. The 2008 total includes 5 aggregated mappings; 10 units are missing in 2008 and 3 in 2013. The vacancy-total level correlation with 2018 is 0.9951 for 2013 and 0.9899 for 2008. The median ratios are 0.942 and 0.857, and the 5th to 95th percentile ranges are 0.727 to 1.201 and 0.607 to 1.160. The correlation is a level check, not a comparability test. The series is context only.

**The case studies are built.** Eight cases cover 7 regions. Six are towns and two are small cities. Two are among the 682 municipalities outside the national survey. All six archetypes are covered: high risk and weak capacity, market lag, composition, rapid deterioration, active response, and coverage gap. The cases are illustrative, not a validation sample.

**The repository meets the code and test gate.** It had 19 commits and 10 passing tests at the start of Stage F. Processed data, raw-data manifests, and source notes are committed. A full end-to-end data rebuild was not part of Stage F and is a Phase 1 task. The public map and case-studies page are live.

## What is partial

**The municipal akiya-bank list.** The national aggregates are current to October 2026:

- 1,155 participating municipalities.
- 750 municipalities with listings.
- 20,089 listings on the chart label; 20,010 at October month-end.
- About 29,000 cumulative transactions.
- Source-reported national participation rate 65.5%, by municipality. The denominator is not the 1,741-unit project universe.
- Prefecture range 12.2% to 100.0%.

The municipal list is not available. The official [MLIT page](https://www.mlit.go.jp/totikensangyo/const/sosei_const_tk3_000131.html) names the [AtHome](https://www.akiya-athome.jp/government/) and [LIFULL](https://www.homes.co.jp/akiyabank/towns/) participation lists. A check on 2026-12-02 found AtHome returning 503 and LIFULL returning 403. A web search restricted to the MLIT site returned only those links. No current municipal list was used, and the stale Wayback snapshots were not treated as current.

This is a partial gate. The aggregates describe the program. They do not identify which of the 1,059 units participate. Phase 1 cannot use a municipal participation dummy until a current official list provides a definitive status for at least 1,006 of the 1,059 units.

**Rural market thinness.** The strict market rate is 34.8% for towns and villages. A municipal median land-price change is built from matched L01 sites, not from the transaction count. The case studies show the difference. 会津坂下町 has a +12.37% L01 matched-site change on 2 matched sites and 7 reported transactions. 川崎町 has a -3.60% change on 2 matched sites and 13 transactions. Both measures are thin, and they are not the same sample.

**Coverage.** The 682 missing municipalities account for 5.6% of the national vacant stock and 10.0% of the national dilapidated other-vacant stock. The covered units account for 94.4% of the vacancy stock and 90.0% of the dilapidated other-vacant stock. These are residuals of the national table totals, not direct counts of the 682. The exact national totals are 9,001,600 vacant dwellings and 895,300 dilapidated other-vacant dwellings. The rounded headline of 9,002,000 is a presentation figure and does not reproduce the exact residual.

The index cannot be described as covering all municipalities or as nationally representative.

**Survey uncertainty.** The Housing and Land Survey is sample-based. Municipal counts and rates carry sampling error. The 2018 to 2023 change is an estimate with sampling error, not a precise count of every house.

**Case studies.** The eight cases were selected for archetype coverage. They overrepresent high-risk places. They are desk research, not interviews or fieldwork. They illustrate mechanisms. They do not estimate effects.

## Phase 1 scope and conditions

1. **Universe.** Use the 1,059 units for the index only. The case studies may include units outside the panel. Do not rank all 1,741 municipalities. Do not impute values for the 682 missing municipalities.
2. **Time window.** Use 2018 to 2023 as the core panel. Use 2013 and 2008 as context only, with the boundary and coverage flags. Flag 上富田町 and 川越町 as 2023-only for change measures.
3. **Akiya-bank variable.** Use a municipal participation dummy only if a current official or MLIT-designated operator list provides a definitive participation status for at least 1,006 of the 1,059 units. If the list covers fewer units, or only lists participants without a complete denominator, use it as context only. Keep the national trend and 47 prefecture rates as descriptive context.
4. **Market thinness.** Flag units that fail the full strict definition: fewer than 5 L01 points in either year, fewer than 3 matched L01 sites in 2023, or fewer than 10 reported transactions in 2023. That is 397 units. Do not rank places on price changes built from thin cells.
5. **Special wards.** Do not impute fiscal strength for the 23 special wards. Show capacity as not available in the capacity lens and on the map.
6. **Uncertainty.** Report sample-based estimates and intervals where possible. Do not make causal claims from the cross-section or the case studies.
7. **Coverage.** Cover the 682 missing municipalities in a coverage appendix and in the case studies. State the 5.6% vacancy gap and the 10.0% dilapidated gap, with the national table denominators.
8. **Case studies.** Use them to explain mechanisms and data limits. Do not use them to validate the index or estimate effects.
9. **Context.** State the 2013 and 2008 limitations in the methods note, including the level correlation and the boundary flags.
10. **Retry.** Retry the operator lists in December 2026 and January 2027. Apply the same 1,006-unit test. If a current list passes, add the municipal dummy as a descriptive variable and rerun the market-lag and validation checks. If not, publish the gap.
11. **Deliverables.** Phase 1 will produce the index, a validation note, the report, a map update, and open data and code.

## Risks and mitigations

| Risk | Effect | Mitigation |
|---|---|---|
| Akiya-bank list stays blocked | The response-capacity lens has no municipal participation variable | Exclude the dummy; use the aggregates as context; retry before the final report; publish the gap |
| Rural market cells are thin | Price changes and liquidity ranks are noisy | Flag the 397 units that fail the strict definition; do not rank on them; use pooled or interval-based sensitivity |
| Survey noise | Small municipal changes may look larger than they are | Report uncertainty; avoid false precision; use multi-year context |
| Scope creep | The project drifts into forecasting or causal claims | Fix the universe and time window; no forecasting; no causal claims |
| L01 2018 licence | The 2018 series predates the 2019 open-data terms | Attribute the source; keep L02 as robustness; switch to L02 or 2019 if a publication problem appears |
| Case-study evidence gaps | Some local claims are dated or thin | Label confidence; summarize and link local documents; do not overclaim |

## What would change the decision

- A current official or operator list provides a definitive status for at least 1,006 of the 1,059 units. Then the akiya-bank gate becomes a pass, and Phase 1 adds the dummy as a descriptive variable.
- A current list provides a definitive status for fewer than 1,006 units. Then the gate stays partial, and the list is used only as context.
- A corrected join or a revised strict definition reduces market coverage below 60%. Then Phase 1 revises the activation lens or changes the pooling strategy.
- A case's core local claim is contradicted by a primary source. Then replace or downgrade that case and document the gap. The index scope is unchanged unless a core data source is affected.
- The L01 2018 licence becomes a publication problem. Then Phase 1 switches to L02 or 2019 and restates the change.
- The project owner decides the municipal akiya-bank signal is essential. Then Phase 1 waits for a manual save of the operator lists or a current official release.

## Success conditions for Phase 1

Phase 1 will be judged on these points:

- It covers 1,059 units and does not impute the 682 missing municipalities.
- It does not use a municipal akiya-bank dummy unless a current list meets the 1,006-unit test.
- Every index input is traceable to a processed file or a cited source.
- The 397 units that fail the strict market definition are flagged and do not drive ranks.
- The report states the akiya-bank gap, the 682 coverage gap, the special-ward fiscal gap, and the survey uncertainty.
- The validation is reproducible with the committed code and data.
- The report makes no causal claims from the cross-section or the case studies.
- The index, report, map update, and open data are released together.

## Next actions

| Action | Owner | Date |
|---|---|---|
| Write the Phase 1 design document | Project owner and agent | 2026-12-11 |
| Build the index and validation scripts | Project owner and agent | 2027-01-15 |
| Retry the akiya-bank operator lists | Project owner and agent | 2026-12-16 and 2027-01-20 |
| Run validation and sensitivity checks | Project owner and agent | 2027-01-29 |
| Draft the report | Project owner and agent | 2027-02-12 |
| Release the report, map update, and open data | Project owner and agent | 2027-02-26 |

## Decision record

- **Decision:** Conditional go.
- **Decision owner:** Project owner.
- **Approval:** Approved on 2026-12-02 after review and publication.
- **Review:** Fresh-context review on 2026-12-02. The P1 and P2 findings are addressed in this revision; P3 items are resolved or noted.
- **Phase 1 design:** [research/phase1-design.md](https://github.com/GilbertImmanuel/akiya-risk-index/blob/main/research/phase1-design.md), approved 2026-12-02.
- **Revisit:** If any trigger in "What would change the decision" occurs.
