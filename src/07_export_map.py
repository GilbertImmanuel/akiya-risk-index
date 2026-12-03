"""Export the public map data for the Quarto site.

Inputs:
- data/processed/panel_v1.csv
- data/processed/index_v1.csv
- docs/data/municipalities.geojson (committed geometry)
- docs/data/panel.json (committed coordinates and map records)

Outputs:
- docs/data/municipalities.geojson (class fields updated)
- docs/data/panel.json (six existing indicators)
- docs/data/index.json (compact 17-field array)
- docs/data/meta.json (modes, classes, hatches, coverage)

Run:
    uv run python src/07_export_map.py
"""

from __future__ import annotations

import gzip
import importlib
import json
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
config = importlib.import_module("00_config")

PANEL = config.DATA_PROCESSED / "panel_v1.csv"
INDEX = config.DATA_PROCESSED / "index_v1.csv"
GEOJSON = config.DOCS_DATA / "municipalities.geojson"
OUT_GEOJSON = GEOJSON
OUT_PANEL = config.DOCS_DATA / "panel.json"
OUT_INDEX = config.DOCS_DATA / "index.json"
OUT_META = config.DOCS_DATA / "meta.json"

RAW_BUDGET = 1_800_000
GZIP_BUDGET = 350_000

LEVEL_LABELS = {
    "city": "City",
    "designated_city": "Designated city",
    "special_ward": "Special ward",
    "town_village": "Town or village",
}

METRICS = [
    {
        "key": "dilapidated",
        "field": "risk_rate_2023",
        "class_field": "class_dilapidated",
        "label": "Dilapidated other-vacancy rate",
        "short_label": "Dilapidated vacancy",
        "definition": "Dwellings classified as dilapidated other vacant as a share of all dwellings in 2023. Rates are shown only when the unit has at least 20 dilapidated other-vacant dwellings.",
        "unit": "%",
        "format": "percent",
        "breaks": [1, 2, 3, 5, 7],
        "labels": ["<1%", "1-2%", "2-3%", "3-5%", "5-7%", "≥7%"],
        "colors": ["#F2E6E2", "#E3B9B0", "#D18778", "#B95645", "#8C2F25", "#651C16"],
        "no_data": "#B9C2C8",
        "direction": "higher_worse",
        "source": "2023 Housing and Land Survey, tables 34-2 and 1-2-1",
        "note": "13 units have fewer than 20 dilapidated dwellings and are hatched as insufficient evidence.",
    },
    {
        "key": "vacancy",
        "field": "vacancy_rate_2023",
        "class_field": "class_vacancy",
        "label": "Total vacancy rate",
        "short_label": "Total vacancy",
        "definition": "All vacant dwellings as a share of all dwellings in 2023.",
        "unit": "%",
        "format": "percent",
        "breaks": [10, 15, 20, 25],
        "labels": ["<10%", "10-15%", "15-20%", "20-25%", "≥25%"],
        "colors": ["#F2E6E2", "#E8C4BB", "#D89484", "#BE5F4D", "#8C2F25"],
        "no_data": "#B9C2C8",
        "direction": "higher_worse",
        "source": "2023 Housing and Land Survey, tables 34-2 and 1-2-1",
        "note": "Includes rental, sale, secondary, and other vacant dwellings.",
    },
    {
        "key": "dilapidated_change",
        "field": "dilapidated_other_rate_change_2018_2023",
        "class_field": "class_dilapidated_change",
        "label": "Change in dilapidated other-vacancy rate",
        "short_label": "Dilapidated change",
        "definition": "Change in the dilapidated other-vacant share of dwellings between 2018 and 2023, in percentage points.",
        "unit": "pp",
        "format": "pp",
        "breaks": [-2, -1, 0, 1],
        "labels": ["<-2", "-2 to -1", "-1 to 0", "0 to 1", "≥1"],
        "colors": ["#2C6C8A", "#8FB3C4", "#E8EDF0", "#D89A8A", "#A63A2B"],
        "no_data": "#B9C2C8",
        "direction": "diverging",
        "source": "2018 and 2023 Housing and Land Survey",
        "note": "Two municipalities lack a 2018 comparison.",
    },
    {
        "key": "population_change",
        "field": "pop_change_rate_5y",
        "class_field": "class_population_change",
        "label": "Population change, 2020-2025",
        "short_label": "Population change",
        "definition": "Change in municipal population between the 2020 and 2025 Censuses.",
        "unit": "%",
        "format": "percent",
        "breaks": [-10, -5, 0, 5],
        "labels": ["<-10%", "-10 to -5%", "-5 to 0%", "0 to 5%", "≥5%"],
        "colors": ["#A63A2B", "#D89A8A", "#E8EDF0", "#8FB3C4", "#2C6C8A"],
        "no_data": "#B9C2C8",
        "direction": "diverging",
        "source": "2020 and 2025 Censuses",
        "note": "",
    },
    {
        "key": "fiscal",
        "field": "fiscal_strength_index",
        "class_field": "class_fiscal",
        "label": "Fiscal strength index",
        "short_label": "Fiscal strength",
        "definition": "Municipal fiscal strength index for FY2022. Higher values indicate stronger own-source fiscal capacity.",
        "unit": "index",
        "format": "index",
        "breaks": [0.3, 0.5, 0.7, 0.9],
        "labels": ["<0.3", "0.3-0.5", "0.5-0.7", "0.7-0.9", "≥0.9"],
        "colors": ["#E4EFEC", "#B7D6D0", "#7FB5AA", "#4A8C80", "#245E55"],
        "no_data": "#B9C2C8",
        "direction": "higher_better",
        "source": "FY2022 local finance survey",
        "note": "The 23 special wards have no municipal fiscal-strength index.",
        "no_data_label": "Not available",
    },
    {
        "key": "station_density",
        "field": "station_density_per_100km2",
        "class_field": "class_station_density",
        "label": "Heavy-rail station density",
        "short_label": "Station density",
        "definition": "Heavy-rail stations per 100 square kilometres in 2023. Tram stops are excluded.",
        "unit": "per 100 km²",
        "format": "density",
        "breaks": [0, 1, 3, 10, 30],
        "labels": ["No station", "0-1", "1-3", "3-10", "10-30", "≥30"],
        "colors": ["#D8DEE2", "#E4EEF3", "#BCD5E2", "#84B0C7", "#4D86A6", "#245F7E"],
        "no_data": "#B9C2C8",
        "direction": "higher_better",
        "source": "KSJ N02 and S12, FY2023",
        "note": "126 municipalities have no heavy-rail station. That is a measured zero, not missing data.",
    },
]

MARKET_METRIC = {
    "key": "market_change",
    "field": "market_change",
    "class_field": "market_class_2023",
    "label": "Official land price change, 2018-2023",
    "short_label": "Price change",
    "definition": "Median matched-site change in official land prices between 2018 and 2023. Measured only for strict market units with reportable 2023 risk.",
    "unit": "%",
    "format": "percent",
    "breaks": [-10, -5, 0, 5, 10],
    "labels": ["<-10%", "-10 to -5%", "-5 to 0%", "0 to 5%", "5 to 10%", "≥10%"],
    "colors": ["#2C6C8A", "#8FB3C4", "#DCE7EA", "#F0E4E1", "#D89A8A", "#A63A2B"],
    "no_data": "#B9C2C8",
    "direction": "diverging",
    "source": "MLIT L01 2018 and 2023",
    "note": "657 measured units. 397 thin-market units and 5 strict units with fewer than 20 dilapidated dwellings are hatched.",
    "source_type": "index",
}

HATCHES = {
    "thin_market": {"label": "Market not measurable", "pattern": "thin-market"},
    "insufficient_evidence": {
        "label": "Insufficient evidence",
        "pattern": "insufficient-evidence",
    },
}

INDEX_FIELDS = [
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


def assign_class(values: pd.Series, breaks: list[float], zero_is_class: bool = False) -> pd.Series:
    numeric = pd.to_numeric(values, errors="coerce")
    if zero_is_class:
        adjusted = numeric.where(numeric > 0, -1)
        classes = np.digitize(adjusted.fillna(-2), breaks, right=False) + 1
    else:
        classes = np.digitize(numeric.fillna(-np.inf), breaks, right=False) + 1
    classes[numeric.isna()] = 0
    return pd.Series(classes.astype(int), index=values.index)


def rounded(value, digits: int = 3):
    if pd.isna(value):
        return None
    return round(float(value), digits)


def flag(value) -> int:
    return 1 if bool(value) else 0


def write_json(path: Path, payload) -> int:
    text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    path.write_text(text, encoding="utf-8")
    return len(text)


def check_payload(paths: list[Path]) -> tuple[int, int]:
    raw = gzip_size = 0
    for path in paths:
        data = path.read_bytes()
        raw += len(data)
        gzip_size += len(gzip.compress(data, mtime=0))
    if raw > RAW_BUDGET:
        raise SystemExit(f"Map data payload is {raw:,} bytes raw, over {RAW_BUDGET:,}")
    if gzip_size > GZIP_BUDGET:
        raise SystemExit(f"Map data payload is {gzip_size:,} bytes gzip, over {GZIP_BUDGET:,}")
    return raw, gzip_size


def main() -> None:
    panel = pd.read_csv(PANEL, dtype={"region_code": str})
    index = pd.read_csv(INDEX, dtype={"region_code": str})
    if len(panel) != 1059 or panel["region_code"].duplicated().any():
        raise ValueError("Panel must have 1,059 unique region codes")
    if set(panel["region_code"]) != set(index["region_code"]):
        raise ValueError("Panel and index region codes do not match")

    panel["risk_rate_2023"] = panel["risk_rate_2023"].round(3)
    panel["risk_rate_display"] = panel["risk_rate_2023"].apply(
        lambda value: round(float(value), 2) if pd.notna(value) else np.nan
    )
    panel["market_change"] = (
        panel["l01_matched_change_5y_pct_2023"]
        .where(panel["market_strict_2023"] & panel["risk_flag_2023"])
        .round(3)
    )

    for metric in METRICS:
        metric["zero_is_class"] = metric["key"] == "station_density"
        source = (
            "risk_rate_display" if metric["key"] == "dilapidated" else metric["field"]
        )
        panel[metric["class_field"]] = assign_class(
            panel[source], metric["breaks"], metric["zero_is_class"]
        )

    panel["risk_class"] = assign_class(panel["risk_rate_2023"], [1, 2, 3, 5, 7])
    panel["market_class_2023"] = assign_class(
        panel["market_change"], MARKET_METRIC["breaks"]
    )

    geo = json.loads(GEOJSON.read_text(encoding="utf-8"))
    features = geo.get("features", [])
    if len(features) != 1059:
        raise ValueError(f"Expected 1,059 GeoJSON features, found {len(features)}")
    by_code = {feature["properties"]["code"]: feature for feature in features}
    if set(by_code) != set(panel["region_code"]):
        raise ValueError("GeoJSON and panel codes do not match")

    if not OUT_PANEL.exists():
        raise SystemExit(
            f"Missing {OUT_PANEL}; keep the committed map records or run a full export"
        )
    old_panel = {
        record["code"]: record
        for record in json.loads(OUT_PANEL.read_text(encoding="utf-8"))
    }

    panel_records = []
    index_rows = []
    for row in panel.itertuples():
        feature = by_code[row.region_code]
        for metric in METRICS:
            feature["properties"][metric["class_field"]] = int(
                getattr(row, metric["class_field"])
            )

        old = old_panel.get(row.region_code, {})
        record = {
            "code": row.region_code,
            "name": row.region_name_2023,
            "prefecture": row.prefecture_name,
            "level": LEVEL_LABELS[row.level],
            "lat": old.get("lat"),
            "lon": old.get("lon"),
            "station_count": int(row.station_count),
        }
        for metric in METRICS:
            value = getattr(row, metric["field"])
            record[metric["key"]] = rounded(value, 2)
        panel_records.append(record)

        index_rows.append(
            [
                row.region_code,
                rounded(row.risk_rate_2023),
                int(row.risk_count_2023),
                flag(row.risk_flag_2023),
                int(row.risk_class),
                flag(row.persistent_high_risk),
                flag(row.market_strict_2023),
                flag(row.market_thin_2023),
                rounded(row.market_change),
                int(row.market_class_2023),
                rounded(row.l01_matched_change_2024_2026)
                if bool(row.forward_market_flag)
                else None,
                rounded(row.transaction_change_2024_2025)
                if bool(row.forward_transaction_flag)
                else None,
                flag(row.forward_market_flag),
                rounded(row.fiscal_strength_index),
                flag(row.fiscal_flag),
                rounded(row.station_density_per_100km2),
                rounded(row.passengers_per_capita),
            ]
        )

    metrics_meta = {
        metric["key"]: {
            key: value
            for key, value in metric.items()
            if key not in {"field", "class_field", "zero_is_class"}
        }
        for metric in METRICS
    }
    metrics_meta["market_change"] = {
        key: value
        for key, value in MARKET_METRIC.items()
        if key not in {"field", "class_field"}
    }
    metrics_meta["market_change"]["source_type"] = "index"

    coverage = {
        "missing_towns_villages": 682,
        "fiscal_no_data": int(panel["fiscal_strength_index"].isna().sum()),
        "change_no_data": int(
            panel["dilapidated_other_rate_change_2018_2023"].isna().sum()
        ),
        "zero_station": int((panel["station_density_per_100km2"] == 0).sum()),
        "thin_market": int(panel["market_thin_2023"].sum()),
        "insufficient_risk": int(panel["insufficient_risk"].sum()),
        "strict_low_count": int(
            (panel["market_strict_2023"] & ~panel["risk_flag_2023"]).sum()
        ),
        "market_measured": int(panel["market_change"].notna().sum()),
    }

    meta = {
        "build_date": date.today().isoformat(),
        "unit_count": 1059,
        "coverage": coverage,
        "metrics": metrics_meta,
        "hatches": HATCHES,
        "sources": [
            "Housing and Land Survey 2023, Statistics Bureau of Japan",
            "2018 Housing and Land Survey",
            "2020 and 2025 Censuses",
            "FY2022 local finance survey",
            "KSJ N02 and S12, FY2023",
            "MLIT L01 2018 and 2023",
            "GSI pale basemap",
        ],
    }

    write_json(OUT_GEOJSON, geo)
    write_json(OUT_PANEL, panel_records)
    write_json(OUT_INDEX, [INDEX_FIELDS] + index_rows)
    write_json(OUT_META, meta)
    raw, gzip_size = check_payload([OUT_GEOJSON, OUT_PANEL, OUT_INDEX, OUT_META])

    print(f"Features: {len(features):,}; panel records: {len(panel_records):,}")
    print(
        "Coverage:",
        f"thin market {coverage['thin_market']},",
        f"insufficient risk {coverage['insufficient_risk']},",
        f"strict low-count {coverage['strict_low_count']},",
        f"market measured {coverage['market_measured']}",
    )
    print(f"Data payload: {raw:,} bytes raw, {gzip_size:,} bytes gzip")


if __name__ == "__main__":
    main()
