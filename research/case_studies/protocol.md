# Case-study protocol

**Version:** 1.0
**Date:** 2026-12-01

## Purpose

Keep the eight case studies comparable and auditable without turning them into a survey. Each case is a structured reading of public documents and the municipal panel, not an interview or an evaluation.

## Four questions

1. **Vacancy profile.** What does structural vacancy look like here, and how is it measured? Distinguish total vacancy, other vacancy, and dilapidated other vacancy. State the source and the year.
2. **Demand and market.** Is the local market reflecting the risk, lagging it, or ignoring it? Use population and households, land prices, transactions, and liquidity. Note thin cells.
3. **Response and capacity.** What is the local policy response, and what capacity supports it? Record the plan, the bank, subsidies, designations, staffing or budget if published, and the fiscal strength index.
4. **What the national panel misses.** For the 1,059 panel cases, what does the standard indicator not capture? For the 682 missing cases, what would the panel miss entirely?

## Evidence standard

Every case has:

- at least 3 independent sources;
- at least 1 official local plan, ordinance, or statistical table;
- a source date and URL for every quantitative or policy claim;
- a confidence note for local claims that could not be verified;
- a clear separation of panel data, local data, and interpretation.

Source types, in order of preference:

1. Official municipal or prefectural plan, ordinance, survey, or statistics page.
2. National statistics used consistently with the panel.
3. Local akiya-bank page, budget, or council document.
4. Reputable local news, used for context only.

Do not use listing pages as a vacancy measure. Do not copy long passages from local documents; summarize and link.

## Case note template

```
# Municipality

Prefecture. Level. One-line archetype.

## Why this case

## Vacancy profile
| Indicator | Value | Year | Source |

## Demand and market
| Indicator | Value | Year | Source |

## Local response and capacity
- Plan or ordinance:
- Akiya bank:
- Subsidies or designations:
- Fiscal strength:
- Administrative notes:

## What the national panel misses

## Assessment
- Market lag: supported / contradicted / insufficient.
- Policy capacity: strong / mixed / weak / unknown.
- Main uncertainty:

## Sources
- Source, date, URL, type, confidence.
```

## Evidence table

For each case, record:

| Field | Meaning |
|---|---|
| `case` | Municipality |
| `claim` | One sentence |
| `value` | Number or fact |
| `year` | Reference year |
| `source` | Short source name |
| `url` | URL |
| `type` | Official plan, national statistic, local page, news |
| `confidence` | High, medium, low |
| `note` | Caveat |

## Video sources

Video is optional. If a local government or official channel video is the only source for a policy detail, use the `watch` skill and record the timestamp and the visual or spoken evidence. Do not use video for facts that a plan or table already covers. No case in the first batch requires video evidence.

## QA

- [ ] Numbers match `case_candidates.csv` or the cited local source.
- [ ] Total vacancy, other vacancy, and dilapidated other vacancy are not used interchangeably.
- [ ] The 682 missing cases state that the national survey does not cover them.
- [ ] Akiya-bank participation is described as a program signal, not a vacancy measure.
- [ ] The market-lag assessment says supported, contradicted, or insufficient.
- [ ] No causal claim from a cross-case comparison.
- [ ] Source dates and URLs checked.
- [ ] Local document excerpts are summarized, not reproduced.
- [ ] Translation notes are added for key terms.
