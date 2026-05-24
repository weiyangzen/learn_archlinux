# Research: sources/virtualization-containers/libvirt/.github/workflows/lockdown.yml

Source group: `group-029525-9c321fb3fcaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/.github/workflows/lockdown.yml`

### Purpose
Automates immediate moderation of new GitHub issues and PRs in this repo mirror by posting guidance, then closing and locking threads. It enforces that contribution/reporting happens on upstream GitLab and the libvirt mailing-list workflow.

### Important Symbols / Configuration
- Workflow name: `Repo Lockdown`
- Trigger events:
  - `issues` with `types: opened`
  - `pull_request_target` with `types: opened`
- Permissions:
  - `pull-requests: write`
  - `issues: write`
- Single job `action` on `ubuntu-latest`
- Action dependency: `dessant/repo-lockdown@v2`
- Key inputs:
  - `issue-comment` and `pr-comment`: explanatory redirect text
  - `lock-issue: true`, `close-issue: true`
  - `lock-pr: true`, `close-pr: true`

### Dependencies
- External GitHub Action: `dessant/repo-lockdown@v2`
- GitHub Actions runtime/event system
- Repo must allow workflow to write to issues/PRs for lock/close/comment operations.

### Integration Role
Acts as governance/triage guardrail for a read-only mirror. It prevents duplicated or untracked discussion on GitHub and funnels users to canonical channels:
- Bug reports: GitLab issues URL
- Patches/review: libvirt submitting-patches process (mailing list)

### Risks / Caveats
- `pull_request_target` runs in base-repo context; here it’s low-complexity (single trusted action), but still a sensitive trigger class in general.
- Using `@v2` tag (not pinned commit SHA) has supply-chain/update drift risk.
- If upstream contribution process changes, hardcoded links/messages can become stale.
- Could frustrate contributors who do not read bot comments before closure; no grace period.

### Study Notes
- This is policy-as-code for mirror hygiene, not CI/build logic.
- Good example of minimal-permission moderation workflow.
- For stronger security posture, consider pinning action by full SHA and periodically reviewing message accuracy.

