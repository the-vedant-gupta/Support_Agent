# Architecture

```text
Customer message
      |
      v
Agent controller
      |
      +--> Store policies (FAQ)
      |
      +--> Order lookup (by order ID)
      |
      v
Decision policy
   /    |     \
Answer  Ask   Escalate
  |      |        |
Reply  Question  Ticket summary --> Human
```

## Components

### 1. Customer message

Input from text chat. The message may be incomplete, unclear, or missing an
order ID.

### 2. Agent controller

The main program. It reads the message, checks what information is available,
calls the policy/order lookup when needed, and passes evidence to the
decision policy.

### 3. Store policies (FAQ)

Source for general answers: delivery, returns, refunds, cancellation, and
payment policy. The agent should answer from here instead of guessing.

### 4. Order lookup

Looks up an order by ID in `data/orders.json`. It provides evidence such as
status, dates, items, total, payment status, and return eligibility.

### 5. Decision policy

The core of the project. It chooses one action:

- **Answer** when evidence is enough and risk is low.
- **Ask** when key information is missing and one question can help.
  Maximum 2 questions.
- **Escalate** when a human must approve or handle the case.

See `decisions/probability-decision-record.md` for the current rules.

### 6. Outputs

- Answer: a direct reply based on policy or order evidence.
- Ask: one focused clarifying question.
- Escalate: a ticket summary for a human with problem, order ID, evidence,
  questions already asked, urgency, and escalation reason.

## Evaluation loop

```text
30 test cases --> run agent --> compare expected vs actual action
      ^                                  |
      |                                  v
Improve rules/prompts <---------- error analysis
```

Results go in `results/`. Missed escalations are treated as the most serious
error.

## Versions

### v1: Rules-based baseline

Simple Python rules using keywords, order lookup, and policy checks.
Purpose: a clear, testable starting point.

### v2: LLM-assisted version (later)

An LLM can help understand intent and write natural replies, but the decision
policy still controls answer / ask / escalate. The LLM must not invent policy,
order status, refund promises, or product details.

## Data flow example

Customer: "Where is my order?"

1. Controller sees no order ID.
2. Decision policy chooses **ask**.
3. Agent replies: "What is your order ID?"

Customer: "NM1001"

1. Controller looks up NM1001.
2. Evidence: shipped, estimated delivery 27 Dec 2026.
3. Decision policy chooses **answer**.
4. Agent replies with the status and estimated date.