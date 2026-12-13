# Watch Party custom agents

These repository profiles follow GitHub's Markdown/YAML custom agent format. The product manager is the lead coordinator. Delegate a clear scope to specialists and have the product manager check the combined result.

## Roles

| Agent | Focus | Access |
|---|---|---|
| `product-manager` | Requirements, priorities, task routing, acceptance criteria, final review | Broad repository tools and agent delegation |
| `frontend-engineer` | Next.js, React, TypeScript, UI and client tests | Read, search, edit, execute |
| `backend-engineer` | Django, DRF, Channels, Celery and backend tests | Read, search, edit, execute |
| `integration-engineer` | Cross-stack flows, API contracts, integration tests | Read, search, edit, execute |
| `cybersecurity-reviewer` | Threat modeling and security review | Read-only plus web research |
| `google-integrations` | Google Drive APIs, OAuth and Google client configuration | Read, search, edit, execute, web |
| `python-dependencies` | pip, Python packaging and requirements hygiene | Read, search, edit, execute, web |
| `deployment-agent` | Release checks and approved workflow dispatch | Workflow files/PRs plus `gh`; write depends on host credentials and protected environments |
| `pr-reviewer` | Independent PR review; conditional approve/merge | PRs plus `gh`; write actions require explicit host credentials and repository rules |
| `post-shipment-reviewer` | Read-only verification after a confirmed deployment | Read-only |

## Model and authority

Every profile requests `gpt-6-luna`, corresponding to the requested GPT-6 Luna model. GitHub documents a `model` field, but the host decides which models are available and may ignore an unsupported value. GitHub Copilot custom agents cannot enforce a model allowlist across every surface. Verify model selection in the active host before work; repository prompts are guidance, not runtime enforcement.

Every agent profile includes repository-scoped GitHub tools for issue and PR context. GitHub MCP access is read-only by default. The PR reviewer and deployment agent also support `gh` CLI operations, but only when their host has an authenticated, appropriately scoped login. The agent profile cannot grant the CLI credentials or GitHub write, merge, workflow dispatch, production, or environment permissions. Never put a PAT or token in this repository. Repository/organization administrators must configure any additional host-side tools and permissions. GitHub warns that configured MCP tools can run autonomously without another approval prompt, so allowlist only the exact operations needed. The product manager's “lead” role does not override those controls.

Cybersecurity reviews proposed tool and service permissions, classifies risk, and clears security-sensitive PRs/releases. High or critical findings block merge/deploy until fixed; lower findings need resolution or an explicit owner decision. The PR reviewer independently evaluates the change and may approve/merge only through available, explicitly granted tools and after branch protections pass. Never self-approve or bypass rules. The deployment agent may dispatch only an approved protected workflow after PM release authorization and security clearance. The post-shipment reviewer is read-only and reports evidence and rollback recommendations.

Current limitations: this workspace's `gh` CLI is installed but unauthenticated, and this repository has no active GitHub Actions workflow files. The deployment agent cannot deploy until the owner chooses/configures an approved workflow and the agent host receives narrowly scoped credentials. GitHub MCP write access and Copilot approval settings are external repository settings; these profile files do not change them. See [the agent workflow setup checklist](../../docs/agent-workflow-setup.md).

## Working pattern

1. Product manager turns the request into scope, acceptance criteria, and bounded work.
2. Delegate independent pieces to the relevant specialist; avoid concurrent edits to shared files.
3. Specialists can read relevant PRs and report assumptions, files changed, and checks actually performed.
4. Cybersecurity reviews risky permissions and security-sensitive changes; PR reviewer reviews the complete diff and gate evidence.
5. PR reviewer approves/merges only when authorized host tools and all checks/rules allow it.
6. After a confirmed release, deployment agent hands off to the read-only post-shipment reviewer.

See [`AGENTS.md`](../../AGENTS.md) for repository-wide model and safety instructions.
