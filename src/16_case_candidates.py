"""Build the Stage E case-study candidate table.

The table covers all 1,741 municipalities, not only the 1,059-unit panel. That
keeps the 682 missing towns and villages visible for the coverage-gap cases.

Run:
    uv run python src/16_case_candidates.py
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyogrio

sys.path.insert(0, str(Path(__file__).resolve().parent))
config = importlib.import_module("00_config")

N03 = config.DATA_INTERIM / "ksj" / "n03" / "N03-23_230101.shp"
PANEL = config.DATA_PROCESSED / "panel_with_market.csv"
ACCESSIBILITY = config.DATA_PROCESSED / "accessibility_2023.csv"
CENSUS = config.DATA_INTERIM / "census_2025.csv"
FISCAL = config.DATA_INTERIM / "fiscal_2022.csv"
WARD_MAP = config.DATA_INTERIM / "ward_to_city_2023.csv"
AKIYA_PREFECTURE = config.DATA_PROCESSED / "akiya_bank_prefecture.csv"
OUT = config.DATA_PROCESSED / "case_candidates.csv"

PANEL_COLUMNS = [
    "unit_code",
    "panel_name",
    "panel_level",
    "vacancy_rate_2023",
    "dilapidated_other_rate_2023",
    "dilapidated_other_rate_change_2018_2023",
    "l01_matched_change_5y_pct_2023",
    "transaction_liquidity_per_1000_dwellings_2023",
    "market_thin_2023",
]


def build_universe() -> pd.DataFrame:
    if not N03.exists():
        raise FileNotFoundError(f"Missing {N03}; run src/08_download_ksj.py N03")

    n03 = pyogrio.read_dataframe(
        N03,
        columns=["N03_001", "N03_003", "N03_004", "N03_007"],
        read_geometry=False,
        encoding="cp932",
    )
    n03["code"] = n03["N03_007"].astype(str).str.zfill(5)
    n03 = n03[n03["N03_004"] != "所属未定地"].copy()

    wards = pd.read_csv(WARD_MAP, dtype=str, encoding="utf-8-sig")
    ward_map = dict(zip(wards["ward_code"], wards["city_code"], strict=True))
    designated = set(wards["city_code"])

    n03["unit_code"] = n03["code"].map(ward_map).fillna(n03["code"])
    n03["unit_name"] = np.where(n03["code"].isin(ward_map), n03["N03_003"], n03["N03_004"])
    n03 = n03[n03["unit_code"] != "13100"].copy()
    # 801-808 are boundary land, remote islands, and other non-municipal units.
    n03 = n03[n03["unit_code"].str[-3:].astype(int) < 801].copy()
    # The Northern Territories are outside the 2023 survey universe.
    n03 = n03[~n03["unit_code"].isin({"01695", "01696", "01697", "01698", "01699", "01700"})].copy()

    universe = (
        n03.groupby("unit_code", as_index=False)
        .agg(unit_name=("unit_name", "first"), prefecture_name=("N03_001", "first"))
    )
    universe["unit_name"] = universe["unit_name"].str.strip()
    universe["prefecture_name"] = universe["prefecture_name"].str.strip()
    universe["level"] = np.where(
        universe["unit_code"].isin(designated),
        "designated_city",
        np.where(universe["unit_name"].str.endswith("市"), "city", "town_village"),
    )
    special = universe["unit_name"].str.endswith("区") & ~universe["unit_code"].isin(designated)
    universe.loc[special, "level"] = "special_ward"

    if len(universe) != 1741:
        raise ValueError(f"Expected 1,741 municipal units, found {len(universe)}")
    return universe


def main() -> None:
    universe = build_universe()
    panel = pd.read_csv(PANEL, dtype={"region_code": str}).rename(
        columns={
            "region_code": "unit_code",
            "region_name_2023": "panel_name",
            "level": "panel_level",
        }
    )
    panel = panel[PANEL_COLUMNS]

    census = pd.read_csv(CENSUS, dtype={"area_code": str}).rename(
        columns={"area_code": "unit_code"}
    )
    prefectures = census[census["level"] == "prefecture"]
    prefecture_codes = dict(
        zip(prefectures["area_name"], prefectures["unit_code"].str[:2], strict=True)
    )
    census_columns = [
        "unit_code",
        "pop_2025",
        "pop_change_rate_5y",
        "households_2025",
        "household_change_rate_5y",
        "area_km2",
    ]
    fiscal = pd.read_csv(FISCAL, dtype={"area_code": str}).rename(
        columns={"area_code": "unit_code"}
    )[["unit_code", "fiscal_strength_index"]]
    accessibility = pd.read_csv(ACCESSIBILITY, dtype={"unit_code": str})[
        ["unit_code", "station_density_per_100km2"]
    ]
    akiya = pd.read_csv(AKIYA_PREFECTURE, dtype={"prefecture_code": str})[
        ["prefecture_code", "participation_rate_pct"]
    ].rename(columns={"participation_rate_pct": "akiya_prefecture_rate"})

    out = universe.copy()
    out["prefecture_code"] = out["prefecture_name"].map(prefecture_codes)
    out = out.merge(census[census_columns], on="unit_code", how="left")
    out = out.merge(fiscal, on="unit_code", how="left")
    out = out.merge(accessibility, on="unit_code", how="left")
    out = out.merge(panel, on="unit_code", how="left")
    out["unit_name"] = out["panel_name"].fillna(out["unit_name"])
    out["level"] = out["panel_level"].fillna(out["level"])
    out = out.drop(columns=["panel_name", "panel_level"])
    out["in_panel"] = out["unit_code"].isin(set(panel["unit_code"]))
    out = out.merge(akiya, on="prefecture_code", how="left")
    out["akiya_municipal_status"] = "unknown"

    out["risk_high"] = (
        out["dilapidated_other_rate_2023"].ge(5)
        | out["dilapidated_other_rate_change_2018_2023"].ge(1)
    ).fillna(False).astype(bool)
    out["risk_very_high"] = out["dilapidated_other_rate_2023"].ge(7).fillna(False).astype(bool)
    out["rapid_change"] = (
        out["dilapidated_other_rate_change_2018_2023"].ge(1).fillna(False).astype(bool)
    )
    out["composition"] = (
        out["vacancy_rate_2023"].ge(20) & out["dilapidated_other_rate_2023"].lt(2)
    ).fillna(False).astype(bool)

    activation_score = (
        out["station_density_per_100km2"].ge(3).astype(int)
        + out["pop_change_rate_5y"].ge(0).astype(int)
        + out["l01_matched_change_5y_pct_2023"].ge(0).astype(int)
        + out["transaction_liquidity_per_1000_dwellings_2023"].ge(3).astype(int)
    )
    out["activation_strong"] = activation_score >= 2
    out["capacity_weak"] = out["fiscal_strength_index"].lt(0.5).fillna(False).astype(bool)
    out["capacity_strong"] = out["fiscal_strength_index"].ge(0.7).fillna(False).astype(bool)

    conditions = [
        ~out["in_panel"],
        out["composition"],
        out["risk_high"] & out["activation_strong"],
        out["rapid_change"],
        out["risk_high"] & out["capacity_weak"],
        out["risk_high"] & out["capacity_strong"],
    ]
    choices = [
        "F_coverage_gap",
        "C_composition",
        "B_market_lag",
        "D_rapid_change",
        "A_high_risk_weak_capacity",
        "E_active_response",
    ]
    out["archetype_hint"] = np.select(conditions, choices, default="other")
    out["data_note"] = np.where(out["in_panel"], "1,059 panel", "682 missing towns/villages")

    out = out.sort_values(["prefecture_code", "unit_code"]).reset_index(drop=True)
    out.to_csv(OUT, index=False, encoding="utf-8")

    print(f"Wrote {OUT} ({len(out):,} units)")
    print(f"In panel: {int(out['in_panel'].sum()):,}; missing: {int((~out['in_panel']).sum()):,}")
    print("\nArchetype hints:")
    print(out["archetype_hint"].value_counts().to_string())

    def show(label: str, frame: pd.DataFrame, columns: list[str], n: int = 6) -> None:
        print(f"\n{label}")
        print(frame[columns].head(n).to_string(index=False))

    base = ["unit_code", "unit_name", "prefecture_name", "level", "archetype_hint"]
    show(
        "Highest dilapidated rates",
        out[out["risk_very_high"]].sort_values("dilapidated_other_rate_2023", ascending=False),
        base
        + [
            "dilapidated_other_rate_2023",
            "dilapidated_other_rate_change_2018_2023",
            "fiscal_strength_index",
        ],
    )
    show(
        "Rapid deterioration",
        out[out["rapid_change"]].sort_values(
            "dilapidated_other_rate_change_2018_2023", ascending=False
        ),
        base
        + [
            "dilapidated_other_rate_2023",
            "dilapidated_other_rate_change_2018_2023",
            "fiscal_strength_index",
        ],
    )
    show(
        "High total vacancy, low dilapidated",
        out[out["composition"]].sort_values("vacancy_rate_2023", ascending=False),
        base
        + [
            "vacancy_rate_2023",
            "dilapidated_other_rate_2023",
            "l01_matched_change_5y_pct_2023",
        ],
    )
    show(
        "High risk, stronger market",
        out[out["archetype_hint"] == "B_market_lag"].sort_values(
            "dilapidated_other_rate_2023", ascending=False
        ),
        base
        + [
            "dilapidated_other_rate_2023",
            "station_density_per_100km2",
            "l01_matched_change_5y_pct_2023",
            "fiscal_strength_index",
        ],
    )
    missing = out[~out["in_panel"]].sort_values(["pop_change_rate_5y", "fiscal_strength_index"])
    show(
        "Missing towns/villages with population loss",
        missing,
        [
            "unit_code",
            "unit_name",
            "prefecture_name",
            "pop_2025",
            "pop_change_rate_5y",
            "fiscal_strength_index",
        ],
        n=10,
    )


if __name__ == "__main__":
    main()
