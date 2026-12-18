# Platform Engineering Harness

A vendor-neutral, human-governed framework for designing, implementing, securing, testing, documenting, and operating production systems with or without AI coding agents.

**Status:** 0.3.0 — early-stage reference implementation. Not a deployment engine, compliance certification, or autonomous agent runtime.

## Why use it?

Engineering teams need to explain why a system exists, design it safely, prove that it works, and hand it over to operators. This repository supplies a repeatable lifecycle with right-sized artifacts, explicit review gates, and a small offline validator. Existing GitOps, CI, testing and specification tools remain authoritative.

## Quickstart — one goal is enough

Use an existing approved coding agent with the [universal start prompt](prompts/start.md):

> Follow the platform engineering harness at its local path. My goal is to add a health-check endpoint and regression tests. Begin with read-only discovery and propose a right-sized plan.

Or generate a portable goal packet using Python 3.10+ (no external packages):

```sh
python3 scripts/harness.py goal 'Add a health-check endpoint and regression tests'
```

Give the output to your agent. The CLI only formats the request; the agent discovers context, proposes a mode and selects relevant [skills](skills/README.md). Optional context can be provided via the [goal template](templates/goal.json). See the [goal-driven guide](docs/goal-driven.md) for examples, execution modes and approval boundaries. There is no provider integration or automatic execution.

## Full project workspace

Requirements: Python 3.10 or newer; no third-party Python packages. Run from this repository root.

```sh
python3 scripts/harness.py init ./work/sample-service
python3 scripts/harness.py check ./work/sample-service
make test  # or python3 -E -S -m unittest discover -s ./tests -t . -v
```

The `init` command creates a **new** documentation workspace, never overwrites an existing path. `check` validates its evidence ledger structure and local file references; it does not execute evidence commands or attest correctness. The generated workspace starts in the `draft` state.

1. Read [AGENTS.md](AGENTS.md) and the [engineering lifecycle](standards/lifecycle.md).
2. Fill in the project brief with only authorized context. Use the [start prompt](prompts/start.md) with a coding agent or follow it manually.
3. Record verified current state, open questions, requirements and measurable acceptance criteria.
4. Review the architecture and plan before implementation. Execute existing tests, record results and review the change.
5. Maintain the operational documentation and evidence ledger. Use `check --ready` as a structural release gate, alongside real tests and human review.

See the [fictional example](examples/sample-service/README.md) for a working miniature system. See [adoption guidance](docs/adoption.md) for using this with existing repositories or Spec Kit/OpenSpec.

## Optional model selection

Model selection is **experimental and optional**. Most interactive users can keep their current approved model and skip the selector entirely. Use the [model selection policy](standards/model-selection.md) and [offline selector](docs/model-selection.md) to recommend an approved, available model using task risk, measured quality and estimated cost. Users retain manual control. No AI provider, account connection or paid API is required.

## Adaptive lifecycle

Choose quick, standard, comprehensive, critical or investigation mode based on the actual risk. See [adaptive workflow](standards/adaptive-workflow.md) and [context management](standards/context-management.md). The following diagram illustrates material implementation work; investigation is read-only and small changes need fewer artifacts.

```mermaid
flowchart LR
  A[Discover] --> B[Design and plan]
  B --> C{Human review}
  C -->|Approved| D[Implement increment]
  D --> E[Run deterministic tests]
  E -->|Fail within budget| D
  E -->|Pass| F[Independent review]
  E -->|Blocked| G[Stop and escalate]
  F --> H[Document and prepare operations]
  H --> I{Release approval}
```

Documentation evolves through every phase; approvals are recorded by humans, not inferred by agents. See [security boundaries](standards/security.md).

## Continuous improvement (experimental)

Use the [reflection workflow](workflows/reflect.md) after material tasks, retain reviewed project-local lessons, and propose generic harness improvements separately. The [offline evaluation guide](docs/continuous-improvement.md) explains matched comparisons and mandatory human review. No autonomous self-modification or model execution is provided.

## Repository map

| Path | Purpose |
| --- | --- |
| [standards/](standards/) | Lifecycle, architecture, security, testing, documentation and operations rules |
| [skills/](skills/README.md) | On-demand, portable domain skills |
| [templates/goal.json](templates/goal.json) | Optional structured goal input |
| [workflows/](workflows/) | Task-specific human/agent execution instructions |
| [templates/project/](templates/project/) | Starter artifacts and evidence ledger |
| [templates/optional/](templates/optional/) | ADR, component, runbook, playbook and readiness templates |
| [prompts/](prompts/) | Portable [start](prompts/start.md) and [documentation](prompts/document.md) prompts |
| [scripts/](scripts/) | Offline goal packets, scaffolding, structural checks and model recommendation |
| [tests/](tests/) | Automated validator and safety tests |
| [examples/](examples/) | Synthetic, non-production example |
| [docs/](docs/) | Adoption, references and release checklist |

## Principles

- Start from business value and user needs, not a predetermined technology stack.
- Treat code, configuration, tests and approved requirements as evidence; distinguish observed, intended, assumed and unknown facts.
- Use existing tools and conventions; add automation only when it reduces repeated work or enforces a measurable constraint.
- Never grant an agent production credentials by default. Human approval is required for sensitive or irreversible changes.
- Keep restricted details and real project evidence in approved private repositories. Never copy them into this public template.

## Scope and limitations

The local checker does not validate diagram semantics, network reachability, threat models, actual approvals or live infrastructure. It is not a secret scanner. Use established scanners and CI tools in your environment. No claims of ISO certification, AWS endorsement or OpenSSF compliance are made.

See [references](docs/references.md), [contributing](CONTRIBUTING.md), [security](SECURITY.md), and the [Apache-2.0 license](LICENSE).
