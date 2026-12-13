# Documentation index

This is the entry point for current Watch Party project guidance. Prefer these maintained documents over historical reports.

## Start here

- [Project overview and local setup](../README.md)
- [Agent onboarding](AGENT_ONBOARDING.md)
- [Agent roles and operating model](../.github/agents/README.md)
- [Agent PR and release workflow setup](agent-workflow-setup.md)
- [Current documentation/workflow backlog](TODO.md)

## Current guides

| Topic | Source of truth |
|---|---|
| Frontend dependencies and commands | `frontend/package.json` |
| Backend dependencies and commands | `backend/requirements/` |
| API contract | `frontend/Watch_Party_API.yaml` and backend schema generation/configuration |
| Deployment overview | [Deployment guide](DEPLOYMENT_VERCEL_RENDER.md), `render.yaml`, and root Docker Compose files; verify provider details against live hosting configuration before operating |
| Backend operations | `backend/docs/INDEX.md` (legacy index; check linked files exist and confirm guidance is current) |
| GitHub Actions | `.github/workflows/`; `.yml.old` files are inactive, and the current directory contains no active workflow file |

## Historical archive

`docs/archive/` contains accumulated implementation notes, past fixes, and superseded guides. These files are retained for context and are not current operational instructions. Confirm facts in source/configuration before relying on them.

`backend/docs/` also contains historical deployment summaries and setup documents. Use its index as a discovery aid only; some entries may be moved or obsolete.

## Documentation rules

- Add or update the canonical guide for a topic and link to it from this index.
- Date and label incident or implementation reports as historical once the work is complete.
- Do not copy credentials, private host access, or personal account details into docs.
- Keep TODOs in [TODO.md](TODO.md) with an owner or role, a concrete next action, and a completion condition. Do not use old reports as an implied backlog.
