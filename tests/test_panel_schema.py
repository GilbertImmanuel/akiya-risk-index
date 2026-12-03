from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = {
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
    "risk_count_2023",
    "risk_rate_2023",
    "risk_flag_2023",
    "insufficient_risk",
    "risk_count_2018",
    "risk_persistence_rate_2018",
    "persistent_high_risk",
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
    "near_5pp",
    "near_2pp",
}


def test_panel_schema_and_counts() -> None:
    panel = pd.read_csv(
        ROOT / "data" / "processed" / "panel_v1.csv",
        dtype={"region_code": str, "prefecture_code": str},
    )

    assert len(panel) == 1059
    assert panel["region_code"].nunique() == 1059
    assert panel["region_code"].duplicated().sum() == 0
    assert panel["prefecture_name"].notna().all()
    assert panel["prefecture_code"].str.len().eq(2).all()
    assert REQUIRED.issubset(panel.columns)

    assert panel["in_panel"].sum() == 1059
    assert panel["special_ward"].sum() == 23
    assert panel["change_2023_only"].sum() == 2
    assert panel["fiscal_flag"].sum() == 1036

    assert panel["risk_flag_2023"].sum() == 1046
    assert panel["insufficient_risk"].sum() == 13
    assert panel["risk_rate_2023"].isna().sum() == 13
    assert panel["risk_persistence_rate_2018"].notna().sum() == 1040
    assert panel["persistent_high_risk"].sum() == 34

    assert panel["market_strict_2023"].sum() == 662
    assert panel["market_thin_2023"].sum() == 397
    assert panel["thin_market"].sum() == 397

    assert panel["market_strict_forward"].sum() == 665
    assert panel["forward_market_flag"].sum() == 659
    assert panel["forward_transaction_flag"].sum() == 659

    assert panel["near_5pp"].sum() == 32
    assert panel["near_2pp"].sum() == 238
