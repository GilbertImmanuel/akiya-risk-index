# Sprint 0 forward market check

**Date:** 2026-12-02
**Scope:** L01 and L02 2024/2026, XIT001 2024/2025, field-map verification, H3b decision
**Status:** Complete. H3b is testable.

## What was pulled

| Dataset | Years | Files | Notes |
|---|---|---|---|
| L01 地価公示 | 2024, 2026 | `ksj_L01_2024.zip`, `ksj_L01_2026.zip` | Official land prices, January 1 reference |
| L02 都道府県地価調査 | 2024, 2026 | `ksj_L02_2024.zip`, `ksj_L02_2026.zip` | Prefectural land prices, July 1 reference |
| XIT001 | 2024, 2025 | 94 JSON files | 47 prefectures x 2 years, price classification 01 |

The manifests `data/raw/ksj_manifest.json` and `data/raw/reinfolib_manifest.json` record the URL, access date, bytes, and SHA-256 for every file.

## Field maps

L01 changed in 2024. The 2023 positions do not apply to 2024 or 2026.

| Field | 2018 | 2023 | 2024 | 2026 |
|---|---|---|---|---|
| Municipal code | `L01_021` | `L01_022` | `L01_001` | `L01_001` |
| Use category | `L01_025` | `L01_027` | `L01_028` | `L01_028` |
| Price, yen per m2 | `L01_006` | `L01_006` | `L01_008` | `L01_008` |
| Site part 1 | `L01_001` | `L01_001` | `L01_002` | `L01_002` |
| Site part 2 | `L01_002` | `L01_002` | `L01_003` | `L01_003` |

L02 did not change for the fields used here. The 2023 map applies to 2024 and 2026: code `L02_020`, use `L02_025`, price `L02_006`, site parts `L02_001` and `L02_002`.

The official L01 2024 and 2026 data dictionaries were used for the new map. Both define `L01_001` as the municipal code, `L01_008` as the public price, `L01_028` as the use category, and `L01_003` as the sequence. The maps are encoded in `src/14_market_panel.py` and covered by `tests/test_market_panel.py`.

## Coverage

| Dataset | Year | Records or points in panel units | Units | Note |
|---|---|---:|---:|---|
| L01 | 2024 | 17,154 | 1,048 | Residential points |
| L01 | 2026 | 16,807 | 1,048 | Residential points |
| L02 | 2024 | 12,679 | 1,058 | Residential points |
| L02 | 2026 | 12,705 | 1,058 | Residential points |
| XIT001 | 2024 | 292,933 records; 198,356 usable residential | 1,058 | Reported transactions |
| XIT001 | 2025 | 292,545 records; 198,897 usable residential | 1,058 | Reported transactions |

The 2024-2026 L01 match covers 1,048 units. Of these, 897 units have at least three matched sites.

## H3b decision

H3b is the 2023 risk to 2024-2026 price change and 2024-2025 transaction change test in `research/phase1-pre-registration.md`.

| Step | Units |
|---|---:|
| 2023 strict market units, for comparison | 662 |
| H3b sample: 2023 count at least 20, 2023 transactions at least 10, 2024 and 2026 L01 points at least 5, at least 3 matched sites | 659 |
| H3b price sample with a complete 2024-2026 change | 659 |
| H3b transaction sample with 2024 and 2025 transactions | 659 |

- The H3b sample is 659 units, 3 fewer than the 662 strict units. This is not a row loss; the definitions differ because H3b does not require the 2018 L01 threshold.
- No prefecture has less than 50% of its strict units in the H3b sample. The lowest is Saga at 75.0% (3 of 4), then Miyazaki at 80.0% (4 of 5).
- The 398-unit gate passes. H3b is testable.
- The 2024 to 2026 L01 change has a median of +0.95%, a mean of +3.07%, and a range of -7.53% to +31.03% in the 659-unit sample. There is enough variation to estimate the model.

**Decision:** keep H3b in v1. Do not drop it for coverage.

## Caveats

- XIT001 records are reported transactions, not a census. Rural counts remain thin.
- L01 2026 refers to January 2026. The 2023 risk measure is October 2023, so the time order is clean.
- The 3 units outside the H3b sample are not imputed. They stay in the panel and are reported in the H3b flow table.
- The forward L01 and L02 field maps were verified against the official 2024 data dictionary, not against positional assumptions.

## Reproduction

```bash
uv run python src/08_download_ksj.py L01_2024 L01_2026 L02_2024 L02_2026
uv run python src/13_market_pull.py --scope full --years 2024 2025
uv run pytest
```

`market_panel_forward.csv` is built in Sprint 1 from these raw files.
