# Probability Decision Record

Main Week 1 design: `../probability-design.md`

## Decision
Choose answer, ask, or escalate using explicit belief over three hidden
states: `ready`, `missing`, and `human`.

## Prior belief (assumption)
- P(ready) = 0.50
- P(missing) = 0.30
- P(human) = 0.20

## Action thresholds (to test)
- Customer asks for a human: escalate
- P(human) >= 60%: escalate
- Else P(ready) >= 70%: answer
- Else P(missing) >= 40%: ask
- Else: escalate

## Important note
All probability numbers are assumptions until checked with labelled cases.
The value is explicit reasoning for human-in-the-loop review: evidence,
belief change, action, and reason are visible and testable.
