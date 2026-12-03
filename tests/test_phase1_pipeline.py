import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_offline_pipeline() -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "src" / "run_phase1.py"), "--offline"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert "Index:" in result.stdout

    index = pd.read_csv(ROOT / "data" / "processed" / "index_v1.csv")
    partition = pd.read_csv(ROOT / "outputs" / "market_partition.csv")
    results = pd.read_csv(ROOT / "outputs" / "hypothesis_results.csv")
    report = ROOT / "outputs" / "validation_report.md"
    assert len(index) == 1059
    assert len(partition) == 24
    assert len(results) == 7
    assert report.exists()
    assert "Validation:" in result.stdout
