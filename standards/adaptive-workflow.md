# Adaptive workflow policy

Select the least complex workflow that addresses the actual risk. Apply the higher-risk controls when multiple modes fit. Uncertain blast radius or data sensitivity is a reason to investigate and stop before unsafe edits, not to assume low risk.

| Mode | When to use | Minimum output | Gate |
| --- | --- | --- | --- |
| Quick | Small, local, reversible change with known impact | Goal, small diff, focused test, brief review | Plan-first unless local edits requested |
| Standard | Bounded feature, integration or tooling change | Requirements, plan, tests, relevant documentation | Material decisions reviewed |
| Comprehensive | New service, cross-system design, platform modernization | Architecture, security, requirements, phased plan, tests, docs, operations | Approved design and milestones |
| Critical | Potential data loss, production availability, identity, trust boundary or irreversible change | Comprehensive artifacts plus independent review, recovery rehearsal, rollout/rollback and accountable approvals | Explicit approval before sensitive work; no automatic release |
| Investigation | Incident, unexplained regression, audit or diagnosis | Evidence, hypotheses, uncertainty, next safe action | Read-only target; remediation is a separate approved change |

A documentation-only request may use quick or standard mode, or comprehensive if documenting a large system. Do not introduce feature code just to document it. Use applicable existing artifacts; do not duplicate Spec Kit, OpenSpec or project records. Treat missing artifacts as gaps, not fabricated evidence. For critical investigations, combine read-only behavior with critical access and escalation controls.

For all modes: respect [security](security.md), use executable verification where applicable, disclose skipped tests, and do not approve your own work. No workflow mode grants access, spend, publication, production deployment or destructive operations.
