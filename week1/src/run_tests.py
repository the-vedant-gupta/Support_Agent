"""Run the agent on labelled test cases and review correct vs wrong.

The dataset already contains the expected output (`expected_action`).
This runner predicts an action for each case, compares it with the expected
action, and writes the review output.

Usage from the student-project folder:
    python3 src/run_tests.py
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from agent import decide

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "experiments" / "evaluation_cases.csv"
OUTPUT_CSV = ROOT / "results" / "output.csv"
OUTPUT_MD = ROOT / "results" / "output.md"


def main() -> None:
    rows = list(csv.DictReader(INPUT.open()))
    output_rows = []

    for row in rows:
        evidence = row["evidence"].split(";") if row["evidence"] else []
        decision = decide(evidence)
        correct = decision.action == row["expected_action"]
        output_rows.append(
            {
                **row,
                "predicted_action": decision.action,
                "correct": str(correct).lower(),
                "p_ready": f"{decision.posterior['ready']:.4f}",
                "p_missing": f"{decision.posterior['missing']:.4f}",
                "p_human": f"{decision.posterior['human']:.4f}",
                "reason": decision.reason,
            }
        )

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_CSV.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=output_rows[0].keys())
        writer.writeheader()
        writer.writerows(output_rows)

    total = len(output_rows)
    correct_count = sum(row["correct"] == "true" for row in output_rows)
    wrong_rows = [row for row in output_rows if row["correct"] != "true"]
    by_expected = {}
    for action in ("answer", "ask", "escalate"):
        cases = [row for row in output_rows if row["expected_action"] == action]
        by_expected[action] = (
            sum(row["correct"] == "true" for row in cases),
            len(cases),
        )

    def esc(text: str) -> str:
        return text.replace("|", "\\|")

    lines = [
        "# Output — Agent Evaluation v1",
        "",
        "| Item | Value |",
        "|---|---|",
        "| Dataset | `experiments/evaluation_cases.csv` (expected action already labelled) |",
        "| Code | `src/probability_agent.py` |",
        "| Runner | `src/run_tests.py` |",
        "",
        "## Summary",
        "",
        "| Metric | Value |",
        "|---|---:|",
        f"| Total cases | {total} |",
        f"| Correct | {correct_count} |",
        f"| Wrong | {total - correct_count} |",
        f"| Accuracy | {correct_count / total:.1%} |",
        "",
        "## Correct by expected action",
        "",
        "| Expected action | Correct | Total |",
        "|---|---:|---:|",
    ]
    for action, (correct, count) in by_expected.items():
        lines.append(f"| {action} | {correct} | {count} |")

    lines += [
        "",
        "## Wrong cases",
        "",
        "| ID | User message | Expected | Predicted | P(ready) | P(missing) | P(human) |",
        "|---|---|---|---|---:|---:|---:|",
    ]
    if wrong_rows:
        for row in wrong_rows:
            lines.append(
                f"| {row['id']} | {esc(row['user_message'])} | {row['expected_action']} | "
                f"{row['predicted_action']} | {float(row['p_ready']):.1%} | "
                f"{float(row['p_missing']):.1%} | {float(row['p_human']):.1%} |"
            )
    else:
        lines.append("| — | None | — | — | — | — | — |")

    lines += [
        "",
        "## All cases",
        "",
        "| ID | User message | Expected | Predicted | Result | P(ready) | P(missing) | P(human) |",
        "|---|---|---|---|---|---:|---:|---:|",
    ]
    for row in output_rows:
        result = "correct" if row["correct"] == "true" else "WRONG"
        lines.append(
            f"| {row['id']} | {esc(row['user_message'])} | {row['expected_action']} | "
            f"{row['predicted_action']} | {result} | {float(row['p_ready']):.1%} | "
            f"{float(row['p_missing']):.1%} | {float(row['p_human']):.1%} |"
        )

    lines += [
        "",
        "## Note",
        "",
        "Evidence labels were assigned for evaluation. Probabilities use assumed "
        "priors and likelihoods, so accuracy is on this labelled test set only, "
        "not a real-world performance claim.",
        "",
    ]
    OUTPUT_MD.write_text("\n".join(lines))

    print(f"Ran {total} labelled test cases.")
    print(
        f"Correct: {correct_count}, Wrong: {total - correct_count}, Accuracy: {correct_count / total:.1%}"
    )
    print(f"Wrote {OUTPUT_MD}")
    print(f"Wrote {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
