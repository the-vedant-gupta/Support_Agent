# E-commerce Support Agent

## V1: probability-based decision-engine prototype

A learning project for NovaMart, a fictional online store. The goal is to
choose the safest useful next action when customer information is incomplete:

1. **Answer** when available evidence is sufficient.
2. **Ask** when a focused question can resolve missing information.
3. **Escalate** when a human should handle or approve the request.

## What works today

The Python engine in [`src/agent.py`](src/agent.py) accepts evidence labels
such as `order_id_missing` and `high_risk_signal`. It uses Bayes' rule to
update probabilities for three hidden states (`ready`, `missing`, `human`),
then returns an action, the probabilities, and a decision reason.

The decision rules, in order, are:

- Explicit human request: escalate.
- P(human) >= 60%: escalate.
- P(ready) >= 70%: answer.
- P(missing) >= 40%: ask.
- Otherwise: escalate because uncertainty remains.

Priors, likelihoods, and thresholds are assumptions for learning and testing.
Evidence items are treated as conditionally independent, which can over-count
related signals. The probabilities are not calibrated on real customer data.

## Intended support workflow

Customer message -> gather store policy and order evidence -> choose an action
-> reply, ask a question, or create a human handoff ticket.

The domain covers order status and delivery, returns and refunds,
damaged/wrong/missing items, payment problems, cancellation/address changes,
and product questions. Store policies and 20 fictional orders are provided
as fixtures, but the current engine does not read them automatically.

Message interpretation, order/policy lookup integration, customer-facing
replies, conversation state, the maximum-two-question rule, and escalation
ticket generation are not implemented yet. An LLM-assisted version is a
possible later step; V1 uses only Python's standard library.

Real customer data, real payments/refunds, live tracking, and guarantees that
require human approval remain outside the project scope.

## Project structure

```text
week1/
|-- README.md
|-- architecture.md
|-- probability-design.md
|-- src/            # Decision engine and evaluation runner
|-- data/           # Store policies and 20 fictional orders (NM1001-NM1020)
|-- experiments/    # 30 labelled evaluation cases and 15 probability examples
|-- results/        # Generated outputs and failure analysis
|-- decisions/      # Probability design decisions
`-- figures/        # Architecture illustration
```

## Run the prototype

From the `week1` directory, with Python 3.10 or newer:

```bash
python src/agent.py order_id_missing
python src/agent.py order_id_provided order_status_clear policy_clear
python src/agent.py order_id_provided high_risk_signal --json
python src/run_tests.py
```

The agent takes evidence labels, not a customer message. The evaluation runner
reads `experiments/evaluation_cases.csv` and writes `results/output.csv` and
`results/output.md`, replacing the previous generated reports.

## Current evaluation

The 30-case dataset contains 10 expected answers, 10 expected clarification
requests, and 10 expected escalations. Evidence labels are manually assigned;
the customer message and order ID columns are not interpreted by the engine.

| Expected action | Correct | Total |
|---|---:|---:|
| Answer | 10 | 10 |
| Ask | 6 | 10 |
| Escalate | 10 | 10 |
| **Overall** | **26 (86.7%)** | **30** |

All four errors are premature escalations on cases labelled **ask**. There
are zero missed escalations on this dataset. These results measure action
selection from supplied evidence, not reply quality or end-to-end support
performance.

See [the generated results](results/output.md) and
[the four-case failure analysis](results/v1_results.md) for details.

## Progress

- [x] Define the scope, architecture, and store policies.
- [x] Create 20 fictional orders and 30 labelled support cases.
- [x] Implement the probability-based decision engine.
- [x] Create 15 probability examples.
- [x] Evaluate the engine on the 30 labelled cases.
- [x] Document the four failures and their causes.
- [ ] Implement and evaluate improvements to clarification versus escalation.
- [ ] Integrate customer messages, policy/order lookup, and conversation state.
- [ ] Generate replies and human handoff tickets, then build an end-to-end demo.

Future evaluation should track wrong answers, unnecessary questions,
unnecessary or premature escalations, and missed escalations separately.
Missed escalations are considered the most serious error.
