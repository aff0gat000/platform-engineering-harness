# Improve the harness

Input: reviewed, sanitized lessons and explicit authorization to propose a harness change.

1. State the recurring problem, hypothesis, scope and expected improvement using the [proposal template](../templates/improvement-proposal.md).
2. Freeze baseline fixtures, criteria and measurement protocol; select held-out regressions. Capture baseline results.
3. Make one small candidate change in an isolated branch. Never relax security, tests, approvals or acceptance criteria to improve scores.
4. Run existing deterministic checks and matched evaluations. Compare observed results using the [evaluation policy](../standards/evaluation.md).
5. Reject regressions; escalate missing evidence or trade-offs. Stop after at most three failed candidate corrections and within the approved time/spend budget.
6. Request independent review and explicit human approval of any merge. No automatic publication, deployment, or subsequent recursive improvement run.

Only synthetic examples and generic improvements belong in this public repository.
