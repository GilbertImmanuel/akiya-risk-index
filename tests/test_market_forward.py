from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_forward_panel_schema() -> None:
    panel = pd.read_csv(
        ROOT / "data" / "processed" / "market_panel_forward.csv",
        dtype={"region_code": str},
    )

    assert len(panel) == 3177
    assert panel[["region_code", "year"]].duplicated().sum() == 0
    assert set(panel["year"]) == {2024, 2025, 2026}
    assert panel.groupby("year").size().eq(1059).all()

    y2024 = panel[panel["year"] == 2024]
    y2025 = panel[panel["year"] == 2025]
    y2026 = panel[panel["year"] == 2026]

    assert y2024["l01_price_points"].gt(0).sum() == 1048
    assert y2026["l01_price_points"].gt(0).sum() == 1048
    assert y2024["l02_price_points"].gt(0).sum() == 1058
    assert y2026["l02_price_points"].gt(0).sum() == 1058
    assert y2024["transaction_count"].gt(0).sum() == 1058
    assert y2025["transaction_count"].gt(0).sum() == 1058
    assert y2026["l01_matched_sites"].ge(3).sum() == 897
    assert y2025["transaction_change_2024_2025"].notna().sum() == 1058
    assert y2026["l01_matched_change_2024_2026"].notna().sum() == 1048
