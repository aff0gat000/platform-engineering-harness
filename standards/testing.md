# Validation standard

Give every material requirement a stable ID and a measurable acceptance criterion. Tests should fail when the requirement is violated. Select applicable layers: static checks, unit, integration, contract, end-to-end, security, performance, resilience and recovery. Prefer existing test tools and deterministic checks.

Record command, environment, revision, expected result, observed result and evidence location. Record skipped or unavailable checks and their impact. Keep sensitive evidence in approved private storage. Separate test source from test execution evidence; a test file alone is not a passing result.

The evidence ledger is checked for structure only. `--ready` rejects unverified requirements and absent review references, but cannot establish authenticity. Release approval and actual test execution remain independent gates. Never modify acceptance criteria merely to make a failing implementation pass.
