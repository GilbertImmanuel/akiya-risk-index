"""Build the Phase 1 analysis panel.

Inputs:
- data/processed/panel_with_market.csv (2018/2023 vacancy and market)
- data/processed/market_panel_forward.csv (2024-2026 market)
- data/interim/census_2025.csv
- data/interim/fiscal_2022.csv
- data/processed/accessibility_2023.csv
- data/interim/vacancy_2018.csv and vacancy_2023.csv (QA and count checks)

Output:
- data/processed/panel_v1.csv
- outputs/panel_v1_qa.md

Run:
    uv run python src/17_phase1_panel.py
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
config = importlib.import_module("00_config")

BASE = config.DATA_PROCESSED / "panel_with_market.csv"
FORWARD = config.DATA_PROCESSED / "market_panel_forward.csv"
CENSUS = config.DATA_INTERIM / "census_2025.csv"
FISCAL = config.DATA_INTERIM / "fiscal_2022.csv"
ACCESS = config.DATA_PROCESSED / "accessibility_2023.csv"
VACANCY_2018 = config.DATA_INTERIM / "vacancy_2018.csv"
VACANCY_2023 = config.DATA_INTERIM / "vacancy_2023.csv"
OUT = config.DATA_PROCESSED / "panel_v1.csv"
QA = config.OUTPUTS / "panel_v1_qa.md"

BASE_COLUMNS = [
    "region_code",
    "region_name_2023",
    "level",
    "vacant_total_2023",
    "vacant_other_2023",
    "vacant_other_dilapidated_2023",
    "total_dwellings_2023",
    "vacancy_rate_2023",
    "other_vacancy_rate_2023",
    "dilapidated_other_rate_2023",
    "vacant_total_2018",
    "vacant_other_2018",
    "vacant_other_dilapidated_2018",
    "total_dwellings_2018",
    "dilapidated_other_rate_2018",
    "dilapidated_other_rate_change_2018_2023",
    "l01_price_points_2018",
    "l01_price_points_2023",
    "l01_price_median_yen_m2_2018",
    "l01_price_median_yen_m2_2023",
    "l01_matched_sites_2023",
    "l01_matched_change_5y_pct_2023",
    "l02_matched_change_5y_pct_2023",
    "transaction_count_2018",
    "transaction_count_2023",
    "has_2018",
]

COUNT_COLUMNS = [
    "vacant_total_2023",
    "vacant_other_2023",
    "vacant_other_dilapidated_2023",
    "total_dwellings_2023",
    "vacant_total_2018",
    "vacant_other_2018",
    "vacant_other_dilapidated_2018",
    "total_dwellings_2018",
    "risk_count_2023",
    "risk_count_2018",
    "l01_price_points_2018",
    "l01_price_points_2023",
    "l01_matched_sites_2023",
    "transaction_count_2018",
    "transaction_count_2023",
    "l01_price_points_2024",
    "l01_price_points_2026",
    "l01_matched_sites_2026",
    "transaction_count_2024",
    "transaction_count_2025",
    "pop_2020",
    "pop_2025",
    "households_2020",
    "households_2025",
    "station_count",
]

OUTPUT_COLUMNS = [
    "region_code",
    "region_name_2023",
    "level",
    "prefecture_code",
    "prefecture_name",
    "in_panel",
    "has_2018",
    "change_2023_only",
    "special_ward",
    "vacant_total_2023",
    "vacant_other_2023",
    "vacant_other_dilapidated_2023",
    "total_dwellings_2023",
    "vacancy_rate_2023",
    "other_vacancy_rate_2023",
    "dilapidated_other_rate_2023",
    "vacant_total_2018",
    "vacant_other_2018",
    "vacant_other_dilapidated_2018",
    "total_dwellings_2018",
    "dilapidated_other_rate_2018",
    "dilapidated_other_rate_change_2018_2023",
    "risk_count_2023",
    "risk_rate_2023",
    "risk_flag_2023",
    "insufficient_risk",
    "risk_count_2018",
    "risk_persistence_rate_2018",
    "persistent_high_risk",
    "near_5pp",
    "near_2pp",
    "l01_price_points_2018",
    "l01_price_points_2023",
    "l01_price_median_yen_m2_2018",
    "l01_price_median_yen_m2_2023",
    "l01_matched_sites_2023",
    "l01_matched_change_5y_pct_2023",
    "l02_matched_change_5y_pct_2023",
    "transaction_count_2018",
    "transaction_count_2023",
    "market_strict_2023",
    "market_thin_2023",
    "thin_market",
    "l01_price_points_2024",
    "l01_price_points_2026",
    "l01_price_median_yen_m2_2024",
    "l01_matched_sites_2026",
    "l01_matched_change_2024_2026",
    "l02_matched_change_2024_2026",
    "transaction_count_2024",
    "transaction_count_2025",
    "transaction_change_2024_2025",
    "market_strict_forward",
    "forward_market_flag",
    "forward_transaction_flag",
    "pop_2020",
    "pop_2025",
    "households_2020",
    "households_2025",
    "pop_change_rate_5y",
    "household_change_rate_5y",
    "fiscal_strength_index",
    "fiscal_flag",
    "station_count",
    "station_density_per_100km2",
    "passengers_per_capita",
    "passenger_data_share",
]


def read_base() -> pd.DataFrame:
    panel = pd.read_csv(BASE, dtype={"region_code": str})
    if len(panel) != 1059 or panel["region_code"].duplicated().any():
        raise ValueError("Base panel must have 1,059 unique region codes")
    return panel[BASE_COLUMNS].copy()


def read_forward() -> pd.DataFrame:
    forward = pd.read_csv(FORWARD, dtype={"region_code": str})
    if set(forward["year"].unique()) != {2024, 2025, 2026}:
        raise ValueError("Forward panel must contain 2024, 2025, and 2026")

    tx = forward[forward["year"].isin([2024, 2025])].pivot(
        index="region_code", columns="year", values="transaction_count"
    )
    tx.columns = [f"transaction_count_{year}" for year in tx.columns]
    tx = tx.reset_index()

    land = forward[forward["year"].isin([2024, 2026])]
    l01 = land.pivot(
        index="region_code",
        columns="year",
        values=["l01_price_points", "l01_price_median_yen_m2"],
    )
    l01.columns = [f"{field}_{year}" for field, year in l01.columns]
    l01 = l01.reset_index()

    match = forward[forward["year"] == 2026][
        [
            "region_code",
            "l01_matched_sites",
            "l01_matched_change_2024_2026",
            "l02_matched_change_2024_2026",
        ]
    ].rename(columns={"l01_matched_sites": "l01_matched_sites_2026"})

    change = forward[forward["year"] == 2025][
        ["region_code", "transaction_change_2024_2025"]
    ]

    out = (
        tx.merge(l01, on="region_code", how="left", validate="one_to_one")
        .merge(match, on="region_code", how="left", validate="one_to_one")
        .merge(change, on="region_code", how="left", validate="one_to_one")
    )
    for column in ["transaction_count_2024", "transaction_count_2025"]:
        out[column] = out[column].fillna(0).astype(int)
    for column in [
        "l01_price_points_2024",
        "l01_price_points_2026",
        "l01_matched_sites_2026",
    ]:
        out[column] = out[column].fillna(0).astype(int)
    return out


def read_census() -> tuple[pd.DataFrame, pd.DataFrame]:
    census = pd.read_csv(CENSUS, dtype={"area_code": str})
    municipalities = census[census["level"] == "municipality"][
        [
            "area_code",
            "pop_2020",
            "pop_2025",
            "households_2020",
            "households_2025",
            "pop_change_rate_5y",
            "household_change_rate_5y",
        ]
    ].rename(columns={"area_code": "region_code"})
    prefectures = census[census["level"] == "prefecture"][
        ["area_code", "area_name"]
    ].copy()
    prefectures["prefecture_code"] = prefectures["area_code"].str[:2]
    prefectures = prefectures[["prefecture_code", "area_name"]].rename(
        columns={"area_name": "prefecture_name"}
    )
    return municipalities, prefectures


def read_fiscal() -> pd.DataFrame:
    fiscal = pd.read_csv(FISCAL, dtype={"area_code": str})
    return fiscal[["area_code", "fiscal_strength_index"]].rename(
        columns={"area_code": "region_code"}
    )


def read_accessibility() -> pd.DataFrame:
    access = pd.read_csv(ACCESS, dtype={"unit_code": str})
    return access[
        [
            "unit_code",
            "station_count",
            "station_density_per_100km2",
            "passengers_per_capita",
            "passenger_data_share",
        ]
    ].rename(columns={"unit_code": "region_code"})


def build_panel() -> pd.DataFrame:
    panel = read_base()
    panel["prefecture_code"] = panel["region_code"].str[:2]
    census, prefectures = read_census()
    panel = panel.merge(prefectures, on="prefecture_code", how="left", validate="many_to_one")

    panel = panel.merge(read_forward(), on="region_code", how="left", validate="one_to_one")
    panel = panel.merge(census, on="region_code", how="left", validate="one_to_one")
    panel = panel.merge(read_fiscal(), on="region_code", how="left", validate="one_to_one")
    panel = panel.merge(
        read_accessibility(), on="region_code", how="left", validate="one_to_one"
    )

    panel["in_panel"] = True
    panel["special_ward"] = panel["level"].eq("special_ward")
    panel["change_2023_only"] = ~panel["has_2018"].fillna(False).astype(bool)

    panel["risk_count_2023"] = panel["vacant_other_dilapidated_2023"]
    panel["risk_flag_2023"] = panel["risk_count_2023"].ge(20)
    panel["insufficient_risk"] = ~panel["risk_flag_2023"]
    panel["risk_rate_2023"] = panel["dilapidated_other_rate_2023"].where(
        panel["risk_flag_2023"]
    )
    panel["risk_count_2018"] = panel["vacant_other_dilapidated_2018"]
    panel["risk_persistence_rate_2018"] = panel[
        "dilapidated_other_rate_2018"
    ].where(panel["risk_count_2018"].ge(20) & panel["risk_flag_2023"])
    panel["persistent_high_risk"] = (
        panel["risk_flag_2023"]
        & panel["risk_count_2018"].ge(20)
        & panel["risk_rate_2023"].ge(5)
        & panel["risk_persistence_rate_2018"].ge(5)
    )
    panel["persistent_high_risk"] = panel["persistent_high_risk"].fillna(False)

    panel["near_5pp"] = (panel["risk_rate_2023"] - 5).abs().le(0.5)
    panel["near_2pp"] = (panel["risk_rate_2023"] - 2).abs().le(0.5)

    for column in [
        "l01_price_points_2018",
        "l01_price_points_2023",
        "l01_matched_sites_2023",
        "transaction_count_2018",
        "transaction_count_2023",
    ]:
        panel[column] = panel[column].fillna(0).astype(int)

    panel["market_strict_2023"] = (
        panel["l01_price_points_2018"].ge(5)
        & panel["l01_price_points_2023"].ge(5)
        & panel["l01_matched_sites_2023"].ge(3)
        & panel["transaction_count_2023"].ge(10)
    )
    panel["market_thin_2023"] = ~panel["market_strict_2023"]
    panel["thin_market"] = panel["market_thin_2023"]

    panel["market_strict_forward"] = (
        panel["l01_price_points_2024"].ge(5)
        & panel["l01_price_points_2026"].ge(5)
        & panel["l01_matched_sites_2026"].ge(3)
        & panel["transaction_count_2023"].ge(10)
    )
    panel["forward_market_flag"] = (
        panel["market_strict_forward"] & panel["risk_flag_2023"]
    )
    panel["forward_transaction_flag"] = (
        panel["market_strict_forward"]
        & panel["risk_flag_2023"]
        & panel["transaction_count_2024"].gt(0)
        & panel["transaction_count_2025"].gt(0)
    )

    panel["fiscal_flag"] = panel["fiscal_strength_index"].notna()

    for column in COUNT_COLUMNS:
        panel[column] = panel[column].astype("Int64")

    if len(panel) != 1059 or panel["region_code"].duplicated().any():
        raise ValueError("Panel must have 1,059 unique region codes")
    return panel[OUTPUT_COLUMNS].copy()


def write_qa(panel: pd.DataFrame) -> None:
    levels = panel.groupby("level").size().sort_values(ascending=False)
    missing = (
        panel.isna()
        .sum()
        .loc[lambda counts: counts > 0]
        .sort_values(ascending=False)
    )
    rates = panel["risk_rate_2023"].describe()
    persistence = panel["risk_persistence_rate_2018"].describe()

    lines = [
        "# Panel v1 QA",
        "",
        "Generated by `src/17_phase1_panel.py`.",
        "",
        "## Identity",
        "",
        f"- Rows: {len(panel):,}",
        f"- Unique region codes: {panel['region_code'].nunique():,}",
        f"- Duplicate region codes: {int(panel['region_code'].duplicated().sum()):,}",
        f"- Prefectures: {panel['prefecture_code'].nunique():,}",
        "",
        "### Level",
        "",
        "| Level | Units |",
        "|---|---:|",
        *[f"| {level} | {count:,} |" for level, count in levels.items()],
        "",
        "## Coverage",
        "",
        "| Field | Non-null | Missing |",
        "|---|---:|---:|",
        f"| `risk_rate_2023` | {int(panel['risk_rate_2023'].notna().sum()):,} | {int(panel['risk_rate_2023'].isna().sum()):,} |",
        f"| `risk_persistence_rate_2018` | {int(panel['risk_persistence_rate_2018'].notna().sum()):,} | {int(panel['risk_persistence_rate_2018'].isna().sum()):,} |",
        f"| `fiscal_strength_index` | {int(panel['fiscal_strength_index'].notna().sum()):,} | {int(panel['fiscal_strength_index'].isna().sum()):,} |",
        f"| `passengers_per_capita` | {int(panel['passengers_per_capita'].notna().sum()):,} | {int(panel['passengers_per_capita'].isna().sum()):,} |",
        "",
        "## Market counts",
        "",
        "| Field | Positive | Zero |",
        "|---|---:|---:|",
        f"| `l01_price_points_2024` | {int(panel['l01_price_points_2024'].gt(0).sum()):,} | {int(panel['l01_price_points_2024'].eq(0).sum()):,} |",
        f"| `l01_price_points_2026` | {int(panel['l01_price_points_2026'].gt(0).sum()):,} | {int(panel['l01_price_points_2026'].eq(0).sum()):,} |",
        f"| `transaction_count_2024` | {int(panel['transaction_count_2024'].gt(0).sum()):,} | {int(panel['transaction_count_2024'].eq(0).sum()):,} |",
        f"| `transaction_count_2025` | {int(panel['transaction_count_2025'].gt(0).sum()):,} | {int(panel['transaction_count_2025'].eq(0).sum()):,} |",
        "",
        "## Counts",
        "",
        "| Flag | True | False |",
        "|---|---:|---:|",
        f"| `risk_flag_2023` | {int(panel['risk_flag_2023'].sum()):,} | {int((~panel['risk_flag_2023']).sum()):,} |",
        f"| `insufficient_risk` | {int(panel['insufficient_risk'].sum()):,} | {int((~panel['insufficient_risk']).sum()):,} |",
        f"| `persistent_high_risk` | {int(panel['persistent_high_risk'].sum()):,} | {int((~panel['persistent_high_risk']).sum()):,} |",
        f"| `market_strict_2023` | {int(panel['market_strict_2023'].sum()):,} | {int((~panel['market_strict_2023']).sum()):,} |",
        f"| `market_thin_2023` | {int(panel['market_thin_2023'].sum()):,} | {int((~panel['market_thin_2023']).sum()):,} |",
        f"| `market_strict_forward` | {int(panel['market_strict_forward'].sum()):,} | {int((~panel['market_strict_forward']).sum()):,} |",
        f"| `forward_market_flag` | {int(panel['forward_market_flag'].sum()):,} | {int((~panel['forward_market_flag']).sum()):,} |",
        f"| `forward_transaction_flag` | {int(panel['forward_transaction_flag'].sum()):,} | {int((~panel['forward_transaction_flag']).sum()):,} |",
        f"| `special_ward` | {int(panel['special_ward'].sum()):,} | {int((~panel['special_ward']).sum()):,} |",
        f"| `fiscal_flag` | {int(panel['fiscal_flag'].sum()):,} | {int((~panel['fiscal_flag']).sum()):,} |",
        f"| `change_2023_only` | {int(panel['change_2023_only'].sum()):,} | {int((~panel['change_2023_only']).sum()):,} |",
        f"| `near_5pp` | {int(panel['near_5pp'].sum()):,} | {int((~panel['near_5pp']).sum()):,} |",
        f"| `near_2pp` | {int(panel['near_2pp'].sum()):,} | {int((~panel['near_2pp']).sum()):,} |",
        "",
        "## Sample flow",
        "",
        f"- 1,059 panel units",
        f"- {int(panel['risk_flag_2023'].sum()):,} units with a reportable 2023 risk rate",
        f"- {int(panel['market_strict_2023'].sum()):,} strict 2023 market units",
        f"- {int(panel['forward_market_flag'].sum()):,} H3b price sample units",
        f"- {int(panel['forward_transaction_flag'].sum()):,} H3b transaction sample units",
        "",
        "## Risk distribution",
        "",
        f"- 2023 reportable rate mean: {rates['mean']:.2f}%",
        f"- 2023 reportable rate median: {rates['50%']:.2f}%",
        f"- 2023 reportable rate range: {rates['min']:.2f}% to {rates['max']:.2f}%",
        f"- 2018 persistence rate mean: {persistence['mean']:.2f}%",
        f"- 2018 persistence rate median: {persistence['50%']:.2f}%",
        "",
        "## Missingness",
        "",
        "| Field | Missing |",
        "|---|---:|",
        *[f"| `{field}` | {int(count):,} |" for field, count in missing.items()],
        "",
        "## Notes",
        "",
        "- No values are imputed for the 682 municipalities outside the survey, the 29 towns dropped after 2018, or the 23 special wards without municipal fiscal strength.",
        "- `pop_2015` is not included. H3a uses `pop_2020` as the pre-registered fallback control.",
        "- `age65_share_2025` is not included. The 2025 age table was not verified for this sprint; age context is dropped from v1.",
        "- `risk_flag_2023` means the 2023 risk rate is reportable with at least 20 dilapidated other-vacant dwellings.",
        "- `market_thin_2023` and `thin_market` are the same 2023 strict-market flag in v1.",
        "",
    ]
    QA.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    panel = build_panel()
    panel.to_csv(OUT, index=False, encoding="utf-8")
    write_qa(panel)
    print(f"Wrote {OUT} ({len(panel):,} rows)")
    print(f"Wrote {QA}")


if __name__ == "__main__":
    main()
