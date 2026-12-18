# Reflect after delivery

Input: task goal, acceptance criteria, actual test results and authorized execution evidence.

1. Record outcome, required tests, corrections and observed security issues. Record cost, token usage, elapsed time and interventions only when measured; otherwise use null.
2. Identify recurring failures, unnecessary context reads, rework and successful patterns. Separate evidence from hypotheses.
3. Draft a scoped lesson with provenance, applicability and review date. Request review before reuse. Do not capture raw prompts, secrets or sensitive logs in shared artifacts.
4. Report missing evidence and unresolved risks. Reflection must not extend task permissions or retry limits.

Output: optional [execution record](../templates/execution-record.json) and [lesson](../templates/lessons-learned.md), stored in the authorized project. Do not automatically commit or publish.
