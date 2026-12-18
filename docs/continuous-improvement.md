# Continuous improvement guide

The harness already instructs agents to correct failed implementations within a bounded budget. Add reflection after material tasks, retain reviewed project-local lessons, and separately propose generic harness improvements. See [policy](../standards/continuous-improvement.md), [evaluation](../standards/evaluation.md), [reflection](../workflows/reflect.md) and [improvement](../workflows/improve.md).

Copy the [execution record](../templates/execution-record.json) into an authorized project location and fill actual measurements. The benchmark and protocol identifiers refer to a frozen task and measurement method maintained by the evaluator; matching identifiers alone do not prove equivalence. Required tests must all pass (including no skipped required checks). Security violations are observed findings, not proof of absence.

Try the synthetic comparison from the repository root:

```sh
python3 -E -S scripts/evaluate.py evaluations/fixtures/baseline.json evaluations/fixtures/candidate.json
```

Exit 0 means candidate for review, 1 means blocked, regression, inconclusive or unchanged, and 2 means invalid input. All results require human review. These sample observations are fictional and do not demonstrate real agent performance. No network, paid APIs, scheduling or automatic agent execution is introduced.
