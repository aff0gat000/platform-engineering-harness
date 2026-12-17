# Documentation standard

Use Markdown and version control unless an approved equivalent exists. Use an AWS-inspired service guide structure, Diátaxis reader needs (tutorial, how-to, reference, explanation), arc42 architecture concerns and C4 views. These are inspirations, not claims of conformity.

| Reader question | Artifact |
| --- | --- |
| What is it and why does it matter? | Overview with business and technical value, scope and owner |
| How do I start? | Prerequisites, quickstart, success check |
| How does it work? | Architecture, requirements, decisions, diagrams |
| How does it communicate and remain secure? | Network flows, trust boundaries and security controls |
| What are its parts? | Component, API, configuration, version and limits reference |
| How do I use it? | User tasks and examples |
| How do I administer it? | Install, configure, upgrade, backup, restore and decommission |
| How do I operate or recover it? | Health, alerts, runbooks and diagnostic playbooks |
| How do I know it works? | Acceptance criteria, executed tests and limitations |

Document actual system-specific behavior, link upstream manuals, and mark non-applicable categories with rationale. Cite file paths or immutable references for verified facts. Separate current and target state. Keep one authoritative source per fact; generate inventories or references when useful. Review restricted details before publishing.

Required runbooks state prerequisites, permissions, impact, preflight, commands, expected output, stop conditions, rollback, escalation and last validation. Playbooks guide diagnosis when the cause is unknown. Never label an untested procedure verified.
