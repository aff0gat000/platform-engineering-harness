# Model selection and resource policy

AI is optional. Prefer deterministic tools for inventory, test execution, validation and other mechanical tasks. The human owns model access, data policy and spend. The harness may recommend, but must not silently switch providers, authorize paid requests or weaken security controls.

| Risk | Examples | Minimum capability |
| --- | --- | --- |
| Routine | Formatting, summaries of verified facts | Economy (1) |
| Standard | Bounded implementation, test design, ordinary refactoring | Balanced (2) |
| Critical | Security boundaries, migrations, distributed-system architecture, high-impact review | Advanced (3) |

Use a locally maintained catalog of models actually available and approved for the workload, with current pricing, token limits and measured task-specific pass rates. Evaluate with representative, permitted examples and deterministic acceptance criteria; treat tiers and thresholds as local policy, not universal model rankings. Evaluate strong baselines before optimizing. Include reasoning tokens, repeated context, tool charges, latency and human review in the real total cost. Prefer the lowest estimated cost per validated success among eligible models. Never downgrade safety or quality to fit a budget. If no eligible model is known, stop or ask the human to choose after obtaining missing evidence. Model names and prices are deliberately not hard-coded.

For retries, reclassify risk if needed, refresh remaining budget and stop at the existing milestone attempt limit. Escalation requires an eligible model and remaining budget; no automatic external calls or provider fallback. Record model/version, settings, outcome, tokens, latency and actual spend only in approved private project evidence. Do not log raw prompts or credentials. High-risk work still requires independent review and human approval.

See the [offline selector guide](../docs/model-selection.md).
