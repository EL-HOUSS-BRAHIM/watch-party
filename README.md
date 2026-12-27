# Watch Party

Watch Party is a full-stack synchronized video watching application. This monorepo contains a Next.js frontend and Django backend, with realtime and background task support.

## Repository layout

| Path | Purpose |
|---|---|
| `frontend/` | Next.js, React, and TypeScript web application |
| `backend/` | Django REST API, Channels, and Celery |
| `docs/` | Maintained project guides and historical notes |
| `.github/agents/` | Repository-specific custom agent profiles |
| `.github/workflows/` | GitHub Actions workflows (currently no active workflow files) |
| `docker-compose.yaml` | Root default Compose entry point for Coolify; includes the home-lab stack |
| `docker-compose.yml` | AWS-oriented production Compose stack; select explicitly when needed |
| `docker-compose.dev.yml` | Local development service definitions |
| `docker-compose.coolify.yml` | Isolated Coolify home-lab deployment stack |
| `render.yaml` | Render service blueprint |

## Local development

Use the checked-in example environment files as templates, and provide local-only values. Never commit `.env`, tokens, OAuth secrets, or production connection strings.

### Backend

Requirements include Python and local PostgreSQL/Redis-compatible services. From the repository root:

```bash
cd backend
python -m venv .venv
# Activate the virtual environment for your shell
python -m pip install -r requirements/development.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Configure `.env` for local services before starting Django. Do not copy production settings or credentials into local files.

### Frontend

Requirements: Node.js and npm. From the repository root:

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Set the local backend URL in `.env.local` if it differs from the frontend's configured default.

## Common checks

```bash
cd frontend && npm run lint
cd frontend && npm test
cd frontend && npm run build
cd backend && python manage.py check
```

Run commands from each package's directory and consult the package scripts/requirements for current details.

## Deployment and operations

The repository contains Render, Vercel, Docker Compose, Coolify home-lab, and historical AWS/Lightsail deployment material. Coolify uses the root `docker-compose.yaml`, which includes `docker-compose.coolify.yml`; keep the home-lab services and their settings in that dedicated file. Set required values in Coolify and verify frontend/API domains, secrets, persistence, and health checks before deployment. Docker Compose commands without `-f` now select the Coolify wrapper. To use another stack, pass its file explicitly, for example `docker compose -f docker-compose.yml config` for the AWS-oriented stack or `docker compose -f docker-compose.dev.yml config` for development. The checked-in `.github/workflows/` currently has no active workflow files.

Start with [the deployment overview](docs/DEPLOYMENT_VERCEL_RENDER.md), [documentation index](docs/README.md), and the relevant checked-in manifests. Production access, deployment, and secret changes must follow the repository owner's approved process.

## Agents and contribution guidance

Read [AGENTS.md](AGENTS.md) for repository-wide rules, [agent roles](.github/agents/README.md) for the product manager and nine specialists, [PR/release gates](docs/agent-workflow-setup.md), and [agent onboarding](docs/AGENT_ONBOARDING.md) before delegating work.

The agent profiles request GPT-6 Luna. The host must support and select that model; repository files cannot guarantee model enforcement on every GitHub/Codex surface.

## Documentation and backlog

- [Documentation index](docs/README.md)
- [Verified documentation and workflow backlog](docs/TODO.md)
- [Historical archive](docs/archive/)

Archived implementation reports are retained for reference and should not be treated as current operational instructions.
