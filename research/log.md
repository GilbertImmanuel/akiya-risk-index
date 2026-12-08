# Research Log

**Last updated:** 2026-12-02
**Purpose:** A chronological record of searches, sources, and what they changed. This is the audit trail for the dossier.

---

## 2026-12-03 — Phase 1 Build Sprint 4

- **Action:** Built the coverage appendix, the map data export, the market-change mode, two hatch patterns, and the payload check.
- **Coverage:** 682 municipalities outside the survey, 29 dropped towns, 23 special wards, 397 thin market units, 13 insufficient-risk units, 2 2023-only units. No imputation.
- **Map data:** 1,059 GeoJSON features, 1,059 panel records, 1,059 index rows with 17 fields. The index is a header array plus row arrays.
- **Map modes:** six existing indicators plus official land price change, 2018-2023. Risk mode has 6 classes and 13 insufficient-evidence hatches. Market mode has 657 measured units, 397 thin-market hatches, and 5 strict low-count insufficient-evidence hatches.
- **Payload:** 1,773,172 bytes raw and 336,779 bytes gzip across four files. Budget 1,800,000 raw and 350,000 gzip.
- **Map copy:** coverage banner, analyst display breaks, fiscal-strength language, official land price label, index download link.
- **Tests:** 21 pass, including `test_map_export.py` and the offline pipeline. Lighthouse accessibility, best practices, and SEO are 100. No console errors across seven modes.
- **Reviews:** Unslop on the coverage appendix; Goldfish review found one P0 (untracked `index.json`), one rounding defect, and five polish items. All were fixed. The Pages workflow now runs `run_phase1.py --offline` before rendering.
- **Publication:** commit `0dec09a`; Pages deploy succeeded; `map.html` and `data/index.json` return 200.
- **Next:** Sprint 5, report and open data.

---

## 2026-12-03 — Phase 1 Build Sprint 3

- **Action:** Ran the frozen H3a and H3b models, wrote the validation report and hypothesis table, and added validation tests.
- **Pre-registration:** SHA-256 verified against `outputs/pre_registration_hash.txt`.
- **Samples:** H3a 663; H3b price 659; H3b transactions 659. All 47 prefectures. H3b gate 398 passed.
- **H3a:** negative and precise. Continuous coefficient -1.983 per pp risk (95% CI -3.481 to -0.485). Quintile 5 minus quintile 1 = -13.141 pp (95% CI -17.138 to -9.145). L02 and matched-site-weighted models agree. Reading: reflected.
- **H3b price:** negative and precise on the pre-registered quintile difference. Quintile 5 minus quintile 1 = -8.847 pp (95% CI -12.452 to -5.242). L02 and matched-site-weighted models agree. Continuous coefficient is near zero and imprecise. Reading: reflected, as a tail association.
- **H3b transactions:** quintile difference -0.840 pp (95% CI -5.754 to 4.074). Reading: inconclusive.
- **Overall:** inconclusive. Both price tests point to reflection, but the transaction test is too imprecise to complete the pre-registered sign combination.
- **Outputs:** `outputs/validation_report.md`; `outputs/hypothesis_results.csv`; `tests/test_validation.py`; updated `src/run_phase1.py` and `tests/test_phase1_pipeline.py`.
- **Tests:** 18 pass.
- **Next:** Sprint 4, coverage appendix, map export, and feature freeze.

---

## 2026-12-03 — Phase 1 Build Sprint 2

- **Action:** Built the Phase 1 index, the 3 risk by 4 outcome partition table for both windows, and the offline pipeline entry point.
- **Index:** `index_v1.csv` has 1,059 rows and 37 columns. No composite score. Risk tiers: 106 high, 306 middle, 647 low. High risk level-only 67; trend-inclusive 106. H3a sample 663. H3b price and transaction sample 659 each.
- **Price tiers:** 2018-2023: 311 falling, 114 flat, 232 rising, 402 not measured. 2024-2026: 119 falling, 216 flat, 324 rising, 400 not measured.
- **Partition:** `market_partition.csv` has 24 rows, two windows, three risk tiers, four outcome tiers, and zero-count cells. Each window sums to 1,059.
- **Pipeline:** `run_phase1.py --offline` runs the index step from the committed `panel_v1.csv`. `--rebuild-data` rebuilds the forward market panel and `panel_v1.csv` before the index.
- **Tests:** 15 pass, including `test_index.py` and `test_phase1_pipeline.py`.
- **Next:** Sprint 3, H3a and H3b validation.

---

## 2026-12-03 — Phase 1 Build Sprint 1

- **Action:** Built the forward market panel and the 1,059-unit Phase 1 analysis panel.
- **Forward panel:** `market_panel_forward.csv` has 3,177 rows, 1,059 units x 2024/2025/2026. L01 2024 and 2026 cover 1,048 units each; L02 covers 1,058 each; XIT001 2024 and 2025 cover 1,058 units each. The 2024-2026 L01 match has at least three sites in 897 units.
- **Panel:** `panel_v1.csv` has 1,059 rows and 67 columns. It joins the 2018/2023 base, forward market, 2025 Census, FY2022 fiscal strength, and accessibility.
- **Risk:** 1,046 reportable values, 13 insufficient, 1,040 persistence values, 34 persistent high-risk, 32 units within 0.5 pp of 5%, and 238 within 0.5 pp of 2%.
- **Market:** 662 strict 2023 units, 397 thin units, 665 forward strict units, and a 659-unit H3b sample for both price and transactions.
- **Correction:** The Sprint 0 note and plan had reported 646 price and 657 transaction units. That check added the 2018 L01 threshold, which the pre-registration does not require. The pre-registered H3b sample is 659 units for both outcomes. The note is corrected.
- **Design correction:** The design now records the verified L01 2024/2026 field map, replacing the stale 2023 positions.
- **Tests:** 12 pass, including the forward panel schema and panel schema tests.
- **Next:** Sprint 2, `index_v1.csv` and the partition table.

---

## 2026-12-02 — Phase 1 Build Sprint 0

- **Action:** Verified the checkout and 10 tests, added the fixed seed, added L01/L02 2024 and 2026, added the XIT001 year option, pulled XIT001 2024/2025, and verified the forward field maps.
- **Checkout:** clean at `24fccbe`; 10 tests passed before the changes.
- **Seed:** `RANDOM_SEED = 20261202` in `src/00_config.py`.
- **L01/L02:** downloaded 2024 and 2026 from NLFTP; manifests updated. L01 2024 and 2026 use a new schema, not the 2023 positions. The map is `code=L01_001`, `use=L01_028`, `price=L01_008`, `site1=L01_002`, `site2=L01_003`. L02 keeps the 2023 map. The official L01 2024 and 2026 data dictionaries were used.
- **XIT001:** pulled 2024 and 2025 for all 47 prefectures. 2024 has 292,933 records and 198,356 usable residential records; 2025 has 292,545 and 198,897. Both cover 1,058 panel units.
- **L01 coverage:** 2024 has 17,154 residential points in 1,048 units; 2026 has 16,807 in 1,048 units. The 2024-2026 match covers 1,048 units, and 897 have at least three matched sites.
- **L02 coverage:** 2024 has 12,679 points and 2026 has 12,705, each covering 1,058 units.
- **H3b decision:** testable. The pre-registered sample has 659 units for both the price and transaction outcomes, above the 398 gate. This is 3 fewer than the 662 strict units because H3b does not require the 2018 L01 threshold; it is not row loss. No prefecture has less than 50% of its strict units in the sample. H3b stays in v1.
- **Outputs:** `outputs/sprint0_forward_market_check.md`; `src/00_config.py`; `src/08_download_ksj.py`; `src/13_market_pull.py`; `src/14_market_panel.py`; `tests/test_market_panel.py`; manifests.
- **Next:** Sprint 1, build `panel_v1.csv` and `market_panel_forward.csv`.

---

## 2026-12-02 — Phase 1 design

- **Action:** Ran the Phase 1 design flow with four fresh-context Goldfish reviews, a source audit, a design document, and a pre-registration file.
- **Source audit:** Housing starts cover 815/1,059 units and 0/244 towns and villages, so the scored pressure lens is deferred. IPSS projections cover 1,728 municipalities. Plan adoption is a summary PDF; support corporations cover 103 municipalities. L01/L02 2024, 2025, and 2026 and XIT001 2024/2025 are available.
- **Design:** v1 is a risk and market-adjustment atlas. Headline is the 2023 dilapidated other-vacant rate with a 20-dwelling minimum. Risk covers 1,046 units; persistence covers 1,040; 13 units are insufficient evidence. H3a uses the 2018 risk to predict 2018-2023 change (n=663). H3b uses the 2023 risk to predict 2024-2026 L01 change and 2024-2025 transaction change, with a 398-unit coverage gate. The policy typology is replaced by a 3 risk by 4 outcome partition on all 1,059 units. Pressure scoring and the typology move to v1.1.
- **High-risk definition:** trend-inclusive, 106 units, 30 strict, 76 thin. Level-only is 67, 15 strict, 52 thin.
- **Map:** one new market-change mode, class-only GeoJSON, columnar `index.json`, two hatch patterns, 682 coverage banner, special-ward fiscal not available. Data payload budget 1.8 MB raw and 0.35 MB gzip.
- **Reviews:** four brainstorm reviews and three design reviews found H3 timing and sign errors, the empty typology, the 29-town survivor cohort, map payload issues, and missing implementation contracts. The design incorporates the fixes.
- **Outputs:** `research/phase1-design.md`; `research/phase1-pre-registration.md`; `outputs/pre_registration_hash.txt`; `research/plan.md` update.
- **Approval:** approved by the project owner on 2026-12-02.
- **Next:** Phase 1 implementation.

---

## 2026-12-02 — Stage F gate check and memo

- **Action:** Verified every Phase 0 gate against the processed files, reran the akiya-bank check, and wrote the Stage F go/no-go memo.
- **Join check:** vacancy 2023 1,059/1,059; vacancy 2018 1,057/1,059 (上富田町 and 川越町 missing); total dwellings 2023 1,059/1,059; total dwellings 2018 1,057/1,059; census 1,059/1,059; fiscal 1,036/1,059 (23 special wards); accessibility 1,059/1,059.
- **Market check:** 2,118 rows; strict 662/1,059 (62.5%); any market data 1,059/1,059; towns and villages 85/244 strict (34.8%). The 2023 `market_thin` flag is 391; 397 units fail the full strict definition.
- **Context check:** 2013 812/815; 2008 805/815; 1 and 35 boundary changes; vacancy-total level correlation 0.9951 and 0.9899; median ratios 0.942 and 0.857. Context only.
- **Akiya-bank check:** AtHome `https://www.akiya-athome.jp/government/` still returns **503**; LIFULL `https://www.homes.co.jp/akiyabank/towns/` still returns **403** on 2026-12-02. The MLIT page `https://www.mlit.go.jp/totikensangyo/const/sosei_const_tk3_000131.html` names the two operator lists. A web search restricted to mlit.go.jp returned only those links. A capped Agent Reach search failed at DNS before it could run or bill. No current municipal list was used.
- **Decision:** Conditional go. Five of six gates pass; the akiya-bank gate is partial. Phase 1 excludes the municipal akiya-bank dummy until a current list gives a definitive status for at least 1,006 of the 1,059 units.
- **Review:** A fresh-context adversarial review found five P1 and fifteen P2 findings. The memo and case-study files were revised for the market-sample attribution, 2018 coverage, strict thin-cell rule, 95% guardrail, exact 682 denominators, special-ward fiscal gap, 神流町 classification, schedule, and decision record. The review is in local `memory/reviews/stage-f-goldfish.md`.
- **Outputs:** `docs/phase0_go_no_go.md`; corrected `research/case_studies/05_aizubange_fukushima.md`, `synthesis.md`, `README.md`, `07_kanna_gunma.md`; `docs/case-studies.qmd`.
- **Commits:** `dc14cfa` (case-study corrections), `ef212a6` (memo); pushed to `main`.
- **Approval:** approved by the project owner on 2026-12-02.
- **Next:** Phase 1 design.

---

## 2026-12-01 — Case studies built

- **Action:** Built the Stage E candidate table, selected eight municipalities, wrote the selection memo, protocol, eight case notes, and a cross-case synthesis, and published a public case-studies page.
- **Selection:** 8 cases in 7 regions: **川崎町** (Fukuoka), **新上五島町** (Nagasaki), **室戸市** (Kochi), **軽井沢町** (Nagano), **会津坂下町** (Fukushima), **山陽小野田市** (Yamaguchi), **神流町** (Gunma), and **中川町** (Hokkaido). Six are in the 1,059 panel; 神流町 and 中川町 are among the 682 towns and villages outside it.
- **Coverage:** 6 towns or villages and 2 small cities; 2 coverage-gap cases; all six archetypes, including the composition counterexample (軽井沢町) and the active-response case (山陽小野田市).
- **Findings:** high structural risk clusters with weak fiscal capacity and thin markets; 軽井沢町 shows why total vacancy cannot be the risk measure; akiya banks are common but conversion and capacity differ; a plan is not capacity by itself; the market-lag hypothesis is plausible but not proven because municipal transaction counts are thin.
- **Design:** The public page uses the existing statistical-atlas system: IBM Plex Serif and Sans, cool survey paper, ruled case sections, a wide selection table, and sticky facts rails. No cards, shadows, all-caps labels, or decorative motion. Desktop and mobile checked with Playwright; the Impeccable detector returned no findings.
- **Video:** No case required video evidence, so the `watch` skill was not used. The protocol records video as an optional source.
- **Outputs:** `research/case_studies/README.md`, `protocol.md`, eight case notes, `synthesis.md`; `src/16_case_candidates.py`; `data/processed/case_candidates.csv`; `docs/case-studies.qmd`; `docs/styles.css`, `docs/_quarto.yml`, `docs/index.qmd`.
- **Next:** akiya-bank municipal list, go/no-go memo, and Phase 1.

---

## 2026-12-01 — Akiya-bank operator pages retried; still blocked

- **Action:** Retried AtHome `https://www.akiya-athome.jp/government/` and LIFULL `https://www.homes.co.jp/akiyabank/towns/` with both httpx and Playwright.
- **Result:** AtHome still returns **503 emergency maintenance**. LIFULL still returns **403 CloudFront** on the root, prefecture, and paginated pages.
- **Archive:** No newer Wayback capture. The latest are AtHome 2026-08-11 (908 participants) and LIFULL 2026-01-28 (772). They are not current and were not used.
- **Decision:** Do not scrape or bypass. Keep the aggregate and prefecture tables. Next: manual save from a user browser, or proceed to Stage E with a documented gap.

---

## 2026-11-27 — Akiya-bank aggregates built; municipal list blocked

- **Action:** Added `src/15_akiya_bank.py` and downloaded three official MLIT PDFs: overview, national trend, and prefecture participation rates. Built the national trend, 47 prefecture rates, and the current summary.
- **Trend:** 53 points from **March 2018 to October 2026**. Participants rose from **487 to 1,155**; listings rose from **3,458 to 20,010**. The chart labels **20,089** current listings; the October month-end bar is **20,010**. Both are retained.
- **Current:** **1,155** participants, **750** listing municipalities, **~29,000** cumulative transactions, national participation rate **65.5%**.
- **Prefecture:** 47 rates; range **12.2% (Okinawa) to 100.0% (Toyama, Oita)**. Tokyo 19.4%, Aichi 27.8%, Osaka 46.5%.
- **Blocker:** AtHome `government/` returned **503 emergency maintenance**; LIFULL `towns/` returned **403 CloudFront** on 2026-11-27. The Wayback snapshots are stale (AtHome 908 on 2026-08-11; LIFULL 772 on 2026-01-28) and were not used as current. No scraping or bypass.
- **Validation:** 53 trend rows; 47 prefecture rows; 58 percentage tokens with the last 11 axis labels; national average 65.5%; `uv run pytest` 10 passed; `ruff` clean.
- **Outputs:** `data/processed/akiya_bank_trend.csv`, `akiya_bank_prefecture.csv`, `akiya_bank_summary.csv`; `data/raw/akiya_bank_manifest.json`; `src/15_akiya_bank.py`; `tests/test_akiya_bank.py`.
- **Next:** retry the operator pages or save them manually; then build the municipal participation table. If still blocked, proceed to Stage E with a documented gap.

---

## 2026-11-26 — Market panel built

- **Action:** Pulled XIT001 transaction prices for all 47 prefectures, 2018 and 2023 (94 files; 314,309 records in 2018 and 292,780 in 2023 before filtering). Downloaded KSJ L01 and L02 for 2018 and 2023. Built the pilot and full municipal market panels.
- **Schema finding:** the 2018 L01 and L02 shapefiles use different field positions from 2023. L01 2018 uses administrative code `L01_021` and use `L01_025`; L01 2023 uses `L01_022` and `L01_027`. L02 2018 uses code `L02_021`; L02 2023 uses `L02_020`. The parser keeps explicit per-year field maps.
- **Definitions:** transaction prices only (`priceClassification=01`); residential land, land-and-building, and condominium transactions; L01 residential points for the headline land-price level and matched-site change; L02 as robustness. The 2018 row has no five-year change because 2013 was not pulled.
- **Pilot:** 89 units in Tokyo, Nagano, and Kochi. Strict coverage **64.0%**; Tokyo 92.2%, Nagano 32.0%, Kochi 15.4%.
- **Full panel:** **2,118 rows** (1,059 units x 2 years). Strict coverage **62.5%** (662 units); any market data **100%**. Designated cities 19/20; special wards 19/23; cities 539/772; towns/villages 85/244 (34.8%). L01 matched sites: 16,451; L02: 12,643.
- **Validation:** unique `(region_code, year)` keys; transaction counts equal the asset-type sum; 12 units have no residential L01 points in 2023; 2 units have no reported transactions in 2023; 2018/2023 municipality-boundary moves among matched sites: 0.
- **Licence:** L01 2018 is free for commercial use with attribution under the pre-2019 KSJ terms; L01 2023 and L02 are open data. Documented in `DATA_LICENCES.md` and `data/processed/README.md`.
- **Outputs:** `data/processed/market_panel.csv`, `panel_with_market.csv`, `market_panel_pilot.csv`, `pilot_panel_v3.csv`; `src/13_market_pull.py`, `src/14_market_panel.py`; `data/raw/reinfolib_manifest.json`.
- **Next:** Stage D — akiya-bank participation.

---

## 2026-11-26 — Public map v1 built

- **Action:** Built `src/07_export_map.py` and the public map page. The map shows six fixed-break indicators for 1,059 municipal units: dilapidated other-vacancy rate, total vacancy rate, 2018–2023 dilapidated change, 2020–2025 population change, FY2022 fiscal strength, and heavy-rail station density.
- **Data:** boundaries simplified at 500 m in EPSG:6933, rounded to 0.001°; `municipalities.geojson` 1.42 MB raw and 0.27 MB gzip; `panel.json` 0.25 MB; `meta.json` 3.5 KB.
- **Interface:** Leaflet 1.9, native indicator select, legend, distribution, highest/lowest lists, hover tooltip, click popup, reset view, and URL state `?metric=...`.
- **Validation:** 1,059 features, unique codes, valid geometries, complete classes; all six metrics switch; deep link works; desktop and mobile layouts checked. Lighthouse **100 accessibility, 100 best practices, 100 SEO**.
- **Stack change:** MapLibre 5 and 4 both failed to initialise in the test browser; Leaflet 1.9 replaced it for v1. The OJS input also failed because Quarto’s runtime lacked `view`, so the map uses a native select.
- **Outputs:** `docs/map.qmd`, `docs/map.js`, `docs/styles.css`, `docs/data/municipalities.geojson`, `docs/data/panel.json`, `docs/data/meta.json`, `src/07_export_map.py`.
- **Next:** Stage C — market data.

---

## 2026-11-25 — 2013/2008 city/ward context built

- **Action:** Pulled 2013 table 53 (`0003100835`, 103,740 API rows) and 2008 table 043-2 (`0003010419`, 101,850 rows) via the e-Stat API; parsed categories, mapped old codes to 2023 units, and built `vacancy_context_2008_2023.csv`.
- **Coverage:** 2013 covers **812/815** city/ward units; 2008 covers **805/815**. The missing units were towns/villages in those waves. 2013 has **1** post-2013 boundary change; 2008 has **35** post-2008 changes.
- **Validation:** 2013 vs 2018 vacant-count correlation **0.995**, median ratio **0.942**; 2008 vs 2018 **0.990**, median ratio **0.857**. 2008 has five ±20-dwelling composition rounding differences; 2013 has none.
- **Decision:** use 2013 and 2008 as **city/ward context with boundary flags**; do not build a four-wave municipal panel. Rates are not computed for 2008/2013 because total dwellings are not in these tables.
- **Outputs:** `data/processed/vacancy_context_2008_2023.csv`, `data/interim/vacancy_2008.csv`, `data/interim/vacancy_2013.csv`, `outputs/vacancy_comparability.txt`; parser `src/12_vacancy_context.py`.
- **Next:** Stage B — public map v1.

---

## 2026-11-25 — Roadmap revised after accessibility and Pages milestones

- **Action:** Rewrote `plan.md` around the remaining Phase 0 stages: **A** 2013/2008 context, **B** public map v1, **C** market data, **D** akiya-bank, **E** case studies, **F** go/no-go, then Phase 1a–1d.
- **Rationale:** A closes the last e-Stat-only vacancy task; B uses existing data and replaces the placeholder map; C unblocks the market-lag question; D is independent; E needs C; F is the gate.
- **Changes:** Updated the data schema for the actual accessibility v0 fields and the market v1 fields; updated milestones M0–M2 to complete; added map-performance risk; changed the market window to 2018/2023 for v1.
- **Next:** Stage A — pull 2013 table 53 and 2008 table 043-2.

---

## 2026-11-23 — Accessibility v0 (N03/N02/S12)

- **Action:** Downloaded KSJ **N03** (2023-01-01 boundaries), **N02** (FY2023 rail), and **S12** (FY2023 passengers); recorded URLs, sizes, and SHA-256 in `data/raw/SOURCES.md` and `data/raw/ksj_manifest.json`.
- **Boundaries:** built `data/interim/municipal_boundaries.gpkg`; 1,059/1,059 panel units, designated-city wards dissolved, special wards separate, `所属未定地` excluded; median area ratio vs census **1.0000**.
- **Stations:** 10,240 N02 records → 9,007 facilities after excluding funicular/trolleybus; 8,399 heavy-rail, 608 tram-only. Representative points from platform LineStrings; grouped by N02 group code.
- **Spatial join:** first matched to all N03 municipality polygons, then restricted to the panel, so stations in the 682 missing towns are not reassigned to neighbours. 7,479 heavy-rail stations in the panel; 924 outside; 126 units (11.9%) have no heavy-rail station.
- **Passengers:** S12 FY2023; no-data records store 0, so only duplicate code 1 + existence code 1 were summed. 6,536/7,479 heavy stations (87.4%) have data.
- **Associations:** station density vs population density **ρ=+0.701**; vs 2023 dilapidated other-vacancy rate **ρ=−0.447**; vs 2018–2023 change in that rate **ρ=−0.018**. Descriptive, not causal.
- **Outputs:** `accessibility_2023.csv`, `panel_with_accessibility_2023.csv`, `pilot_panel_v2.csv`, `station_assignments.csv`, `zero_station_municipalities.csv`, `accessibility_validation.txt`.
- **Caveat:** passenger metrics are secondary and coverage-sensitive; nearest-station distance and travel time deferred to Phase 1.
- **Next:** market data (MLIT key pending; CSV fallback), akiya-bank participation, case studies, go/no-go memo.

---

## 2026-11-23 — Total dwellings and proper vacancy rates

- **Action:** Pulled 2023/2018 table 1-2-1 (`0004021421` / `0003355290`) and built `dwellings_2023.csv`, `dwellings_2018.csv`, `vacancy_panel_2018_2023.csv`, and `pilot_panel_v1.csv`.
- **Validation:** total dwellings 65,046,700 / 62,407,400; **1,059/1,059** and **1,086/1,086** coverage; vacancy counts match tables 34-2/35-2 with **0 mismatches**.
- **Coverage:** the 682 missing municipalities hold 500,360 vacant (5.6%), 327,880 other vacant (8.5%), and **89,240 dilapidated other vacant (10.0%)** — the risk measure has a larger coverage gap.
- **Proper rates:** top 2023 dilapidated other-vacancy rates are 川崎町 12.25%, 新上五島町 11.89%, 平戸市 9.29%, 垂水市 9.29%, 室戸市 9.11%. Largest increases: 川崎町 +8.48 pp, さつま町 +6.51, 有田川町 +5.48, 新上五島町 +5.23, 平戸市 +4.79.
- **Proxy comparison:** household proxy vs proper rate Spearman **0.991**; 軽井沢町 is proxy rank 9 vs proper rank 35. The proxy misranks secondary-home/large-household places; the proper denominator is required.
- **Caveat:** municipal survey estimates are noisy; the top rates/changes need uncertainty bands.

---

## 2026-11-17 — Fiscal capacity and pilot panel v0

- **Action:** Pulled the municipal fiscal strength index from SSDSE table D 行政基盤 (`statsDataId=0000020204`, indicator D2201) for FY2022; built `data/interim/fiscal_2022.csv`. Built the first pilot panel for Tokyo, Nagano, and Kochi (`data/processed/pilot_panel_v0.csv`).
- **Fiscal result:** 1,913 areas; 1,036 of 1,059 analysis units covered (97.8%). The 23 Tokyo special wards have no index because the index is municipal, not ward-level. FY2023/2024 return no data in this table; FY2022 is the latest.
- **Pilot result:** 89 units (Tokyo 51, Nagano 25, Kochi 13). No missing 2018 vacancy or 2025 census; 23 special wards missing fiscal.
- **Preliminary pattern:** using dilapidated “other vacant” per 1,000 households as a provisional proxy, Kochi’s rural cities and Nagano’s towns/cities rank highest; Tokyo’s wards/suburbs lower. Not a final ranking.
- **Next:** total dwellings (proper denominator), accessibility, market data (MLIT key pending), akiya-bank participation, case studies, go/no-go memo.

---

## 2026-11-16 — 2025 Census municipal data pulled

- **Action:** Used the e-Stat API to pull 2025 Census table 1-2 (`0004050417`) and table 1-1 (`0004050397`); built `data/interim/census_2025.csv`.
- **Result:** 1,961 areas; 2020 population 126,146,099; 2025 population 123,049,524; total households 57,124,507.
- **Discrepancy:** the API table’s national 2025 population is **123,049,524**, while the summary PDF headline is **122,972,528** (difference **76,996**). The API table is internally consistent with its 2020 baseline and five-year change. Use the API table for municipal joins; cite the headline separately.
- **Households:** the table’s total households are **57,124,507**; the summary’s general households are **57,182,000**. Do not mix the concepts.
- **Next:** local finance/accessibility and the Tokyo/Nagano/Kochi pilot; MLIT key pending.

---

## 2026-11-16 — e-Stat API active; 2013/2008 are city/ward only

- **Action:** Tested the e-Stat application ID from `.env` and queried the 2013/2008 table lists.
- **Result:** 2013 table 53 (`statsDataId=0003100835`) and 2008 table 043-2 (`statsDataId=0003010419`) are **市区 only**. They do not include towns/villages. The 2008 table 043-1 is prefectural.
- **Decision (D4 updated):** core panel is **2018–2023** (balanced 1,057 units); 2013/2008 are **city/ward context only**. A four-wave municipal panel including towns/villages is not available from the API.
- **Why it mattered:** this avoids a false four-wave panel and keeps the municipal coverage honest. It also confirms the project’s core comparison is 2018–2023.
- **Next:** optionally parse the 2013/2008 市区 tables; build the Tokyo/Nagano/Kochi pilot.

---

## 2026-11-16 — 2018–2023 crosswalk built; no mergers in the period

- **Action:** Downloaded the e-Stat municipal merger/boundary-change history (3,507 rows) and built `src/03_crosswalk.py`.
- **Result:** 18 status changes between 2018 and 2023, but **no municipal mergers**. The vacancy-table coverage change is **threshold-driven**: 29 towns/villages dropped out of 2023 and 2 entered. One name change (28221 篠山市 → 丹波篠山市).
- **Balanced panel:** **1,057 units** (1,056 matched + 1 name change). The 29 dropped and 2 added units are retained in the full crosswalk but excluded from the balanced panel.
- **Output:** `data/processed/municipality_crosswalk_2018_2023.csv`.
- **Why it mattered:** the 2018–2023 panel is simpler than assumed; the harder harmonisation problem starts with 2013 and 2008.

---

## 2026-11-16 — 2018 table parsed; measured dilapidation fell

- **Action:** Downloaded 2018 table 35-2 (`statInfId=000031865730`) and refactored `src/02_parse_vacancy.py` to handle both 2018 and 2023 layouts.
- **Result:** 2018 national totals: 8,488,600 vacant; 3,487,200 "other vacant"; 1,006,000 dilapidated "other vacant"; 799,900 dilapidated detached. 2018 covers 1,086 clean units (271 towns/villages), 95.2% of the vacancy stock; 411,330 (4.85%) uncovered.
- **Comparison:** broad "other vacant" **+10.6%** (2018→2023), but dilapidated "other vacant" **−11.0%** (1,006,000 → 895,300). The dilapidated share fell from 28.8% to 23.2%. Part of the decline is likely `廃屋` attrition — the worst structures leaving the survey — alongside policy/redevelopment effects.
- **Why it mattered:** the measured risk trend is not monotonic. The headline measure is a lower bound that can fall when the worst structures leave the statistics. The dossier now carries this caveat.
- **Next:** 2013 table 53 (+ 町村) and 2008 table 043-1.

---

## 2026-11-16 — Phase 0 parse corrects the coverage calculation

- **Action:** Downloaded the 2023 table 34-2 Excel from e-Stat (`statInfId=000040209901`) and parsed it with `src/02_parse_vacancy.py`.
- **Result:** The table's 1,235 municipal reporting rows are **not a clean municipality count**. They include duplicate hierarchy levels: 792 cities (20 designated + 772 non-designated), 23 special wards, 244 towns/villages, 175 designated-city wards, and 1 Tokyo special-wards group. The clean analysis universe is **1,059 units**.
- **Coverage:** 682 of 926 towns/villages (73.6%) are missing. The covered units account for **8,501,240 vacant dwellings (94.4%)**; the missing municipalities hold **500,360 (5.6%)**.
- **National risk measure:** **895,300 dilapidated "other vacant"** dwellings (23.2% of 3,856,000), of which **715,000 are detached**.
- **Supersedes:** the earlier provisional figures of 1,235 units, 249 covered towns/villages, and 677 missing. Those were based on the table's row count, not the hierarchy.
- **Why it mattered:** the coverage gap is not just a place-count issue; 5.6% of the vacant stock is outside the measured universe. The dossier and memory were updated.

---

## 2026-11-12

### 1. Project state check

- **Action:** Listed the project root and searched for existing files.
- **Result:** Empty project; no existing `research/` notes. This dossier starts from scratch.
- **Why it mattered:** No prior work to preserve or contradict.

### 2. Headline vacancy statistics

- **Query:** 2023 住宅・土地統計調査 空き家 900万 13.8%.
- **Sources:** Statistics Bureau summary PDF; e-Stat table 34-2; secondary summaries.
- **Result:** Confirmed 9.0m vacant / 13.8%; later confirmed exact figures: 9,002,000 vacant / 65,047,000 dwellings / +513,000 from 2018. The brief's 507,000 was the preliminary figure.
- **Why it mattered:** Established the verified headline and the first correction.

### 3. Municipal vacancy table

- **Query:** e-Stat 住宅・土地統計調査 市区町村別 空き家の種類.
- **Source:** e-Stat table 34-2, `https://www.e-stat.go.jp/dbview?sid=0004021631`.
- **Result:** Found the table "空き家の種類(4区分)、腐朽・破損の有無(2区分)、建て方(2区分)、構造(2区分)別空き家数－全国、都道府県、市区町村." The dimension list has 1,283 items; parsing showed 1 national row, 47 prefectures, and 1,235 municipal units.
- **Why it mattered:** Confirmed that municipal 4-category vacancy data and dilapidation data exist.

### 4. Coverage calculation

- **Action:** Compared the 1,235 municipal units with 2024 municipality counts (792 cities, 23 special wards, 171 designated-city wards, 926 towns/villages).
- **Result:** About 249 towns/villages covered; about 677 (73%) missing. About 39% of all 1,741 local governments are absent.
- **Why it mattered:** Identified the biggest scope problem in the brief. This drove decision D1.

### 5. 2018 comparability

- **Query:** 平成30年住宅・土地統計調査 表番号 空き家の種類 4区分 市区町村.
- **Result:** 2018 table 35-2 has the same 4-category / dilapidation / building-type structure. The label was `その他の住宅`.
- **Why it mattered:** 2018–2023 is a comparable core.

### 6. 2013 and 2008 comparability

- **Queries:** 平成25年 / 平成20年 住宅・土地統計調査 市区町村 空き家.
- **Result:** 2013 table 53 is `市区` only; a separate `町村` table must be identified. 2008 table 043-1 uses 5 vacancy categories. Both need a table-by-table audit.
- **Why it mattered:** The four-wave panel is feasible but not automatic. This is open question A1/A2.

### 7. Definitions

- **Source:** Statistics Bureau, *令和5年住宅・土地統計調査 用語の解説*, `https://www.stat.go.jp/data/jyutaku/2023/pdf/yougo.pdf`.
- **Result:** `賃貸・売却用及び二次的住宅を除く空き家` includes long-term absence, demolition-planned homes, storage, unknown use, and genuine abandonment. `廃屋` is not counted as a dwelling. The survey does not produce mesh statistics.
- **Why it mattered:** Corrected the brief's "abandoned, inherited, or unusable" framing and set up the dilapidated-subset measure.

### 8. Sample design

- **Source:** Statistics Bureau survey documentation.
- **Result:** About 200,000 unit districts, ~3.4m dwellings (~5% of stock); target SE 5% for cities, 10% for 15k+ towns.
- **Why it mattered:** Municipal estimates are noisy; uncertainty must be reported.

### 9. Confirmed 2023 details

- **Source:** `https://www.stat.go.jp/data/jyutaku/2023/pdf/kihon_gaiyou.pdf`.
- **Result:** 65,047k dwellings; 9,002k vacant; 13.8%; 3,856k other vacant; 4,436k rental; 326k sale; 384k secondary; 74% of other vacant detached; 1.416m households own a vacant dwelling; 47.5% of owner-owned vacant dwellings are other vacant.
- **Why it mattered:** Provided the exact composition and the detached-house focus.

### 10. 2025 Census

- **Source:** `https://www.stat.go.jp/data/kokusei/2025/kekka/pdf/summary_01.pdf`.
- **Result:** 122,972,528 population; −2.5% from 2020; 57,182k households; +1,477k; 2.10 persons/household; 91.2% of municipal units shrinking; 28.4% shrinking ≥10%.
- **Why it mattered:** Added the demand-side context and the household-growth nuance.

### 11. Policy timeline

- **Source:** MLIT Vacant Houses Act page, `https://www.mlit.go.jp/jutakukentiku/house/jutakukentiku_house_tk3_000035.html`.
- **Result:** 2023 amendment effective 2023-12-13; 2026 amendment effective 2026-09-03; links to the 2023 amendment page and enforcement survey.
- **Why it mattered:** Corrected the brief's policy dates.

### 12. 2023 amendment details

- **Source:** MLIT 2023 amendment page, `https://www.mlit.go.jp/jutakukentiku/house/jutakukentiku_house_tk3_000138.html`.
- **Result:** `管理不全空家等` is a pre-`特定空家` category; guidance → recommendation; support corporations and promotion zones.
- **Why it mattered:** Clarified the legal sequence and the tax trigger.

### 13. Tax treatment

- **Sources:** MLIT tax overview, `https://www.mlit.go.jp/jutakukentiku/house/content/002019834.pdf`; Local Tax Act excerpt, `https://www.mlit.go.jp/jutakukentiku/house/content/002019832.pdf`.
- **Result:** Residential land exception 1/6 (≤200㎡) / 1/3 (>200㎡); removed after a recommendation for `特定空家` or `管理不全`; actual bill may rise less than 6x.
- **Why it mattered:** Corrected the "6x tax" oversimplification.

### 14. Enforcement statistics

- **Source:** MLIT 2025 enforcement survey, `https://www.mlit.go.jp/jutakukentiku/house/content/001984996.pdf`; press release.
- **Result:** 3,211 `管理不全` guidance cases in 185 municipalities; 378 recommendations in 40; 1,541 municipalities with plans; 95 support corporations in 64 municipalities; 4 promotion zones.
- **Why it mattered:** Established the scale of enforcement and its endogeneity.

### 15. 2026 registration obligation

- **Source:** MOJ, `https://www.moj.go.jp/MINJI/minji05_00687.html`.
- **Result:** 2026-04-01; within 2 years; pre-existing changes by 2028-03-31; penalty up to ¥50,000; not a tax.
- **Why it mattered:** Separated registration reform from the vacancy-tax debate.

### 16. Kyoto local tax

- **Source:** Kyoto City, `https://www.city.kyoto.lg.jp/gyozai/page/0000296672.html`.
- **Result:** `非居住住宅利活用促進税` planned for FY2030, one-year delay from FY2029 due to system development; local tax, not national.
- **Why it mattered:** Corrected the "2026 akiya tax" assumption.

### 17. National tax proposal

- **Sources:** Jiji / Nikkei / Asahi coverage, 11 December 2025; DPFP policy page.
- **Result:** DPFP `空室税` bill submitted; aimed at non-residential/investment housing in urban areas; not law.
- **Why it mattered:** Separated proposal from law.

### 18. MLIT transaction API

- **Source:** `https://www.reinfolib.mlit.go.jp/help/apiManual/xit001/`.
- **Result:** XIT001; 2005 Q3+; contract prices 2021+; municipal `city` parameter; free API key; attribution.
- **Why it mattered:** Confirmed the market data are feasible.

### 19. Akiya-bank feasibility

- **Sources:** MLIT national akiya-bank page, `https://www.mlit.go.jp/totikensangyo/const/sosei_const_tk3_000131.html`; participation trend PDF.
- **Result:** 1,155 participating municipalities; 750 listing; 20,089 current listings; ~29,000 cumulative transactions (Oct 2026); portals block automated access (403/CloudFront).
- **Why it mattered:** Decided D6: no scraping; use official aggregates/participation/manual counts.

### 20. Existing work

- **Sources:** Tokyo City University prediction map coverage; Tokyo Foundation 2025; JRI 2025; LIXIL 2020; ResearchSquare 2026; Nikkei/KurashiMap.
- **Result:** A crowded field, but no open, reproducible, multi-wave municipal risk+activation index with uncertainty and market validation.
- **Why it mattered:** Defined the gap and the positioning.

### 21. e-Stat licence

- **Source:** `https://www.e-stat.go.jp/terms-of-use`.
- **Result:** CC BY 4.0-compatible; commercial use allowed; attribution required.
- **Why it mattered:** Confirmed the open-data path.

### 22. Decisions recorded

- **Action:** Recorded D1–D8 in `decisions.md`; user accepted all recommended options.
- **Result:** Scope is now: 1,235-unit universe + 6–8 case studies; map + open data/code + report; risk + activation + capacity lenses; 2008–2023 core; equal weights headline; official akiya-bank aggregates; researchers/policymakers primary.
- **Why it mattered:** The project has a stable identity for Phase 0.

---

## Discrepancies and how they were resolved

| Discrepancy | Sources | Resolution |
|---|---|---|
| 507k vs 513k five-year vacancy increase | Preliminary vs confirmed 2023 survey | Use **513k** (confirmed). |
| 65.02m vs 65.047m dwellings | Brief vs confirmed survey | Use **65,047,000**. |
| "Other vacant" = abandoned | Brief vs survey definition | Use the survey definition; call it **residual/other vacant**, not abandoned; use **dilapidated other vacant** as the risk proxy. |
| 9.0m vacant vs 8.995m/9.002m | Preliminary vs confirmed | Use **9,002,000**. |
| 2023 Act "designation" | Brief vs statute/guidance | Use **determination + guidance/recommendation**; the tax trigger is the **勧告**. |
| "6x tax" | Media shorthand vs tax law | Say **taxable value up to 6x**; actual bill may rise less. |
| 2026 "akiya tax" | Media/policy debate vs law | No national akiya tax; DPFP bill not law; Kyoto local tax FY2030; registration obligation separate. |
| Akiya-bank coverage | Portal marketing vs actual data | 1,155 participants, 750 listing, 20,089 listings; not a vacancy census. |

---

## Next log entry

Phase 0: download and parse the 2023 table; reconcile 2018/2013/2008; build the code crosswalk; pilot Tokyo/Nagano/Kochi; test akiya-bank participation data.
