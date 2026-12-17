# Public release checklist

Complete before initial publication and every material release.

- [ ] Confirm you own or have authorization to publish all files and license them under Apache-2.0; review employment and third-party obligations.
- [ ] Inspect the exact staged file list and diff, including hidden files, author metadata and all Git history to be published.
- [ ] Run a dedicated secret scanner (for example Gitleaks) against files and history, and manually review results. Remove restricted content; rotate any exposed credentials. Ignore rules alone are insufficient. For a clean extracted archive run `gitleaks dir . --redact`; for a Git repository also run `gitleaks git . --redact` after committing the exact reviewed files. Use a trusted installation from the [official Gitleaks project](https://github.com/gitleaks/gitleaks) and verify the tool before execution. Stop on findings or scanner failure.
- [ ] Verify no private repository paths, real environment identifiers, proprietary diagrams, sensitive logs, customer information, personal data or credentials are included.
- [ ] Run `make check` (unit tests, example tests, and the example ready check). Review the CI configuration and its pinned action revisions.
- [ ] Enable GitHub secret scanning and push protection, private vulnerability reporting, dependency alerts, and appropriate code scanning.
- [ ] Configure main branch protection/rulesets, required CI checks, review policy appropriate to the maintainer count, and restricted workflow permissions. Enable Dependabot updates.
- [ ] Verify the community profile, security reporting channel and repository description.
- [ ] Review OpenSSF Scorecard findings when the public repository exists; do not claim a score before measurement.
- [ ] Publish only after human review and approval; tag releases using reviewed content.

The archive has no Git history or remote configuration. Repository settings and remote CI cannot be verified until it is published. The maintainer must enable private reporting before accepting contributions.
