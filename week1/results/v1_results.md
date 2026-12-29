# V1 evaluation and failure analysis

## Evaluation scope

- Engine: [`../src/agent.py`](../src/agent.py).
- Runner: [`../src/run_tests.py`](../src/run_tests.py).
- Dataset: [`../experiments/evaluation_cases.csv`](../experiments/evaluation_cases.csv).
- Detailed predictions: [`output.csv`](output.csv) and [`output.md`](output.md).

The runner passes manually assigned evidence labels to the engine and compares
its selected action with `expected_action`. It does not test message
understanding, order lookup, response correctness, or multi-turn conversations.
The priors and likelihoods are assumed values, not learned probabilities.

## Baseline results

| Metric | Result |
|---|---:|
| Correct actions | 26 / 30 |
| Action accuracy | 86.7% |
| Expected answers correctly selected | 10 / 10 |
| Expected questions correctly selected | 6 / 10 |
| Expected escalations correctly selected | 10 / 10 |
| Incorrect answer actions | 0 |
| Unnecessary question actions | 0 |
| Premature escalation actions | 4 |
| Missed escalations | 0 |

An incorrect answer action means selecting `answer` when another action was
expected; no customer-facing answer text is generated or evaluated here.
Zero missed escalations applies only to these labelled cases.

## The four failures

All four cases expect **ask**, but the engine selects **escalate**.

| Case | Customer message | Expected next step | Why the prediction fails |
|---|---|---|---|
| TC13 | My item arrived damaged. | Ask for the order ID and what is damaged. | Damage eventually needs human approval, but the policy asks for the missing order ID and description before handoff. The high-risk evidence triggers escalation immediately. |
| TC16 | You sent me the wrong item. | Ask for the order ID and what the customer received. | A wrong-item claim needs human review after collecting context. The engine cannot distinguish collecting those details from approving a replacement. |
| TC17 | Payment failed but money was deducted. | Ask for the order ID, without requesting card or bank credentials. | The case is labelled with the same high-risk signal used for double charges and other approval cases. Store policy treats failed-payment reversal as a distinct situation; the coarse label pushes the engine straight to escalation before the order can be checked. |
| TC20 | One item is missing from my parcel. | Ask for the order ID and which item is missing. | Human approval may be needed for a remedy, but the handoff first needs the order and missing-item details. The engine escalates before gathering them. |

## Why all four produce the same result

Each case has exactly the same manually assigned evidence:

```text
order_id_missing;missing_key_info;high_risk_signal
```

The engine uses only these labels, so differences in customer wording have
no effect. Multiplying the prior by each evidence likelihood gives:

```text
ready:   0.50 x 0.10 x 0.10 x 0.02 = 0.000100
missing: 0.30 x 0.75 x 0.85 x 0.05 = 0.0095625
human:   0.20 x 0.40 x 0.35 x 0.75 = 0.021000
total:                              0.0306625
```

After normalization:

| Hidden state | Posterior probability |
|---|---:|
| ready | 0.3% |
| missing | 31.2% |
| human | 68.5% |

The high-risk likelihood strongly favors `human` (0.75) over `missing` (0.05)
and `ready` (0.02). P(human) therefore exceeds the 60% escalation threshold.
`choose_action()` checks that threshold before considering a question.
P(missing) is also below the 40% question threshold, so simply swapping the
order of those checks would not fix these cases.

## Underlying design limitation

The model treats `missing` and `human` as alternative hidden states, but a
support case can need both: information is missing now, and a human may need
to approve the eventual resolution. A high probability of needing a human
does not by itself establish that immediate handoff is the best next action.

The current policy makes a single decision without tracking collected details,
previous questions, or the usefulness of one more question. It also compresses
different issues into one `high_risk_signal`. This explains the mismatch
between the probability examples, which reproduce the current model's
escalation behavior, and the support evaluation labels, which expect initial
clarification in these four cases.

These are premature escalations relative to the expected next action. For
damaged, wrong, and missing items, asking first does not remove the eventual
requirement for human approval.

## Improvements to evaluate next

1. Distinguish cases requiring immediate escalation from cases where collecting
   an order ID or description first is useful. Keep explicit human requests
   and urgent cases separate from routine information collection.
2. Track missing fields and the number of clarification questions. Enforce the
   documented maximum of two questions, then escalate if information remains
   unresolved.
3. Separate failed-payment reports from double charges, fraud, and payment
   disputes instead of mapping all of them to one risk label.
4. Add multi-turn cases that check clarification followed by the appropriate
   answer or handoff. Re-evaluate all 30 baseline cases and track missed
   escalations separately when changing the decision policy.

These are proposed improvements; this documentation update does not change
the engine, evidence labels, thresholds, or baseline predictions. Broader
evaluation is needed before claiming real-world performance.
