# Verified documentation and workflow backlog

This is repository hygiene work, not a product feature backlog. No active, centralized product TODO list was found; do not infer unfinished product work from archived reports.

## Open

- [ ] **GitHub Actions owner** — Decide the intended CI and deployment workflow set. `.github/workflows/` currently contains only `deploy.yml.old`, which GitHub does not treat as an active workflow. Completion: owner-approved active workflow files and required checks exist, and this index describes them accurately.
- [ ] **Repository administrator** — Configure the PR and release controls in [agent workflow setup](agent-workflow-setup.md): branch protection, protected deployment environments, Copilot review policy, and minimum scoped GitHub MCP write tools if automated approval/merge/dispatch is desired. Completion: review/merge/deploy capabilities match the documented least-privilege matrix and are verified in the host.
- [ ] **Backend docs owner** — Reconcile `backend/docs/INDEX.md` and deployment guides with current code and hosting configuration; remove links to missing files and label superseded instructions. Completion: every current link resolves and operators can identify the supported path without relying on archived reports.
- [ ] **Repository owner** — Review old docs, logs, and scripts for real credentials or access details; determine whether exposed values were ever valid, and rotate/revoke where appropriate. Completion: findings are handled and no active secrets remain in tracked files. The onboarding guide no longer republishes its credential-like values.
- [ ] **Product owner** — Choose the canonical deployment provider and environment variable source of truth. Completion: README, deployment guide, and checked-in deployment manifests agree.
- [ ] **Maintainer** — Decide a retention policy for historical root summaries and `docs/archive/`; move useful canonical guidance out of the archive, then retain or remove reports consistently. Completion: current guidance is discoverable from `docs/README.md` and redundant history is handled.

## Completed in this documentation pass

- [x] Added repository instructions with role routing and model-selection limitations.
- [x] Replaced the old credential-bearing onboarding page with a secret-free guide.
- [x] Added a documentation index and described the archive as historical.
- [x] Corrected the GitHub Actions inventory: `.yml.old` is inactive and no active workflow files currently exist there.
- [x] Added ten repository agent roles with a product manager coordinator, nine specialists, PR review, deployment, and post-shipment responsibilities.
- [x] Defined cybersecurity permission/safety review, independent PR approval/merge criteria, deployment gates, and read-only shipment verification.
- [x] Added repository-scoped PR visibility to every agent profile.
