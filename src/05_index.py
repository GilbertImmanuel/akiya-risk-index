"""Build the Phase 1 index and the market partition table.

Input:
- data/processed/panel_v1.csv

Outputs:
- data/processed/index_v1.csv
- outputs/market_partition.csv

The index has no composite score. It carries the risk tier, the high-risk
flags, the two price-change tiers, the analysis samples, and descriptive
context.

Run:
    uv run python src/05_index.py
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
config = importlib.import_module("00_config")

PANEL = config.DATA_PROCESSED / "panel_v1.csv"
OUT = config.DATA_PROCESSED / "index_v1.csv"
PARTITION = config.OUTPUTS / "market_partition.csv"

INDEX_COLUMNS = [
    "region_code",
    "region_name_2023",
    "level",
    "prefecture_code",
    "prefecture_name",
    "risk_count_2023",
    "risk_rate_2023",
    "risk_flag_2023",
    "insufficient_risk",
    "risk_count_2018",
    "risk_persistence_rate_2018",
    "persistent_high_risk",
    "dilapidated_other_rate_change_2018_2023",
    "high_risk_level_2023",
    "high_risk_trend_2023",
    "risk_tier",
    "market_strict_2023",
    "market_thin_2023",
    "l01_matched_change_5y_pct_2023",
    "l02_matched_change_5y_pct_2023",
    "market_strict_forward",
    "forward_market_flag",
    "forward_transaction_flag",
    "l01_matched_change_2024_2026",
    "transaction_change_2024_2025",
    "price_tier_2018_2023",
    "price_tier_2024_2026",
    "h3a_sample",
    "pop_2020",
    "pop_2025",
    "pop_change_rate_5y",
    "household_change_rate_5y",
    "fiscal_strength_index",
    "fiscal_flag",
    "station_density_per_100km2",
    "passengers_per_capita",
    "passenger_data_share",
]

OUTCOME_ORDER = ["falling", "flat", "rising", "not_measured"]
RISK_ORDER = ["high", "mid", "low"]


def price_tier(change: pd.Series, measured: pd.Series) -> pd.Series:
    tier = pd.Series("not_measured", index=change.index, dtype="object")
    tier[measured & change.lt(-1)] = "falling"
    tier[measured & change.between(-1, 1)] = "flat"
    tier[measured & change.gt(1)] = "rising"
    return tier


def build_index(panel: pd.DataFrame) -> pd.DataFrame:
    panel = panel.copy()
    panel["high_risk_level_2023"] = (
        panel["risk_flag_2023"] & panel["risk_rate_2023"].ge(5)
    )
    panel["high_risk_trend_2023"] = panel["risk_flag_2023"] & (
        panel["risk_rate_2023"].ge(5)
        | (
            panel["risk_rate_2023"].ge(3)
            & panel["dilapidated_other_rate_change_2018_2023"].ge(1)
        )
    )

    panel["risk_tier"] = "low"
    panel.loc[panel["risk_rate_2023"].ge(2), "risk_tier"] = "mid"
    panel.loc[panel["high_risk_trend_2023"], "risk_tier"] = "high"

    measured_2018 = panel["market_strict_2023"] & panel["risk_flag_2023"]
    measured_2024 = panel["forward_market_flag"]
    panel["price_tier_2018_2023"] = price_tier(
        panel["l01_matched_change_5y_pct_2023"], measured_2018
    )
    panel["price_tier_2024_2026"] = price_tier(
        panel["l01_matched_change_2024_2026"], measured_2024
    )

    panel["h3a_sample"] = (
        panel["l01_price_points_2018"].ge(5)
        & panel["transaction_count_2018"].ge(10)
        & panel["risk_count_2018"].fillna(0).ge(20)
    )

    if len(panel) != 1059 or panel["region_code"].duplicated().any():
        raise ValueError("Index must have 1,059 unique region codes")
    return panel[INDEX_COLUMNS].copy()


def partition_for_window(
    panel: pd.DataFrame, outcome_column: str, window: str
) -> pd.DataFrame:
    index = pd.MultiIndex.from_product(
        [RISK_ORDER, OUTCOME_ORDER], names=["risk_tier", "outcome_tier"]
    )
    counts = (
        panel.groupby(["risk_tier", outcome_column])
        .size()
        .reindex(index, fill_value=0)
        .rename("count")
        .reset_index()
    )
    counts.insert(0, "window", window)
    return counts


def build_partition(panel: pd.DataFrame) -> pd.DataFrame:
    first = partition_for_window(panel, "price_tier_2018_2023", "2018_2023")
    second = partition_for_window(panel, "price_tier_2024_2026", "2024_2026")
    return pd.concat([first, second], ignore_index=True)


def main() -> None:
    if not PANEL.exists():
        raise SystemExit(f"Missing {PANEL}; run src/17_phase1_panel.py first")

    panel = pd.read_csv(PANEL, dtype={"region_code": str, "prefecture_code": str})
    index = build_index(panel)
    index.to_csv(OUT, index=False, encoding="utf-8")

    partition_table = build_partition(index)
    partition_table.to_csv(PARTITION, index=False, encoding="utf-8")

    print(f"Wrote {OUT} ({len(index):,} rows)")
    print(f"Wrote {PARTITION} ({len(partition_table):,} rows)")
    print(index["risk_tier"].value_counts().sort_index().to_string())


if __name__ == "__main__":
    main()
