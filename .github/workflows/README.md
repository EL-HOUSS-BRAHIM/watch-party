# GitHub Actions status

There are currently no active GitHub Actions workflow files in this directory. `deploy.yml.old` is retained as an inactive historical file; GitHub Actions does not run it as a workflow.

Older copies of this document described production, staging, rollback, and cleanup workflows that are not present in the repository. Do not use those instructions to deploy.

## Next step

The repository owner should decide which CI checks and deployment workflows are required, then add and review the corresponding active files (for example `*.yml` or `*.yaml`). Until that decision is made, run checks locally using the package scripts and follow the confirmed provider's deployment process.

Track this decision in [the documentation backlog](../../docs/TODO.md). See [the documentation index](../../docs/README.md) for project guidance.
