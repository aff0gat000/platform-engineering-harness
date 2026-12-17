# Adoption guide

## Goal-driven adoption

Start with the [goal-driven guide](goal-driven.md) or just point your agent at the [start prompt](../prompts/start.md). Use native subagents only when useful and authorized; skills are portable instructions, not an orchestration runtime. Keep approval and tool controls in the host.

## Existing projects

Keep your current application and deployment repositories authoritative. Generate a workspace in a private project location, or copy only the applicable templates after reviewing them. Point your agent at the project's existing instructions and the harness standards. Do not copy this repository's whole instruction file over a project's own policy. Add local tests to the established CI pipeline.

## Spec Kit or OpenSpec

Use the existing specification and task artifacts as the source of truth. Reference them from the project brief and evidence ledger; do not create duplicate plans. Use this harness to fill architecture, security, operations and readiness gaps. No plugin integration is implemented in this release.

## When to add code

Use Markdown for intent and procedures. Use deterministic Python, Go, shell or existing tools for repeatable inventories, validation, API checks and generated references. Add a programmable agent runtime only if unattended execution, state, concurrency, cost enforcement or other needs cannot be met safely by the existing coding agent and CI. This repository deliberately does not implement an agent runtime.

## Release gate

`python3 scripts/harness.py check <workspace> --ready` checks evidence ledger structure, not whether tests ran or approvals are genuine. Combine it with project-specific tests, scanner results and a human release decision. A public project workspace must contain synthetic or explicitly approved public evidence only.
