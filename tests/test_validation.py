import hashlib
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = {
    "test",
    "outcome",
    "sample",
    "n",
    "model",
    "weight",
    "term",
    "coefficient",
    "coef_ci_low",
    "coef_ci_high",
    "p_value",
    "quintile_diff",
    "quintile_ci_low",
    "quintile_ci_high",
    "quantity",
    "reading",
}


def test_registration_hash() -> None:
    pre = ROOT / "research" / "phase1-pre-registration.md"
    text = (ROOT / "outputs" / "pre_registration_hash.txt").read_text(encoding="utf-8")
    expected = None
    for line in text.splitlines():
        if line.lower().startswith("sha256:"):
            expected = line.split(":", 1)[1].strip().upper()
            break
    assert expected is not None
    assert hashlib.sha256(pre.read_bytes()).hexdigest().upper() == expected


def test_hypothesis_results() -> None:
    results = pd.read_csv(ROOT / "outputs" / "hypothesis_results.csv")

    assert len(results) == 7
    assert REQUIRED.issubset(results.columns)
    assert results["test"].value_counts().to_dict() == {
        "H3a": 3,
        "H3b_price": 3,
        "H3b_transactions": 1,
    }
    assert results.loc[results["test"] == "H3a", "n"].eq(663).all()
    assert results.loc[results["test"] != "H3a", "n"].eq(659).all()

    allowed = {"reflected", "lag_candidate", "inconclusive", "not_testable"}
    assert set(results["reading"]).issubset(allowed)
    assert results["quantity"].eq("quintile_diff").all()

    assert np.isfinite(results["coefficient"]).all()
    assert np.isfinite(results["coef_ci_low"]).all()
    assert np.isfinite(results["coef_ci_high"]).all()
    assert np.isfinite(results["quintile_diff"]).all()
    assert np.isfinite(results["quintile_ci_low"]).all()
    assert np.isfinite(results["quintile_ci_high"]).all()


def test_validation_report() -> None:
    report = (ROOT / "outputs" / "validation_report.md").read_text(encoding="utf-8")
    assert "Phase 1 validation report" in report
    assert "Pre-registration SHA-256" in report
    assert "## Sample flow" in report
    assert "## H3a" in report
    assert "## H3b: 2023 risk and 2024-2026 price change" in report
    assert "## H3b: 2023 risk and 2024-2025 transaction change" in report
    assert "## Sign combination" in report
    assert "## Limits" in report
    assert "| Panel | 1,059 |" in report
    assert "contradicted" not in report.lower()
