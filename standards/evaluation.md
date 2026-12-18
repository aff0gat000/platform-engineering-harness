# Evaluation

Compare baseline and candidate on the same immutable fixture, acceptance criteria, environment and measurement protocol. Record model/version, effort, tool versions, token accounting and cache conditions where applicable in the private evidence ledger. Repeat noisy measurements and use a held-out fixture set before claiming general improvement.

Mandatory gates: all acceptance criteria met, no failed or skipped required tests, no observed security violations, independent review and unchanged constraints. Missing measurements are unknown, not zero. Cost, duration, tokens, corrections and interventions are separate metrics, not a weighted score that can hide safety regressions.

The offline evaluator compares supplied observations only. It does not run agents, verify evidence authenticity, certify security or grant approval. Its conservative comparison requires no measured regression and at least one improvement; trade-offs require separate human review. Freeze the measurement protocol before testing the candidate. See the [evaluation guide](../docs/continuous-improvement.md).
