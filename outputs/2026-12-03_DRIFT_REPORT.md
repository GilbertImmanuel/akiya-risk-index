# Drift report

**Date:** 2026-12-03
**Scope:** Phase 1 design versus Sprint 4 implementation

## `research/phase1-design.md`

### Intentional wording drift: market mode sample

**Design:** the market mode shows values for strict units and hatches the 397 thin units.

**Implementation:** the market mode shows 657 measured units. It hatches 397 thin units as market not measurable and 5 strict low-count units as insufficient evidence.

**Why:** the report partition measures 657 units after the 20-dwelling risk rule. The map now matches that count. The 5 strict low-count units are named in the coverage appendix and counted in the map copy. This is an explicit Sprint 4 decision, not a missing feature.

### Intentional encoding drift: index format

**Design:** `index.json` is described as a columnar array with a header row and 1,059 rows with no header object per row.

**Implementation:** `index.json` is a header array followed by 1,059 row arrays. Each row has 17 fields in the header order.

**Why:** the implementation follows the later design instruction that the file has a header row and no per-row keyed object. The encoding is compact, has no keys per row, and stays within the payload budget. No field is missing.

### Intentional map addition: insufficient-evidence hatch in market mode

**Design:** the 13 low-count risk units are hatched as insufficient evidence in the risk mode.

**Implementation:** the risk mode hatches all 13. The market mode also hatches 5 of them because those units pass the strict market definition but have no reportable 2023 risk rate.

**Why:** this keeps the market mode consistent with the 657 measured partition and the coverage appendix. The two hatch patterns remain the only hatch patterns.

### No other drift detected

- 1,059 GeoJSON features.
- 1,059 panel records.
- 1,059 index rows with 17 fields.
- Seven modes: six existing indicators plus market change.
- Six risk classes and six market classes.
- Two hatch patterns.
- 682-municipality coverage banner.
- 397 thin-market units.
- 13 insufficient-risk units.
- 5 strict low-count units.
- 657 measured market units.
- 23 fiscal no-data units.
- 2 change no-data units.
- 126 zero-station units.
- Data payload: 1,773,172 bytes raw and 336,779 bytes gzip, within 1,800,000 and 350,000.

## `research/coverage-appendix.md`

The appendix matches the panel and the map export:

- 682 municipalities outside the survey.
- 29 dropped towns.
- 23 special wards.
- 397 thin-market units.
- 13 insufficient-risk units.
- 2 units with 2023 data only.
- No imputation.
