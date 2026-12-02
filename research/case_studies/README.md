# Case studies: selection memo

**Date:** 2026-12-01
**Stage:** E, first batch
**Selection universe:** 1,741 municipalities: the 1,059 units in the 2023 Housing and Land Survey panel and the 682 towns and villages outside it.

## Purpose

The eight cases show how structural vacancy, market demand, fiscal capacity, and local response differ across small municipalities. They are illustrative, not a representative sample. They also test what the national panel cannot see in the 682 towns and villages outside the survey.

Each case answers four questions:

1. What does structural vacancy look like here, and how is it measured?
2. Is the local market reflecting the risk, lagging it, or ignoring it?
3. What is the local policy response, and what capacity supports it?
4. What does this case reveal that the 1,059-unit panel cannot?

## Selection rules

- 6 to 8 cases.
- 2 to 3 from the 682 towns and villages outside the national survey.
- At least 2 towns or villages and 2 small cities.
- At least 3 regions.
- One case per mandatory archetype:

| Archetype | Meaning |
|---|---|
| A | High structural risk, weak demand, weak capacity |
| B | High structural risk, stronger market. The market-lag case. |
| C | High total vacancy, low structural risk. Composition or second-home case. |
| D | Rapid deterioration, 2018 to 2023 |
| E | Active local response |
| F | Coverage gap, one of the 682 missing municipalities |

- Do not select only akiya-bank participants or only high-risk places.
- Check local data before the final selection.

## Selected cases

| # | Municipality | Prefecture | Level | Pop. 2025 | Pop. change | Dilapidated rate 2023 | Dilapidated change | Total vacancy | Fiscal strength | Station density | L01 price change | L01 matched sites 2023 | Transactions 2023 | Archetype | In 1,059 panel |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1 | 川崎町 | Fukuoka | Town | 13,470 | -11.2% | 12.25% | +8.48 pp | 31.05% | 0.30 | 5.53 | -3.60% | 2 | 13 | A, D, E | Yes |
| 2 | 新上五島町 | Nagasaki | Town | 15,524 | -11.3% | 11.89% | +5.23 pp | 31.63% | 0.22 | 0.00 | -11.18% | 3 | 30 | A, D | Yes |
| 3 | 室戸市 | Kochi | City | 9,650 | -17.8% | 9.11% | -3.21 pp | 32.14% | 0.22 | 0.00 | -7.74% | 2 | 7 | A | Yes |
| 4 | 軽井沢町 | Nagano | Town | 18,465 | -3.8% | 0.77% | -0.58 pp | 70.38% | 1.50 | 1.92 | n/a | n/a | 291 | C | Yes |
| 5 | 会津坂下町 | Fukushima | Town | 13,578 | -9.9% | 4.05% | +1.99 pp | 14.08% | 0.37 | 4.37 | +12.37% | 2 | 7 | B, E | Yes |
| 6 | 山陽小野田市 | Yamaguchi | City | 56,571 | -6.2% | 3.62% | +1.61 pp | 16.67% | 0.56 | 8.27 | +2.43% | 4 | 72 | B, E | Yes |
| 7 | 神流町 | Gunma | Town | 1,298 | -21.1% | n/a | n/a | n/a | 0.14 | n/a | n/a | n/a | n/a | F | No |
| 8 | 中川町 | Hokkaido | Town | 1,230 | -19.5% | n/a | n/a | n/a | 0.11 | n/a | n/a | n/a | n/a | F | No |

Sources: `data/processed/case_candidates.csv`; 2023 Housing and Land Survey; 2025 Census; FY2022 fiscal strength; KSJ N02 and S12; L01 2018 and 2023. `n/a` means the national source does not cover the municipality or the cell is too thin to report. The L01 price change is the median matched-site change. The matched-site count is the sample behind that column. The transaction count is a separate liquidity signal.

## Why these eight

- **川崎町** has the highest dilapidated rate in the panel and the largest five-year increase. It also has an akiya bank and a 2018 public-private project, so it tests whether a local program can coexist with rapid deterioration.
- **新上五島町** is a remote island town with a high rate, a strong increase, weak fiscal capacity, and a recent vacant-house plan with a detailed local survey. It is the clearest high-risk, weak-capacity case.
- **室戸市** has a high rate but a falling dilapidated rate, no heavy-rail station, and an active akiya bank. It tests improvement versus attrition.
- **軽井沢町** has very high total vacancy but a very low dilapidated rate. Most vacancy is second homes. It is the composition trap and a counterexample to ranking on total vacancy.
- **会津坂下町** has moderate structural risk, a functioning akiya bank, and a large positive matched-site land-price change on 2 sites and 7 transactions. It is the clearest thin-market lag case.
- **山陽小野田市** is a small city with a current vacant-house plan, a local platform, a bank, and a rising price signal. It tests whether administrative capacity changes the trajectory.
- **神流町** is outside the national survey, has lost more than a fifth of its population since 2020, has very low fiscal strength, and runs an akiya bank. It is a coverage-gap case with local data.
- **中川町** is outside the national survey, has a current vacant-house plan, uses the Hokkaido bank, and has very low fiscal strength. It tests whether a plan exists without a municipal bank.

## Coverage

- **8 cases**: 6 towns and 2 small cities.
- **2 coverage-gap cases**: 神流町 and 中川町, both outside the 1,059 panel.
- **7 regions**: Kyushu, Shikoku, Chubu, Tohoku, Chugoku, Kanto, Hokkaido.
- **Archetypes**: A, B, C, D, E, F all covered.

## Rejected or deferred

- **渡名喜村** (Okinawa): the smallest population and the steepest decline, but no current vacant-house plan or bank was located in this pass. Deferred until local documents are available.
- **さつま町**, **有田川町**: strong rapid-deterioration candidates, but they duplicate the 川崎町 and 新上五島町 lessons.
- **花巻市**, **紀の川市**, **宮津市**: market-lag candidates with weaker local program evidence than 会津坂下町 and 山陽小野田市.
- **茅野市**, **勝浦市**, **佐用町**: composition candidates, but 軽井沢町 is the clearer second-home case.
- **上関町**, **野迫川村**: strong coverage-gap alternatives with banks and plans. Keep as replacements if 神流町 or 中川町 proves too thin.

## Known bias

- The selection overrepresents high-risk places. That is intentional for mechanism discovery, not for estimating a national average.
- The two coverage-gap cases are not representative of all 682 towns and villages. They were chosen because local documents exist.
- Local plans and bank pages are dated; the case notes record the access date.
- Akiya-bank listings are marketed supply with owner consent, not a vacancy census.

## Case note standard

Each note is 700 to 1,200 words and follows `protocol.md`. Each case has an evidence table with source, date, type, and confidence. No causal claims from the cross-case comparison.
