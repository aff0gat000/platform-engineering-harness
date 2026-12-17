# Contributing

Open an issue for proposals and keep changes small. Explain the problem, trade-offs, affected artifacts and validation. Follow [AGENTS.md](AGENTS.md) and the [security standard](standards/security.md), whether you use an agent or not.

Run `python3 -m unittest discover -s tests -v` and `python3 scripts/harness.py check examples/sample-service --ready` before opening a pull request. Add regression tests for checker changes. Include test results, remaining limitations and documentation updates. Do not include proprietary information, secrets, real environment details or unauthorized third-party content. Contributions must be suitable for the repository's Apache-2.0 license. Report vulnerabilities privately per [SECURITY.md](SECURITY.md).
