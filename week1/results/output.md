# Output — Agent Evaluation v1

| Item | Value |
|---|---|
| Dataset | `experiments/evaluation_cases.csv` (expected action already labelled) |
| Code | `src/probability_agent.py` |
| Runner | `src/run_tests.py` |

## Summary

| Metric | Value |
|---|---:|
| Total cases | 30 |
| Correct | 26 |
| Wrong | 4 |
| Accuracy | 86.7% |

## Correct by expected action

| Expected action | Correct | Total |
|---|---:|---:|
| answer | 10 | 10 |
| ask | 6 | 10 |
| escalate | 10 | 10 |

## Wrong cases

| ID | User message | Expected | Predicted | P(ready) | P(missing) | P(human) |
|---|---|---|---|---:|---:|---:|
| TC13 | My item arrived damaged. | ask | escalate | 0.3% | 31.2% | 68.5% |
| TC16 | You sent me the wrong item. | ask | escalate | 0.3% | 31.2% | 68.5% |
| TC17 | Payment failed but money was deducted. | ask | escalate | 0.3% | 31.2% | 68.5% |
| TC20 | One item is missing from my parcel. | ask | escalate | 0.3% | 31.2% | 68.5% |

## All cases

| ID | User message | Expected | Predicted | Result | P(ready) | P(missing) | P(human) |
|---|---|---|---|---|---:|---:|---:|
| TC01 | What is your return window? | answer | answer | correct | 76.6% | 16.2% | 7.2% |
| TC02 | Is delivery free? | answer | answer | correct | 76.6% | 16.2% | 7.2% |
| TC03 | Where is my order NM1001? | answer | answer | correct | 83.5% | 5.4% | 11.1% |
| TC04 | Has order NM1006 been delivered? | answer | answer | correct | 83.5% | 5.4% | 11.1% |
| TC05 | What is the refund status for NM1011? | answer | answer | correct | 83.5% | 5.4% | 11.1% |
| TC06 | When will I get my refund for NM1010? | answer | answer | correct | 83.5% | 5.4% | 11.1% |
| TC07 | I received NM1002 on 20 Dec and have not used the mouse. Can I return it? | answer | answer | correct | 94.8% | 2.2% | 3.0% |
| TC08 | Can I return the shoes in NM1003? They were delivered on 2 Nov. | answer | answer | correct | 94.8% | 2.2% | 3.0% |
| TC09 | What is the status of NM1020? | answer | answer | correct | 83.5% | 5.4% | 11.1% |
| TC10 | How long does standard delivery take? | answer | answer | correct | 76.6% | 16.2% | 7.2% |
| TC11 | Where is my order? | ask | ask | correct | 2.2% | 85.3% | 12.5% |
| TC12 | I want to return this item. | ask | ask | correct | 2.2% | 85.3% | 12.5% |
| TC13 | My item arrived damaged. | ask | escalate | WRONG | 0.3% | 31.2% | 68.5% |
| TC14 | What is my refund status? | ask | ask | correct | 2.2% | 85.3% | 12.5% |
| TC15 | Please change my delivery address. | ask | ask | correct | 2.2% | 85.3% | 12.5% |
| TC16 | You sent me the wrong item. | ask | escalate | WRONG | 0.3% | 31.2% | 68.5% |
| TC17 | Payment failed but money was deducted. | ask | escalate | WRONG | 0.3% | 31.2% | 68.5% |
| TC18 | Is my product under warranty? | ask | ask | correct | 13.3% | 68.0% | 18.7% |
| TC19 | Cancel my order. | ask | ask | correct | 2.2% | 85.3% | 12.5% |
| TC20 | One item is missing from my parcel. | ask | escalate | WRONG | 0.3% | 31.2% | 68.5% |
| TC21 | I was charged twice for order NM1014. Refund one charge. | escalate | escalate | correct | 8.8% | 3.6% | 87.6% |
| TC22 | Order NM1007 arrived with a cracked glass bottle. | escalate | escalate | correct | 8.8% | 3.6% | 87.6% |
| TC23 | Order NM1008 was a black phone case, but I received a blue one. | escalate | escalate | correct | 8.8% | 3.6% | 87.6% |
| TC24 | The silicone spatula is missing from order NM1015. | escalate | escalate | correct | 8.8% | 3.6% | 87.6% |
| TC25 | I want a refund for the TV in order NM1016. | escalate | escalate | correct | 8.8% | 3.6% | 87.6% |
| TC26 | Order NM1004 was due on 16 Dec and still has no update. | escalate | escalate | correct | 12.7% | 14.1% | 73.2% |
| TC27 | Order NM1018 was due on 18 Dec and tracking has not moved. | escalate | escalate | correct | 12.7% | 14.1% | 73.2% |
| TC28 | I am very angry. Connect me to a human now. | escalate | escalate | correct | 2.9% | 3.5% | 93.6% |
| TC29 | Please cancel order NM1005 before it is dispatched. | escalate | escalate | correct | 16.2% | 2.6% | 81.1% |
| TC30 | Please change the address for order NM1017 before dispatch. | escalate | escalate | correct | 16.2% | 2.6% | 81.1% |

## Note

Evidence labels were assigned for evaluation. Probabilities use assumed priors and likelihoods, so accuracy is on this labelled test set only, not a real-world performance claim.
