"""Run the Phase 1 pipeline.

--offline uses committed processed files. It runs the index step only.
--rebuild-data rebuilds the forward market panel and the analysis panel from
raw and interim files, then runs the index step.

Validation and map export are added in later sprints.

Run:
    uv run python src/run_phase1.py --offline
    uv run python src/run_phase1.py --rebuild-data
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"


def run(script: str, *args: str) -> None:
    command = [sys.executable, str(SRC / script), *args]
    print(f"Running {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--offline",
        action="store_true",
        help="Use committed processed files; run the index step only",
    )
    modes.add_argument(
        "--rebuild-data",
        action="store_true",
        help="Rebuild the forward market panel and analysis panel, then the index",
    )
    args = parser.parse_args()

    if args.rebuild_data:
        run("14_market_panel.py", "--forward")
        run("17_phase1_panel.py")
    run("05_index.py")
    run("06_validate.py")

    print(f"Index: {ROOT / 'data' / 'processed' / 'index_v1.csv'}", flush=True)
    print(f"Partition: {ROOT / 'outputs' / 'market_partition.csv'}", flush=True)
    print(f"Validation: {ROOT / 'outputs' / 'validation_report.md'}", flush=True)
    print(f"Hypothesis table: {ROOT / 'outputs' / 'hypothesis_results.csv'}", flush=True)


if __name__ == "__main__":
    main()
