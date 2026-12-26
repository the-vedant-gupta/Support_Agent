# Week 1 Probability-Based Design

## 1. One small decision

For an e-commerce support request, should the agent:

1. **Answer** now,
2. **Ask** for more information, or
3. **Escalate** to a human?

This is not only a probability exercise. The goal is to make the agent's
reasoning explicit: what it observes, what it does not know, how its belief
changes with evidence, and why it chooses an action. Explicit belief and
reasons are important for human-in-the-loop control, review, and debugging.

## 2. What the agent can observe

Examples of observations/evidence:

- The customer's message.
- Whether an order ID was provided.
- Whether the order was found and its status is clear.
- Whether store policy clearly covers the question.
- Whether key information is missing, such as item, reason, or order ID.
- High-risk signals: damaged/wrong/missing item, double charge, high-value
  refund, fraud concern, or a change that needs human approval.
- The customer explicitly asks for a human.
- Evidence conflicts, for example customer says "not delivered" but the
  order record says "delivered."

## 3. What the agent does not know: hidden states

The true situation is hidden. We model three possible hidden states:

| Hidden state | Meaning |
|---|---|
| `ready` | Safe to answer with current evidence |
| `missing` | Key information is missing and the customer can provide it |
| `human` | A human should handle or approve the case |

## 4. Prior belief

**Assumption, not measured data:** before reading the current message, assume
that in 100 similar cases, 50 were ready to answer, 30 were missing
information, and 20 needed a human.

```text
P(ready)   = 0.50
P(missing) = 0.30
P(human)   = 0.20
```

These numbers must later be replaced or checked using labelled cases.

## 5. New evidence and likelihoods

For each evidence item, we ask: "If this hidden state were true, how likely
would this evidence be?"

**All numbers in this table are assumptions for Week 1 learning.**

| Evidence | P(evidence \| ready) | P(evidence \| missing) | P(evidence \| human) |
|---|---:|---:|---:|
| order_id_provided | 0.90 | 0.25 | 0.60 |
| order_id_missing | 0.10 | 0.75 | 0.40 |
| policy_clear | 0.85 | 0.30 | 0.20 |
| missing_key_info | 0.10 | 0.85 | 0.35 |
| order_status_clear | 0.90 | 0.35 | 0.45 |
| high_risk_signal | 0.02 | 0.05 | 0.75 |
| human_requested | 0.01 | 0.02 | 0.80 |
| evidence_conflict | 0.03 | 0.20 | 0.65 |

Simplifying assumption: evidence items are treated as conditionally
independent given the hidden state. This makes the calculation easy, but it
can over-count related evidence. That is an open limitation.

## 6. Worked example: updating belief

Customer message: "Where is my order?"

Evidence: `order_id_missing`

Bayes update:

```text
ready:   0.50 × 0.10 = 0.050
missing: 0.30 × 0.75 = 0.225
human:   0.20 × 0.40 = 0.080
total                = 0.355

P(ready | evidence)   = 0.050 / 0.355 = 14.1%
P(missing | evidence) = 0.225 / 0.355 = 63.4%
P(human | evidence)   = 0.080 / 0.355 = 22.5%
```

Belief changed from 30% missing to 63.4% missing. Action: **ask** for the
order ID.

Another example: `order_id_provided + high_risk_signal` gives approximately
P(ready)=8.8%, P(missing)=3.6%, P(human)=87.6%. Action: **escalate**.

## 7. Action thresholds

These thresholds are design choices to test, not proven optimal values.

```text
If customer asks for a human: escalate
Else if P(human) >= 60%: escalate
Else if P(ready) >= 70%: answer
Else if P(missing) >= 40%: ask one focused question (maximum 2 questions)
Else: escalate because belief is too uncertain
```

Reason: a missed escalation is treated as more serious than an unnecessary
question, so the human threshold is checked before answering.

## 8. Test cases

15 test cases with different evidence combinations are in:

- `experiments/probability_test_cases.csv`
- `experiments/probability_test_cases.json`

Each case contains the user message, evidence, updated probabilities, selected
action, and reason. The broader 30-case set remains in
`experiments/test_cases.*` for later evaluation.

## 9. Code

Code is included because it makes the belief update testable:

```bash
python3 src/probability_agent.py order_id_missing
python3 src/probability_agent.py order_id_provided order_status_clear policy_clear
python3 src/probability_agent.py order_id_provided high_risk_signal
```

The code accepts evidence as input, updates probability, compares it with the
action thresholds, and selects answer, ask, or escalate. It also prints the
belief and reason, which supports human review.

## 10. Failures and open questions

1. **Assumed numbers:** Priors and likelihoods are not measured. They need
   labelled cases before any performance claim can be made.
2. **Related evidence:** `order_id_missing` and `missing_key_info` often occur
   together. Treating them as independent may make the agent too confident.
3. **Ask before escalate?** In a damaged-item case with no order ID, the model
   may escalate before collecting the order ID. A better policy may ask one
   question first, then escalate with a complete ticket.
4. **Threshold choice:** 60% / 70% / 40% thresholds are starting assumptions.
   They should be tested against error costs, especially missed escalations.
5. **LLM role:** An LLM may implicitly estimate intent and uncertainty, but
   this project keeps belief, evidence, thresholds, and reasons explicit so a
   human can inspect and override the decision.

## 11. Week 1 deliverable summary

This file contains the problem, observations, hidden states, prior belief,
evidence, updated probability, action thresholds, test cases, code, and open
questions. The main goal is to show how the agent changes belief and action
when new evidence arrives.
