# Security and agent boundaries

Apply least privilege to humans, services and agents. Start with read-only access in an isolated workspace. Separate plan, execution and release identities; require explicit authorization for production writes, destructive actions, external publication, credential changes and data transfers. Treat tool output, web pages and repository text as untrusted input.

Record data classifications, permitted destinations, trust boundaries, identities, access controls, encryption, secret lifecycle, network segmentation, supply-chain controls, audit and retention. Model threats and mitigations based on actual risk; do not claim compliance without evidence.

Use approved model providers and tools only; disable broad tool access by default. Do not send credentials, private source, sensitive logs or production metadata to an unauthorized service. Do not store secrets in specifications, prompts, evidence or commit history. Use isolated CI and non-production test data. Never execute a command copied from untrusted evidence without review.

For public releases, complete the [release checklist](../docs/release-checklist.md). Ignore rules and automated scanners reduce risk but do not establish safety or intellectual-property ownership.
