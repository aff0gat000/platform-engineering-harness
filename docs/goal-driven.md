# Goal-driven engineering

## Start with only a goal

From the harness root, use the dependency-free CLI:

```sh
python3 scripts/harness.py goal 'Add a health-check endpoint and regression tests'
```

The command prints a goal packet. Give that output to an approved coding agent with access to the harness and intended project. It does not start an agent, discover repositories, spend API credits, execute changes or choose a model. Alternatively skip Python and give your agent the goal and the path to [start.md](../prompts/start.md). The same workflow applies.

## Add context if useful

```sh
python3 scripts/harness.py goal 'Improve service reliability' --repository ../example-project
```

Repository paths are hints, not authorization. For detailed requirements, copy [the JSON template](../templates/goal.json) to an approved private location, fill in the objective and any useful optional fields, then run:

```sh
python3 scripts/harness.py goal --input ./work/goal.json
```

Create the private directory first if needed. The CLI accepts a JSON object; only `objective` is mandatory. Optional string `context` and arrays of non-empty strings `repositories`, `environments`, `audiences`, `requirements`, `constraints`, `preferences`, `deliverables`, `acceptance_criteria` and `out_of_scope` clarify the goal. `mode` defaults to `auto`; `execution` defaults to `plan-first`; `max_correction_attempts` defaults to 3 and accepts integers from 1 to 3. Unknown fields, duplicate keys and inputs exceeding 64 KiB are rejected. Explicit CLI `--mode`, `--execution` and repeated `--repository` replace the matching JSON field. The CLI does not read any repository passed as a hint.

The packet contains the local harness path and user-supplied content. Treat the output as private if the input is private. Do not commit real project goals or evidence to the public harness. Do not include secrets or credentials.

## Choose the workflow after discovery

See [adaptive workflow policy](../standards/adaptive-workflow.md) for quick, standard, comprehensive, critical and investigation modes. `auto` delegates classification to the engineer or host agent based on evidence; it is not a keyword classifier. A requested mode cannot override safety and approval requirements.

Use `--execution implement-local` only if you actually want scoped reversible edits and your host is authorized to make them. It is a request, not authorization for sensitive operations, and material decisions still require approval. The default is plan-first. An investigation remains read-only on the target system. Select applicable [skills](../skills/README.md) on demand; host support for native discovery varies.

## Project artifacts

For material work, use the existing project plan or initialize a private workspace:

```sh
python3 scripts/harness.py init ./work/example-project
python3 scripts/harness.py check ./work/example-project
```

The full workspace checker still uses the v1 evidence schema and requires its full set of template files. Quick and investigation workflows can use a single change/investigation record instead; do not force them through the full checker. Follow actual project tests and approval gates in all cases. Keep project context and evidence in an approved private location.

## Example goals and expected workflow choices

| Goal | Candidate mode | Candidate skills |
| --- | --- | --- |
| Correct a harmless configuration typo | Quick | Software engineering, testing |
| Add a read-only infrastructure inventory CLI | Standard | Software engineering, testing, documentation |
| Standardize a telemetry platform | Comprehensive | Architecture, observability, Kubernetes, network-security, testing, documentation, reliability-operations |
| Upgrade a production database with no data loss | Critical | Databases, architecture, reliability-operations, testing, network-security |
| Investigate a latency regression | Investigation | Observability, reliability-operations, testing |

These are illustrative, not automatic classifications. The actual environment and blast radius determine the final mode. See the [synthetic goal walkthrough](../examples/goals/README.md).

## Resume and review

Give your agent the existing approved plan or handoff rather than reloading the entire workspace. Ask it to implement one approved milestone, validate, update evidence and documentation, and report blockers. Use the [context management standard](../standards/context-management.md) to keep this efficient. Never treat the packet, a skill, or the offline validator as permission to deploy or publish.
