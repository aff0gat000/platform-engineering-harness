# Synthetic goal walkthrough

This example has no real endpoints, credentials or infrastructure. It is a workflow illustration, not a record of executed agent work.

Goal: add a local command that reports a service's configured health status.

```sh
python3 scripts/harness.py goal --input examples/goals/health-cli.json
```

Expected planning output after authorized discovery: identify existing CLI and tests; propose a standard or quick workflow according to actual complexity; select software-engineering and testing skills; specify exit codes, output and error cases; request review of material choices; make scoped local changes only after the appropriate gate. Run tests and document the command. Report actual evidence rather than assuming any tests pass.

For a more involved goal, use the same entry point with a different objective and choose the applicable skills after discovery. No separate agent framework is required.
