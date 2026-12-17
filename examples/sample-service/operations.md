# Operations

Local-only example; no on-call, SLO, alerting or backups are applicable.

## Runbook: validate local status

Prerequisite: Python 3.10+, repository root and reviewed source. No privileges or state changes expected. Run `python3 -m unittest discover -s examples/sample-service/tests -v`. Success: two tests pass. On failure stop, inspect the source diff and rerun after a reviewed correction. Escalate unresolved failures to the maintainer. No live service rollback is required. See [captured result](evidence/test-results.txt).
