import gzip
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs" / "data"


def test_map_data_contract() -> None:
    geo = json.loads((DATA / "municipalities.geojson").read_text(encoding="utf-8"))
    panel = json.loads((DATA / "panel.json").read_text(encoding="utf-8"))
    payload = json.loads((DATA / "index.json").read_text(encoding="utf-8"))
    meta = json.loads((DATA / "meta.json").read_text(encoding="utf-8"))

    assert len(geo["features"]) == 1059
    first_props = geo["features"][0]["properties"]
    assert "code" in first_props
    assert "class_dilapidated" in first_props
    assert "dilapidated" not in first_props
    assert "market_change" not in first_props
    assert all(0 <= feature["properties"]["class_dilapidated"] <= 6 for feature in geo["features"])

    assert len(panel) == 1059
    assert set(panel[0]) >= {
        "code",
        "dilapidated",
        "vacancy",
        "dilapidated_change",
        "population_change",
        "fiscal",
        "station_density",
    }
    assert "market_change" not in panel[0]

    header, *rows = payload
    assert header == [
        "region_code",
        "risk_rate_2023",
        "risk_count_2023",
        "risk_flag_2023",
        "risk_class",
        "persistent_high_risk",
        "market_strict_2023",
        "market_thin_2023",
        "l01_change_2023",
        "market_class_2023",
        "forward_l01_change",
        "forward_transaction_change",
        "forward_flag",
        "fiscal_strength",
        "fiscal_flag",
        "station_density",
        "passengers_per_capita",
    ]
    assert len(rows) == 1059
    assert all(len(row) == 17 for row in rows)
    assert len({row[0] for row in rows}) == 1059

    idx = {key: index for index, key in enumerate(header)}
    assert sum(row[idx["risk_flag_2023"]] for row in rows) == 1046
    assert sum(1 for row in rows if row[idx["risk_class"]] > 0) == 1046
    assert sum(1 for row in rows if row[idx["risk_flag_2023"]] == 0) == 13
    assert sum(row[idx["market_thin_2023"]] for row in rows) == 397
    assert sum(1 for row in rows if row[idx["market_class_2023"]] > 0) == 657
    assert sum(
        1
        for row in rows
        if row[idx["market_strict_2023"]] == 1 and row[idx["risk_flag_2023"]] == 0
    ) == 5
    assert sum(row[idx["fiscal_flag"]] for row in rows) == 1036
    assert sum(row[idx["persistent_high_risk"]] for row in rows) == 34
    assert all(0 <= row[idx["risk_class"]] <= 6 for row in rows)
    assert all(0 <= row[idx["market_class_2023"]] <= 6 for row in rows)

    for row in rows:
        risk_value = row[idx["risk_rate_2023"]]
        if risk_value is not None:
            expected = int(np.digitize(risk_value, [1, 2, 3, 5, 7], right=False) + 1)
            assert expected == row[idx["risk_class"]]
        market_value = row[idx["l01_change_2023"]]
        if market_value is not None:
            expected = int(
                np.digitize(market_value, [-10, -5, 0, 5, 10], right=False) + 1
            )
            assert expected == row[idx["market_class_2023"]]

    panel_by_code = {record["code"]: record for record in panel}
    for feature in geo["features"]:
        record = panel_by_code[feature["properties"]["code"]]
        value = record["dilapidated"]
        if value is not None:
            expected = int(np.digitize(value, [1, 2, 3, 5, 7], right=False) + 1)
            assert expected == feature["properties"]["class_dilapidated"]

    map_js = (ROOT / "docs" / "map.js").read_text(encoding="utf-8")
    assert "record.market_thin_2023 === 1" in map_js
    assert "record.market_strict_2023 === 1 && record.risk_flag_2023 === 0" in map_js
    assert "url(#thin-market)" in map_js
    assert "url(#insufficient-evidence)" in map_js

    assert meta["unit_count"] == 1059
    assert set(meta["metrics"]) == {
        "dilapidated",
        "vacancy",
        "dilapidated_change",
        "population_change",
        "fiscal",
        "station_density",
        "market_change",
    }
    assert set(meta["hatches"]) == {"thin_market", "insufficient_evidence"}
    coverage = meta["coverage"]
    assert coverage["missing_towns_villages"] == 682
    assert coverage["thin_market"] == 397
    assert coverage["insufficient_risk"] == 13
    assert coverage["strict_low_count"] == 5
    assert coverage["market_measured"] == 657
    assert coverage["fiscal_no_data"] == 23
    assert coverage["change_no_data"] == 2
    assert coverage["zero_station"] == 126


def test_payload_budget() -> None:
    raw = gzip_size = 0
    for name in ["municipalities.geojson", "panel.json", "index.json", "meta.json"]:
        data = (DATA / name).read_bytes()
        raw += len(data)
        gzip_size += len(gzip.compress(data, mtime=0))
    assert raw <= 1_800_000
    assert gzip_size <= 350_000
