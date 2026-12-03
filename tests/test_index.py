from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_index_schema_and_counts() -> None:
    index = pd.read_csv(
        ROOT / "data" / "processed" / "index_v1.csv",
        dtype={"region_code": str, "prefecture_code": str},
    )

    assert len(index) == 1059
    assert index["region_code"].nunique() == 1059
    assert index["region_code"].duplicated().sum() == 0
    assert index["risk_tier"].notna().all()

    assert index["risk_tier"].value_counts().to_dict() == {
        "high": 106,
        "mid": 306,
        "low": 647,
    }
    assert index["high_risk_level_2023"].sum() == 67
    assert index["high_risk_trend_2023"].sum() == 106
    assert index["h3a_sample"].sum() == 663
    assert index["forward_market_flag"].sum() == 659
    assert index["forward_transaction_flag"].sum() == 659

    assert index["price_tier_2018_2023"].value_counts().to_dict() == {
        "falling": 311,
        "flat": 114,
        "rising": 232,
        "not_measured": 402,
    }
    assert index["price_tier_2024_2026"].value_counts().to_dict() == {
        "falling": 119,
        "flat": 216,
        "rising": 324,
        "not_measured": 400,
    }

    columns = [column.lower() for column in index.columns]
    assert not any("composite" in column for column in columns)
    assert not any("activation_score" in column for column in columns)
    assert not any("capacity_score" in column for column in columns)


def test_partition_counts() -> None:
    partition = pd.read_csv(ROOT / "outputs" / "market_partition.csv")

    assert len(partition) == 24
    assert set(partition["window"]) == {"2018_2023", "2024_2026"}
    for window in ["2018_2023", "2024_2026"]:
        assert partition.loc[partition["window"] == window, "count"].sum() == 1059

    first = partition[partition["window"] == "2018_2023"].pivot(
        index="risk_tier", columns="outcome_tier", values="count"
    )
    assert first.loc[["high", "mid", "low"], ["falling", "flat", "rising", "not_measured"]].to_numpy().tolist() == [
        [23, 6, 1, 76],
        [114, 21, 16, 155],
        [174, 87, 215, 171],
    ]

    second = partition[partition["window"] == "2024_2026"].pivot(
        index="risk_tier", columns="outcome_tier", values="count"
    )
    assert second.loc[["high", "mid", "low"], ["falling", "flat", "rising", "not_measured"]].to_numpy().tolist() == [
        [14, 8, 5, 79],
        [69, 56, 26, 155],
        [36, 152, 293, 166],
    ]
