# Changelog

## Unreleased — planned 0.4.0

- Add controlled reflection, reviewed project-local lessons and a separate harness improvement workflow.
- Add offline evaluation records, conservative baseline comparison, synthetic fixtures and regression tests.
- Preserve existing approval, security and retry boundaries; no autonomous execution or self-modification.

## 0.3.0

- Add a goal-only prompt and offline goal packet CLI with optional validated JSON inputs.
- Add risk-adaptive workflow modes, progressive context guidance and 12 portable domain skills.
- Keep model recommendations experimental; reuse existing agents rather than implement a runtime.
- Isolate test discovery and provide `make check`; add goal, skill and package-collision regression tests.
- Preserve v1 workspace evidence format and previous commands.

## 0.2.1

- Harden local JSON parsing and numeric model recommendations; reject ambiguous, oversized and non-finite inputs.
- Handle unsafe or oversized evidence paths without crashing.
- Clarify optional model selection and update supported-version and publication guidance.

## 0.2.0

- Optional offline model recommendation with explicit availability, approval, quality, risk, token capacity and budget gates.
- Manual override with the same eligibility checks; synthetic catalog and tests.
- No provider integrations or API calls.

## 0.1.0 — initial development snapshot

- Engineering lifecycle, documentation, security, architecture, testing and operations guidance.
- Reusable workflows, starter templates and a fictional example.
- Offline Python workspace initializer and evidence ledger checker with tests.
- Community health files and least-privilege CI configuration.
