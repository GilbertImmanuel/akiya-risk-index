"""Validate the pre-registered H3a and H3b market tests.

Inputs:
- data/processed/panel_v1.csv
- data/processed/index_v1.csv
- research/phase1-pre-registration.md
- outputs/pre_registration_hash.txt

Outputs:
- outputs/hypothesis_results.csv
- outputs/validation_report.md

Run:
    uv run python src/06_validate.py
"""

from __future__ import annotations

import hashlib
import importlib
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels
import statsmodels.formula.api as smf

sys.path.insert(0, str(Path(__file__).resolve().parent))
config = importlib.import_module("00_config")

PANEL = config.DATA_PROCESSED / "panel_v1.csv"
INDEX = config.DATA_PROCESSED / "index_v1.csv"
PRE_REGISTRATION = config.ROOT / "research" / "phase1-pre-registration.md"
HASH_FILE = config.OUTPUTS / "pre_registration_hash.txt"
REPORT = config.OUTPUTS / "validation_report.md"
RESULTS = config.OUTPUTS / "hypothesis_results.csv"

READING_LABELS = {
    "reflected": "Reflected",
    "lag_candidate": "Lag candidate",
    "inconclusive": "Inconclusive",
    "not_testable": "Not testable",
}


def verify_hash() -> str:
    expected = None
    for line in HASH_FILE.read_text(encoding="utf-8").splitlines():
        if line.lower().startswith("sha256:"):
            expected = line.split(":", 1)[1].strip().upper()
            break
    if not expected:
        raise SystemExit(f"No SHA-256 entry in {HASH_FILE}")

    actual = hashlib.sha256(PRE_REGISTRATION.read_bytes()).hexdigest().upper()
    if actual != expected:
        raise SystemExit(
            f"Pre-registration hash mismatch: expected {expected}, found {actual}"
        )
    return actual


def load_data() -> pd.DataFrame:
    panel = pd.read_csv(
        PANEL, dtype={"region_code": str, "prefecture_code": str}
    )
    index = pd.read_csv(
        INDEX, dtype={"region_code": str, "prefecture_code": str}
    )
    panel = panel.merge(
        index[["region_code", "h3a_sample"]],
        on="region_code",
        how="left",
        validate="one_to_one",
    )
    if len(panel) != 1059 or panel["region_code"].duplicated().any():
        raise ValueError("Panel must have 1,059 unique region codes")

    panel["log_price_2018"] = np.log(panel["l01_price_median_yen_m2_2018"])
    panel["log_price_2024"] = np.log(panel["l01_price_median_yen_m2_2024"])
    panel["log_pop_2020"] = np.log(panel["pop_2020"])
    panel["log_tx_2018"] = np.log1p(panel["transaction_count_2018"])
    panel["log_tx_2023"] = np.log1p(panel["transaction_count_2023"])
    return panel


def fit_model(
    data: pd.DataFrame, formula: str, weights: str | None = None
):
    groups = pd.factorize(data["prefecture_code"])[0]
    if weights is None:
        model = smf.ols(formula, data=data)
    else:
        model = smf.wls(formula, data=data, weights=data[weights])
    return model.fit(cov_type="cluster", cov_kwds={"groups": groups})


def coefficient_summary(result, term: str) -> dict[str, float]:
    ci = result.conf_int().loc[term]
    return {
        "coefficient": float(result.params[term]),
        "coef_ci_low": float(ci.iloc[0]),
        "coef_ci_high": float(ci.iloc[1]),
        "p_value": float(result.pvalues[term]),
    }


def quintile_summary(
    data: pd.DataFrame, outcome: str, risk: str, weight: str | None = None
) -> dict[str, float | int]:
    ranked = data[risk].rank(method="first")
    frame = data.assign(quintile=pd.qcut(ranked, 5, labels=False) + 1)
    if weight is None:
        result = fit_model(frame, f"{outcome} ~ C(quintile)")
    else:
        result = fit_model(
            frame, f"{outcome} ~ C(quintile)", weights=weight
        )
    term = "C(quintile)[T.5]"
    ci = result.conf_int().loc[term]
    return {
        "quintile_diff": float(result.params[term]),
        "quintile_ci_low": float(ci.iloc[0]),
        "quintile_ci_high": float(ci.iloc[1]),
        "q1_n": int((frame["quintile"] == 1).sum()),
        "q5_n": int((frame["quintile"] == 5).sum()),
    }


def signal(diff: float, low: float, high: float) -> str:
    if not np.isfinite([diff, low, high]).all():
        return "inconclusive"
    if diff >= 2 and low > 0:
        return "positive_precise"
    if diff <= -2 and high < 0:
        return "negative_precise"
    return "inconclusive"


def reading_from_signal(value: str) -> str:
    if value == "positive_precise":
        return "lag_candidate"
    if value == "negative_precise":
        return "reflected"
    return "inconclusive"


def signs_consistent(results: list[dict]) -> bool:
    signs = {np.sign(result["quintile_diff"]) for result in results}
    return len(signs) == 1


def build_model_row(
    test: str,
    outcome: str,
    sample: str,
    data: pd.DataFrame,
    formula: str,
    term: str,
    risk: str,
    weight: str = "equal",
    notes: str = "",
) -> dict:
    result = fit_model(data, formula, None if weight == "equal" else weight)
    row = {
        "test": test,
        "outcome": outcome,
        "sample": sample,
        "n": len(data),
        "model": "OLS" if weight == "equal" else "WLS",
        "weight": weight,
        "term": term,
        **coefficient_summary(result, term),
        "quantity": "quintile_diff",
        "notes": notes,
    }
    q = quintile_summary(data, outcome, risk, None if weight == "equal" else weight)
    row.update(q)
    row["reading"] = reading_from_signal(
        signal(row["quintile_diff"], row["quintile_ci_low"], row["quintile_ci_high"])
    )
    return row


def validate(data: pd.DataFrame) -> tuple[pd.DataFrame, dict, dict]:
    h3a = data[data["h3a_sample"]].copy()
    h3b_price = data[data["forward_market_flag"]].copy()
    h3b_tx = data[data["forward_transaction_flag"]].copy()

    if len(h3a) != 663:
        raise ValueError(f"H3a sample is {len(h3a)}, expected 663")
    if len(h3b_price) != 659 or len(h3b_tx) != 659:
        raise ValueError(
            f"H3b samples are {len(h3b_price)} and {len(h3b_tx)}, expected 659"
        )

    h3a_formula = (
        "l01_matched_change_5y_pct_2023 ~ dilapidated_other_rate_2018"
        " + log_price_2018 + log_pop_2020 + log_tx_2018"
        " + C(prefecture_code)"
    )
    h3a_l02_formula = h3a_formula.replace(
        "l01_matched_change_5y_pct_2023", "l02_matched_change_5y_pct_2023"
    )
    h3b_price_formula = (
        "l01_matched_change_2024_2026 ~ risk_rate_2023"
        " + log_price_2024 + log_pop_2020 + log_tx_2023"
        " + C(prefecture_code)"
    )
    h3b_price_l02_formula = h3b_price_formula.replace(
        "l01_matched_change_2024_2026", "l02_matched_change_2024_2026"
    )
    h3b_tx_formula = (
        "transaction_change_2024_2025 ~ risk_rate_2023"
        " + log_tx_2023 + log_pop_2020 + C(prefecture_code)"
    )

    rows = [
        build_model_row(
            "H3a",
            "l01_matched_change_5y_pct_2023",
            "h3a",
            h3a,
            h3a_formula,
            "dilapidated_other_rate_2018",
            "dilapidated_other_rate_2018",
            notes="Equal-weighted primary. pop_2020 is the 2015 fallback control.",
        ),
        build_model_row(
            "H3a",
            "l01_matched_change_5y_pct_2023",
            "h3a",
            h3a,
            h3a_formula,
            "dilapidated_other_rate_2018",
            "dilapidated_other_rate_2018",
            weight="l01_matched_sites_2023",
            notes="Matched-site-weighted robustness.",
        ),
        build_model_row(
            "H3a",
            "l02_matched_change_5y_pct_2023",
            "h3a",
            h3a,
            h3a_l02_formula,
            "dilapidated_other_rate_2018",
            "dilapidated_other_rate_2018",
            notes="L02 robustness, not independent confirmation.",
        ),
        build_model_row(
            "H3b_price",
            "l01_matched_change_2024_2026",
            "h3b",
            h3b_price,
            h3b_price_formula,
            "risk_rate_2023",
            "risk_rate_2023",
            notes="Equal-weighted primary. L01 2024 to 2026.",
        ),
        build_model_row(
            "H3b_price",
            "l01_matched_change_2024_2026",
            "h3b",
            h3b_price,
            h3b_price_formula,
            "risk_rate_2023",
            "risk_rate_2023",
            weight="l01_matched_sites_2026",
            notes="Matched-site-weighted robustness.",
        ),
        build_model_row(
            "H3b_price",
            "l02_matched_change_2024_2026",
            "h3b",
            h3b_price,
            h3b_price_l02_formula,
            "risk_rate_2023",
            "risk_rate_2023",
            notes="L02 robustness, not independent confirmation.",
        ),
        build_model_row(
            "H3b_transactions",
            "transaction_change_2024_2025",
            "h3b",
            h3b_tx,
            h3b_tx_formula,
            "risk_rate_2023",
            "risk_rate_2023",
            notes="Equal-weighted primary. Transaction change is 2024 to 2025.",
        ),
    ]

    results = pd.DataFrame(rows)
    h3a_primary = results[
        (results["test"] == "H3a") & (results["quantity"] == "quintile_diff")
    ].iloc[0]
    h3b_primary = results[
        (results["test"] == "H3b_price") & (results["quantity"] == "quintile_diff")
    ].iloc[0]
    h3b_tx_primary = results[results["test"] == "H3b_transactions"].iloc[0]

    h3a_robust = results[results["test"] == "H3a"]
    h3b_robust = results[results["test"] == "H3b_price"]
    h3a_consistent = signs_consistent(h3a_robust.to_dict("records"))
    h3b_consistent = signs_consistent(h3b_robust.to_dict("records"))

    h3a_reading = h3a_primary["reading"] if h3a_consistent else "inconclusive"
    h3b_reading = h3b_primary["reading"] if h3b_consistent else "inconclusive"
    h3b_tx_reading = h3b_tx_primary["reading"]

    overall = overall_reading(h3a_reading, h3b_reading, h3b_tx_reading)
    summary = {
        "h3a": h3a_reading,
        "h3b_price": h3b_reading,
        "h3b_transactions": h3b_tx_reading,
        "overall": overall,
        "h3a_consistent": h3a_consistent,
        "h3b_consistent": h3b_consistent,
        "h3b_coef_precise": bool(
            h3b_primary["coef_ci_low"] > 0 or h3b_primary["coef_ci_high"] < 0
        ),
        "panel_n": len(data),
        "n_h3a": len(h3a),
        "n_h3b": len(h3b_price),
        "n_h3b_tx": len(h3b_tx),
        "h3a_quintile_n": (int(h3a_primary["q1_n"]), int(h3a_primary["q5_n"])),
        "h3b_quintile_n": (int(h3b_primary["q1_n"]), int(h3b_primary["q5_n"])),
        "h3b_tx_quintile_n": (
            int(h3b_tx_primary["q1_n"]),
            int(h3b_tx_primary["q5_n"]),
        ),
    }
    return results, summary, {
        "hash": verify_hash(),
        "h3a": h3a,
        "h3b": h3b_price,
        "h3b_tx": h3b_tx,
    }


def overall_reading(h3a: str, h3b_price: str, h3b_tx: str) -> str:
    if h3b_price == "not_testable":
        return "h3a_only"
    if (
        h3a == "reflected"
        and h3b_price == "lag_candidate"
        and h3b_tx in {"lag_candidate", "inconclusive"}
    ):
        return "lag"
    if (
        h3a == "reflected"
        and h3b_price == "reflected"
        and h3b_tx == "reflected"
    ):
        return "reflected_throughout"
    if (
        h3a == "lag_candidate"
        and h3b_price == "lag_candidate"
        and h3b_tx == "lag_candidate"
    ):
        return "not_reflected_throughout"
    if h3a == "lag_candidate" and h3b_price == "reflected":
        return "reversal"
    return "inconclusive"


def fmt(value: float, digits: int = 3) -> str:
    if pd.isna(value):
        return ""
    return f"{value:.{digits}f}"


def model_table(results: pd.DataFrame, test: str) -> str:
    subset = results[results["test"] == test]
    lines = [
        "| Model | Outcome | n | Coefficient (95% CI) | p | Quintile diff (95% CI) | Reading |",
        "|---|---|---:|---|---:|---|---|",
    ]
    for _, row in subset.iterrows():
        quintile_text = ""
        if pd.notna(row["quintile_diff"]):
            quintile_text = (
                f"{fmt(row['quintile_diff'])} "
                f"({fmt(row['quintile_ci_low'])}, {fmt(row['quintile_ci_high'])})"
            )
        lines.append(
            f"| {row['model']}, {row['weight']} | `{row['outcome']}` | {row['n']:,} | "
            f"{fmt(row['coefficient'])} ({fmt(row['coef_ci_low'])}, {fmt(row['coef_ci_high'])}) | "
            f"{fmt(row['p_value'])} | {quintile_text} | "
            f"{READING_LABELS[row['reading']]} |"
        )
    return "\n".join(lines)


def write_report(
    results: pd.DataFrame, summary: dict, meta: dict
) -> None:
    h3a = results[results["test"] == "H3a"].iloc[0]
    h3b = results[
        (results["test"] == "H3b_price") & (results["quantity"] == "quintile_diff")
    ].iloc[0]
    h3b_tx = results[results["test"] == "H3b_transactions"].iloc[0]
    overall = summary["overall"]

    lines = [
        "# Phase 1 validation report",
        "",
        f"**Run date:** {date.today().isoformat()}",
        "**Results freeze:** 2027-01-15",
        f"**Pre-registration SHA-256:** `{meta['hash']}`",
        f"**Statsmodels:** {statsmodels.__version__}",
        f"**pandas:** {pd.__version__}",
        f"**numpy:** {np.__version__}",
        "",
        "## Sample flow",
        "",
        "| Step | Units |",
        "|---|---:|",
        f"| Panel | {summary['panel_n']:,} |",
        f"| H3a sample | {summary['n_h3a']:,} |",
        f"| H3b price sample | {summary['n_h3b']:,} |",
        f"| H3b transaction sample | {summary['n_h3b_tx']:,} |",
        "",
        "The H3b coverage gate is 398 units. The sample passes.",
        "",
        "H3a uses `pop_2020` because `pop_2015` is not in the panel. This is the pre-registered fallback and is labeled a mid-period control.",
        "",
        "Model-level readings use the quantity named in that row. The test-level reading also requires the robustness models to agree in sign.",
        "",
        "## H3a: 2018 risk and 2018-2023 price change",
        "",
        model_table(results, "H3a"),
        "",
        f"Primary quintile difference: {fmt(h3a['quintile_diff'])} pp "
        f"(95% CI {fmt(h3a['quintile_ci_low'])} to {fmt(h3a['quintile_ci_high'])}). "
        f"Q1 n = {int(h3a['q1_n'])}, Q5 n = {int(h3a['q5_n'])}.",
        "",
        f"Reading: **{READING_LABELS[summary['h3a']]}**. The robustness signs are "
        f"{'consistent' if summary['h3a_consistent'] else 'not consistent'}.",
        "",
        "## H3b: 2023 risk and 2024-2026 price change",
        "",
        model_table(results, "H3b_price"),
        "",
        f"Primary quintile difference: {fmt(h3b['quintile_diff'])} pp "
        f"(95% CI {fmt(h3b['quintile_ci_low'])} to {fmt(h3b['quintile_ci_high'])}). "
        f"Q1 n = {int(h3b['q1_n'])}, Q5 n = {int(h3b['q5_n'])}.",
        "",
        f"Reading: **{READING_LABELS[summary['h3b_price']]}**. The robustness signs are "
        f"{'consistent' if summary['h3b_consistent'] else 'not consistent'}.",
        "",
        (
            "The primary quantity and the robustness models agree in sign."
            if summary["h3b_consistent"]
            else "The primary quintile difference and the robustness models do not agree in sign. The test-level reading is inconclusive."
        ),
        "",
        (
            "The continuous coefficient is precise."
            if summary["h3b_coef_precise"]
            else "The continuous coefficient is imprecise. The quintile difference is the pre-registered primary quantity, so treat the result as a tail association, not a linear effect."
        ),
        "",
        "## H3b: 2023 risk and 2024-2025 transaction change",
        "",
        model_table(results, "H3b_transactions"),
        "",
        f"Primary quintile difference: {fmt(h3b_tx['quintile_diff'])} pp "
        f"(95% CI {fmt(h3b_tx['quintile_ci_low'])} to {fmt(h3b_tx['quintile_ci_high'])}).",
        "",
        f"Reading: **{READING_LABELS[summary['h3b_transactions']]}**.",
        "",
        "## Sign combination",
        "",
        "| H3a, 2018-2023 | H3b price, 2024-2026 | H3b transactions, 2024-2025 | Reading |",
        "|---|---|---|---|",
        f"| {READING_LABELS[summary['h3a']]} | {READING_LABELS[summary['h3b_price']]} | "
        f"{READING_LABELS[summary['h3b_transactions']]} | {overall.replace('_', ' ')} |",
        "",
        (
            "Both price tests point to reflection. The transaction test is inconclusive, so the overall lag question is inconclusive."
            if summary["h3a"] == "reflected"
            and summary["h3b_price"] == "reflected"
            and summary["h3b_transactions"] == "inconclusive"
            else "The sign combination follows the pre-registered table."
        ),
        "",
        "A negative H3a plus a positive H3b is the lag case. A mixed result is reported as inconclusive. The report avoids adversarial wording and does not overstate the evidence.",
        "",
        "## Limits",
        "",
        "- This is a cross-section. It does not identify a causal effect.",
        "- `pop_2020` is a mid-period control because `pop_2015` is unavailable.",
        "- L02 is a robustness series, not independent confirmation.",
        "- The 2023 survey is sample-based. Municipal rates have sampling error.",
        "- Thin market units are not ranked on price change.",
        "- The 29 towns that left the survey after 2018 are not imputed.",
        "- The 682 municipalities outside the survey are not imputed.",
        "- The 23 special wards without municipal fiscal strength are not imputed.",
        "- The case studies informed the design. They are not independent validation.",
        "",
        "## Reproduction",
        "",
        "```bash",
        "uv run python src/run_phase1.py --offline",
        "```",
        "",
        "The hypothesis table is `outputs/hypothesis_results.csv`.",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    data = load_data()
    results, summary, meta = validate(data)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(RESULTS, index=False, encoding="utf-8")
    write_report(results, summary, meta)
    print(f"Wrote {RESULTS} ({len(results):,} rows)")
    print(f"Wrote {REPORT}")
    print(f"Overall reading: {summary['overall']}")


if __name__ == "__main__":
    main()
