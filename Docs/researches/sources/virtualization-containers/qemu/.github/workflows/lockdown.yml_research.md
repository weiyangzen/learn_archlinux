# Research: sources/virtualization-containers/qemu/.github/workflows/lockdown.yml

Source group: `group-036052-3685fb32a9f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/.github/workflows/lockdown.yml`

### Purpose
Implements an automated “read-only mirror” policy on GitHub by immediately handling newly opened pull requests with a bot comment, then locking and closing them.

### Important Symbols / Configuration
- `name: 'Repo Lockdown'`: Workflow label shown in GitHub Actions UI.
- `on.pull_request_target.types: opened`: Triggers only when a PR is opened (not edited/synchronized).
- `permissions.pull-requests: write`: Grants the job permission to comment, close, and lock PRs.
- `jobs.action.runs-on: ubuntu-latest`: Standard hosted runner; no repo checkout needed.
- `uses: dessant/repo-lockdown@v2`: Third-party action providing moderation behavior.
- `with.pr-comment`: Multi-line contributor-facing message explaining:
  - This repo is a read-only mirror.
  - Canonical repo is on GitLab.
  - Contribution guidance is on qemu.org.
- `with.lock-pr: true`, `with.close-pr: true`: Enforces closure + lock after posting message.

### Dependencies
- External GitHub Action: `dessant/repo-lockdown@v2`.
- GitHub Actions event model (`pull_request_target`) and pull request write permissions.

### Integration Role
Acts as governance/triage automation for mirror maintenance:
- Prevents maintainers from manually handling misdirected GitHub PRs.
- Redirects contributors to official contribution channels.
- Preserves issue/PR hygiene in a mirror-only repository.

### Risks
- `pull_request_target` runs with elevated context relative to `pull_request`; generally safe here since no untrusted code is checked out/executed.
- Dependency pinning risk: action is version-tag pinned (`v2`) not commit SHA pinned (supply-chain hardening opportunity).
- Typo in comment text (`repostories`) could reduce polish.
- Auto-locking can feel abrupt; may reduce contributor goodwill if message is not kept clear/current.

### Study Notes
- Good example of mirror-repo policy enforcement via CI.
- Key design choice: combine educational messaging (`pr-comment`) with hard enforcement (`close` + `lock`).
- If auditing similar workflows, verify minimal permissions and prefer SHA pinning for third-party actions.

