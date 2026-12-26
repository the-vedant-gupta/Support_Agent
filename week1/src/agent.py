"""Week 1 probability-based support agent.

The agent estimates three hidden states:
- ready: safe to answer with current evidence
- missing: key information is missing and the user can provide it
- human: a human should handle/approve the case

All prior and likelihood numbers below are ASSUMPTIONS for learning and
testing. They are not measured from real customer data.

The point is to make the reasoning explicit:
prior belief + new evidence -> updated belief -> action.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass


STATES = ("ready", "missing", "human")

# Assumed prior belief before seeing the current message.
# Example meaning: in 100 similar assumed cases, 50 were ready to answer,
# 30 were missing information, and 20 needed a human.
PRIORS = {
    "ready": 0.50,
    "missing": 0.30,
    "human": 0.20,
}

# Assumed likelihoods: P(evidence | hidden state).
# Read one row as: "If the true state were X, how likely is this evidence?"
LIKELIHOODS = {
    "order_id_provided": {"ready": 0.90, "missing": 0.25, "human": 0.60},
    "order_id_missing": {"ready": 0.10, "missing": 0.75, "human": 0.40},
    "policy_clear": {"ready": 0.85, "missing": 0.30, "human": 0.20},
    "missing_key_info": {"ready": 0.10, "missing": 0.85, "human": 0.35},
    "order_status_clear": {"ready": 0.90, "missing": 0.35, "human": 0.45},
    "high_risk_signal": {"ready": 0.02, "missing": 0.05, "human": 0.75},
    "human_requested": {"ready": 0.01, "missing": 0.02, "human": 0.80},
    "evidence_conflict": {"ready": 0.03, "missing": 0.20, "human": 0.65},
}


@dataclass
class Decision:
    evidence: list[str]
    posterior: dict[str, float]
    action: str
    reason: str


def update_belief(evidence: list[str]) -> dict[str, float]:
    """Update prior belief with evidence using Bayes' rule.

    Simplifying assumption: evidence items are treated as conditionally
    independent given the hidden state. This is useful for Week 1 learning,
    but it can over-count related evidence in a real system.
    """
    scores = dict(PRIORS)
    for item in evidence:
        if item not in LIKELIHOODS:
            raise ValueError(f"Unknown evidence: {item}. Known: {sorted(LIKELIHOODS)}")
        for state in STATES:
            scores[state] *= LIKELIHOODS[item][state]

    total = sum(scores.values())
    if total == 0:
        raise ValueError("Evidence produced zero total probability.")
    return {state: scores[state] / total for state in STATES}


def choose_action(posterior: dict[str, float], evidence: list[str]) -> tuple[str, str]:
    """Action rule based on updated belief.

    Thresholds are design choices to test, not proven optimal values.
    """
    if "human_requested" in evidence:
        return "escalate", "Customer explicitly asked for a human."
    if posterior["human"] >= 0.60:
        return "escalate", "P(needs human) is at least 60%."
    if posterior["ready"] >= 0.70:
        return "answer", "P(ready to answer) is at least 70% and human risk is below threshold."
    if posterior["missing"] >= 0.40:
        return "ask", "P(missing information) is at least 40%; ask one focused question."
    return "escalate", "Belief is too uncertain to answer or ask safely; escalate."


def decide(evidence: list[str]) -> Decision:
    posterior = update_belief(evidence)
    action, reason = choose_action(posterior, evidence)
    return Decision(evidence=evidence, posterior=posterior, action=action, reason=reason)


def format_decision(decision: Decision) -> str:
    probs = ", ".join(
        f"P({state})={decision.posterior[state]:.1%}" for state in STATES
    )
    return (
        f"Evidence: {', '.join(decision.evidence) or 'none'}\n"
        f"Updated belief: {probs}\n"
        f"Action: {decision.action}\n"
        f"Reason: {decision.reason}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Probability-based support agent")
    parser.add_argument(
        "evidence",
        nargs="*",
        help=f"Evidence items. Known evidence: {', '.join(sorted(LIKELIHOODS))}",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    result = decide(args.evidence)
    if args.json:
        print(json.dumps(result.__dict__, indent=2))
    else:
        print(format_decision(result))
