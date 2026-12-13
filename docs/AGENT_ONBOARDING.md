# Watch Party agent onboarding

This is a secret-free orientation for coding agents and contributors. Follow the repository [AGENTS.md](../AGENTS.md) for shared rules and [agent profiles](../.github/agents/README.md) for role responsibilities.

## Project snapshot

- Monorepo with a Next.js/React/TypeScript frontend in `frontend/` and Django REST backend in `backend/`.
- Backend supports realtime features with Channels and background jobs with Celery.
- PostgreSQL and Redis-compatible services are used by the backend. Google Drive integration is an optional product integration.
- Deployment manifests and guides in the repository reflect multiple historical approaches; confirm the current provider and environment before operational changes.

## Before starting a task

1. Read the root `README.md`, relevant package/requirements manifests, and the current docs index.
2. Check `git status` and preserve existing user changes.
3. Identify the owning specialist from `.github/agents/README.md`; have the product manager coordinate cross-cutting tasks. All roles can read repository PR context; approval, merge, and deployment depend on host-side permissions.
4. Verify the active model in the host. The profiles request GPT-6 Luna, but model selection depends on platform and account availability.
5. Keep credentials and production access details out of files and conversation. Use only approved local development configuration and secret stores.

## Development commands

Use commands from the manifests and maintained local setup guide. Common entry points include:

- Frontend: `cd frontend` then `npm run dev`, `npm run lint`, `npm test`, or `npm run build`.
- Backend: create a virtual environment, install from `backend/requirements/development.txt`, then run Django management commands from `backend/`.
- Services: use the checked-in development Compose configuration where suitable; do not point local tasks at production data.

Check each package's README and settings before assuming ports, environment variables, or service names. Example env files are templates, not places for real values.

## Boundaries and handoff

- Do not use old account details or server addresses quoted in archived documents. If any may be real, report them for owner review and rotation.
- Do not deploy, merge, alter hosted settings, or access production unless directly requested and permitted by the host's controls.
- At handoff, state the files changed, important decisions, checks actually run, and unresolved risks or owner decisions.

See [the docs index](README.md) for maintained guides and [the backlog](TODO.md) for verified documentation cleanup tasks.
