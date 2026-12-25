# Watch Party repository instructions








## Project and decision ownership








- Solo-maintainer designation: the repository owner has designated this repository as operated by one human maintainer. Reassess this designation before using the solo-maintainer merge exception if another human maintainer joins.
- The product manager custom agent is the lead coordinator: clarify outcomes, choose priorities, assign bounded work, resolve routine implementation decisions, and review each result against acceptance criteria.
- The product manager may read and edit repository files and delegate to specialists. “Lead” is an orchestration role, not a security boundary. Security-sensitive permissions and actions follow the cybersecurity review and the repository owner's normal controls.
- Use the specialist profiles in `.github/agents/` for delegated tasks. Keep changes within the assigned area, coordinate shared files, and report assumptions, files changed, and validation performed.
- All agents should use repository-scoped GitHub access to read relevant issues and pull requests. The security reviewer classifies requested capabilities and flags unsafe access. PR approval, merge, and deployment require host-side GitHub permissions and branch/environment rules; profile instructions cannot grant those permissions.








## Model policy








- The requested model for every agent is GPT-6 Luna (`gpt-6-luna`) at low reasoning effort where the platform exposes that setting.
- Each custom agent profile requests `gpt-6-luna`. Model selection is controlled by the host: GitHub Copilot may ignore an unavailable model, while Codex/API model availability depends on the configured account/project. Verify the selected model in the host UI/session; instructions alone cannot enforce an allowlist.
- Do not deliberately choose another model for delegated work. If the host cannot select GPT-6 Luna, report that limitation before delegating.








## Repository map








- `frontend/`: Next.js, React, TypeScript web client.
- `backend/`: Django REST API, Channels, and Celery services.
- `docs/README.md`: documentation index and status.
- `docs/TODO.md`: verified documentation and workflow cleanup backlog.
- `docs/archive/`: historical notes; not authoritative for current operations.
- `.github/agents/`: repository custom agent profiles.
- `.github/workflows/`: only files with workflow extensions recognized by GitHub Actions are executable; `.yml.old` is inactive.








## Working rules








- Start with relevant current documentation, code, and git status. Treat archived implementation reports as historical, not current truth.
- Never put passwords, tokens, private keys, real account credentials, or production connection details in source, docs, prompts, logs, or agent outputs. Use environment variables and secret stores. Avoid using credentials found in old docs; flag them for owner review and rotation.
- Cybersecurity reviews tool scopes, secrets exposure, production risk, and sensitive PRs. Treat its severity/findings as a release gate: stop on critical/high findings, and resolve or obtain a documented owner decision on lower findings before merge/deploy.
- The PR reviewer can approve and merge only if the host exposes those write operations, the change passes the review checklist, cybersecurity has cleared any security-sensitive changes, required checks and branch protections pass, and the release is authorized. Never approve a change you authored or bypass protections.
- For an explicitly designated solo-maintainer repository, the owner may merge their own PR only when a separate PR-reviewer session (not the implementation session) records an explicit pass, reviewer identity, timestamp, findings, and the exact latest head SHA. Any new commit invalidates that review. Cybersecurity clearance for security-sensitive changes must be recorded separately against the same SHA; critical/high findings block release and cannot be waived through this exception. All task-required checks, configured branch-protection checks, and applicable deployment gates must pass; when automated checks are absent, record that and require relevant local verification before merge. Conversations must be resolved, and the owner must record release authorization. The repository owner must maintain the solo designation explicitly; do not infer it from contributor count. GitHub branch protection must be configured to permit this workflow normally (including zero required human approvals when no independent human is available), without bypassing protections. Agents must never submit approval for changes they authored.

- Product scope, priorities, acceptance criteria, docs structure: `product-manager`.
- Frontend UI, Next.js, React, TypeScript: `frontend-engineer`.
- Django APIs, Channels, Celery, backend Python: `backend-engineer`.
- Changes spanning UI/API/contracts or end-to-end flows: `integration-engineer`.
- Threat modeling, auth/secrets/dependency risk review, and permission/safety classification: `cybersecurity-reviewer` (read-only by default).
- Google Drive/OAuth/API integration: `google-integrations`.
- Python packaging, pip/requirements issues: `python-dependencies`.
- Approved release orchestration: `deployment-agent`.
- Pull request review, approval, and eligible merge: `pr-reviewer`.
- Read-only post-deployment verification: `post-shipment-reviewer`.

Specialists provide findings and bounded implementation results to the product manager. The product manager coordinates cross-cutting work and records unresolved decisions in the final summary.
