# E-commerce Support Agent

A beginner AI project.

## Problem

A support agent often receives incomplete information. It must decide whether to:

1. **Answer** the customer,
2. **Ask** for more information, or
3. **Escalate** to a human with a ticket summary.

The goal is not only to reply, but to choose the safest useful action.

## Scope (v1)

- Domain: general online store (NovaMart)
- Channel: text chat
- Evidence: store policy FAQ + order lookup by order ID
- Requests: order status, delivery, returns, refunds, damaged/wrong/missing items,
  payment problems, cancellation/address change, product questions
- Out of scope: real customer data, real payments/refunds, live tracking,
  guaranteeing outcomes that need human approval

## Project structure

```text
student-project/
├── README.md
├── src/            # agent code
├── data/           # store policies and orders
├── experiments/    # test cases
├── results/        # evaluation results and error analysis
└── decisions/      # key design decisions
```

## Current progress

- [x] Project scope defined
- [x] Store policies created
- [x] 20 orders created (NM1001–NM1020)
- [x] 30 test cases created (10 answer, 10 ask, 10 escalate)
- [x] Week 1 probability design
- [x] First probability agent in Python (`src/probability_agent.py`)
- [x] 15 probability test cases
- [ ] Evaluation results on the 30 test cases
- [ ] Error analysis and improvements
- [ ] Demo

## How success will be measured

On the test cases, count:

- Wrong answers
- Unnecessary questions
- Unnecessary escalations
- Missed escalations (most serious)

## Key ideas

- Decision-making under incomplete information
- Hidden state vs. evidence
- Clarification questions and value of information
- Selective prediction / abstention
- Human-in-the-loop escalation
- Evaluation and error analysis