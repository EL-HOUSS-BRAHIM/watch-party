# Agent PR and release workflow setup

This defines how repository agents participate in pull requests and releases. Profiles describe behavior; GitHub repository settings, app permissions, branch protection, and protected environments enforce actual access.

## Role handoffs

1. **Product manager** defines acceptance criteria and assigns bounded implementation/review tasks.
2. **Implementation specialists** work in their areas and can read relevant repository issues and PRs.
3. **Cybersecurity reviewer** reviews proposed permissions and security-sensitive diffs. It classifies findings and least-privilege needs. Critical/high findings block merge or release until resolved. Lower findings must be fixed or receive a documented repository-owner decision.
4. **PR reviewer** independently reviews the complete diff, status checks, and cybersecurity results. It may approve and merge only when host tools expose the action, release is authorized, and all rules pass. It must not approve its own changes, dismiss blocking reviews, or bypass branch rules.
5. **Deployment agent** may dispatch only the approved protected workflow after PM release authorization and security clearance. When the user explicitly requests Coolify, it may use the Coolify UI only with a reviewed isolated deployment config. It does not deploy by SSH or ad hoc shell.
6. **Post-shipment reviewer** verifies the confirmed commit and deployment using approved read-only evidence and reports health, gaps, and rollback recommendation. It cannot mutate production.

## Least-privilege matrix

| Role | Repository read / PR read | Repository write | Merge / deploy |
|---|---|---|---|
| Product manager | Yes | Existing profile tools can edit working tree; external write only if separately granted | Coordinates; no bypass or automatic deployment authority |
| Implementers and domain specialists | Yes | Working-tree edits in assigned scope | No merge/deploy |
| Cybersecurity reviewer | Yes | No profile edit or execute tools | No merge/deploy |
| PR reviewer | Yes | Review/approval tools only if configured in host | Merge only if separately enabled and all checks/rules pass |
| Deployment agent | Yes | Workflow dispatch only if explicitly configured | Only approved protected workflow, after release gates |
| Post-shipment reviewer | Yes | No profile edit or execute tools | Read-only verification; no rollback/deploy |

## Repository owner setup checklist

- [ ] Choose the canonical deployment provider and add the reviewed active workflow. The repository currently contains no active `.github/workflows/*.yml` or `*.yaml` file; `.yml.old` is inactive.
- [ ] Protect production branches with required reviews, successful required checks, resolved conversations, stale-approval dismissal or approval of the latest push, and no bypass except a documented emergency process. Consider requiring CODEOWNERS for security-sensitive paths.
- [ ] Protect deployment environments with required reviewers, environment-specific secrets, and branch/tag restrictions. Grant only the deployment identity access to the required environment.
- [ ] In GitHub Copilot repository MCP settings, keep default read-only GitHub tools for PR/issue context. Only if automated reviews/merges/dispatch are desired, allowlist the minimum exact write tools needed for those roles. Do not enable all MCP tools for convenience: GitHub says configured tools can act autonomously without another approval prompt.
- [ ] For hosts using `gh`, provide authentication outside the repository using a repository-scoped GitHub App or fine-grained token with only the minimum needed permissions. The PR reviewer needs PR review/merge permissions only if it is expected to write reviews and merge; the deployment agent needs only workflow dispatch/read access and protected-environment authorization. Do not share one broad admin token across agents or put a token in a prompt, `.env`, or committed file. Verify with `gh auth status` without printing credentials.
- [ ] If Copilot approvals are to satisfy branch protection, explicitly enable “Allow Copilot to approve pull requests” and “Allow Copilot approvals to count toward merge requirements” in Copilot Code review settings; otherwise its approval assessment is advisory. Consider limiting approval-counting paths and retaining required human/code-owner review for sensitive changes.
- [ ] Confirm repository/organization policy and billing support the desired Copilot review configuration. Do not treat a custom agent profile as proof that a write permission has been granted.
- [ ] Configure read-only post-deployment evidence (for example, approved health checks or monitoring summaries) without giving the post-shipment reviewer production write credentials.
- [ ] Verify each agent's active model in the host. Profile model requests are not an allowlist enforcement mechanism.

## Current blockers

- No active deployment workflow exists, so deployment cannot yet be executed by the deployment agent.
- The current workspace has `gh` installed but no authenticated GitHub CLI session; GitHub settings could not be inspected or changed in this turn.
- This repository change does not grant GitHub MCP write permissions, turn on Copilot approval counting, or configure branch/environment protection. Those settings must be handled by a repository administrator.
- Until those settings are explicitly configured, agents can inspect PRs and provide findings, but approval, merge, and deployment actions remain unavailable to them.
