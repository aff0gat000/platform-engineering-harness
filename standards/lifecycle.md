# Engineering lifecycle

Use these stages for new services, migrations, upgrades, incidents follow-up and documentation-only changes. Scale the number of artifacts to the risk; do not require a full design package for a typo.

| Stage | Output | Gate |
| --- | --- | --- |
| Discover | Project brief, current state, evidence and unknowns | Scope and sources identified |
| Design | Requirements, architecture, trade-offs, security boundaries | Material decisions reviewed |
| Plan | Ordered changes, acceptance criteria, rollback | Human approval of risky changes |
| Implement | Small reviewed diffs and test changes | Scope and permissions respected |
| Validate | Executed test results, limitations, traceability | Required checks pass; failures resolved or explicitly waived |
| Document | User, admin and operator guidance | Claims verified; procedures reviewed |
| Operate | Ownership, alerts, recovery, handover | Release authorized by accountable owner |

## Right-sizing

- Small/reversible: brief, requirement, tests and review may live in one change record.
- Material: use architecture, security, validation and operations artifacts; obtain appropriate stakeholder review.
- High-risk: use independent security and operational review, staged rollout, recovery rehearsal and documented approval.

Keep persistent requirements separate from temporary change plans. Assign stable requirement IDs and connect them to executed evidence. Use bounded correction loops (three failed attempts by default); escalate instead of weakening checks. Record explicit waivers with owner, rationale and expiry in the review record. Do not mark an untested requirement verified.
