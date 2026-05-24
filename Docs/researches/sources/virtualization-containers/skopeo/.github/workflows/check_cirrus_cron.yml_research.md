# Research: sources/virtualization-containers/skopeo/.github/workflows/check_cirrus_cron.yml

Source group: `group-037203-4fdfb1fe3cd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/.github/workflows/check_cirrus_cron.yml`

**Purpose**
- Scheduled health-check workflow for Cirrus CI cron jobs, with manual trigger support for debugging.
- Delegates actual logic to a reusable workflow in `containers/podman`.

**Important symbols / configuration**
- Trigger:
  - `schedule`: `03 03 * * 1-5` (weekdays, 03:03).
  - `workflow_dispatch` enabled.
- Job:
  - `call_cron_failures` uses `containers/podman/.github/workflows/check_cirrus_cron.yml@main`.
- Secrets passed explicitly:
  - `SECRET_CIRRUS_API_KEY`
  - SMTP/mail settings: `ACTION_MAIL_SERVER`, `ACTION_MAIL_USERNAME`, `ACTION_MAIL_PASSWORD`, `ACTION_MAIL_SENDER`.

**Dependencies**
- External reusable workflow in Podman repo (`@main` ref).
- Cirrus API key and outbound mail credentials in repository/org secrets.
- GitHub Actions reusable workflow feature.

**Integration role**
- Keeps Skopeo’s CI-monitoring behavior aligned with Podman’s central workflow logic.
- Acts as a thin wrapper carrying repo-specific schedule and secret wiring.

**Risks**
- `@main` pin is mutable; upstream changes can alter behavior without local diff.
- Secret misconfiguration breaks alerting/monitoring silently or partially.
- Schedule timing assumes Cirrus job completion window; drift can cause false positives/late detection.

**Study notes**
- Compare with Podman source workflow for exact failure criteria and notification behavior.
- Check whether secret names are standardized org-wide or repo-local overrides.

---

## `sources/virtualization-containers/skopeo/.github/workflows/issue_pr_lock.yml`

**Purpose**
- Automates locking of closed issue/PR discussions on a daily schedule; supports manual run.

**Important symbols / configuration**
- Trigger:
  - `schedule`: `0 0 * * *` (daily midnight UTC in GitHub cron semantics).
  - `workflow_dispatch` enabled.
- Job:
  - `closed_issue_discussion_lock` uses `containers/podman/.github/workflows/issue_pr_lock.yml@main`.
- `secrets: inherit` passes all caller-available secrets.
- Explicit permissions:
  - `contents: read`
  - `issues: write`
  - `pull-requests: write`

**Dependencies**
- External reusable workflow from Podman (`@main`).
- GitHub token/permissions model and inherited secrets availability.

**Integration role**
- Centralizes policy implementation in Podman while letting Skopeo opt in with minimal config.
- Permissions are scoped for issue/PR moderation actions.

**Risks**
- Mutable upstream dependency (`@main`) can change lock policy unexpectedly.
- `secrets: inherit` broadens secret exposure surface to reusable workflow context.
- Cron-only automation can conflict with maintainers’ expectations if lock policy is aggressive.

**Study notes**
- Review upstream lock criteria (age, labels, exceptions) in Podman workflow.
- Evaluate whether inheriting all secrets is necessary versus explicit secret mapping.

---

## `sources/virtualization-containers/skopeo/.github/workflows/stale.yml`

**Purpose**
- Marks inactive issues/PRs as stale and eventually closes them via `actions/stale`.

**Important symbols / configuration**
- Workflow name: `Mark stale issues and pull requests`.
- Trigger:
  - `schedule`: `0 0 * * *` (daily).
- Permissions:
  - Top-level: `contents: read`.
  - Job-level (`stale`): `issues: write`, `pull-requests: write`.
- Action:
  - `actions/stale@v10`.
- Key knobs:
  - `days-before-stale: 30`
  - `days-before-close: 365`
  - `remove-stale-when-updated: true`
  - Labels: `stale-issue`, `stale-pr`
  - Messages for stale issue/PR reminders.

**Dependencies**
- Third-party-maintained GitHub Action (`actions/stale`).
- Default `GITHUB_TOKEN` (`repo-token: ${{ secrets.GITHUB_TOKEN }}`).

**Integration role**
- Repo hygiene automation to reduce long-idle backlog while preserving long closure grace period (1 year).

**Risks**
- `@v10` is major-pinned, not immutable SHA; upstream patch changes can affect behavior.
- Broad stale labeling may create maintainer/user friction if triage exceptions are not encoded.
- Daily runs at scale can cause noisy notifications if many dormant threads exist.

**Study notes**
- Confirm whether exemption labels/milestones are intentionally omitted.
- Consider SHA pinning for stronger supply-chain predictability if repo policy requires it.

