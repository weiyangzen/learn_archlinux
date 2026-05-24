# Research: sources/virtualization-containers/buildah/.github/workflows/check_cirrus_cron.yml

Source group: `group-027242-745241824286`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/.github/workflows/assign.yml`
**Purpose**
- Auto-assigns an issue commenter when the comment contains `/assign`.

**Important symbols/config**
- Trigger: `issue_comment` with `types: [created]`.
- Job guard: `if: "!github.event.issue.pull_request && contains(github.event.comment.body, '/assign')"`.
- Env wiring: `GH_TOKEN`, `REPO`, `ISSUE_NUMBER`, `COMMENTER`.
- Uses `gh issue view` to count assignees, then `gh api .../issues/{n}/assignees -X POST -f "assignees[]=${COMMENTER}"`.

**Dependencies**
- GitHub CLI (`gh`) on runner.
- `secrets.GITHUB_TOKEN` with `issues: write`.

**Integration role**
- Lightweight triage automation for issue ownership without maintainers manually assigning.

**Risks**
- `contains('/assign')` can match incidental text, not strict command parsing.
- Any issue commenter can trigger assignment attempt; may fail for users not assignable.
- Both branches effectively perform the same assign API call, so the assignee-count split is mostly messaging.

**Study notes**
- Compare with stricter slash-command parsing patterns if false positives become noisy.
- Check whether assignment permissions/policy in repo settings affects reliability.

---

### `sources/virtualization-containers/buildah/.github/workflows/check_cirrus_cron.yml`
**Purpose**
- Scheduled check for Cirrus CI cron failures via a reusable workflow.

**Important symbols/config**
- Trigger: weekday cron `03 03 * * 1-5` plus `workflow_dispatch`.
- Reusable workflow call: `uses: containers/podman/.github/workflows/check_cirrus_cron.yml@main`.
- Explicit secret pass-through for Cirrus API and mail settings.

**Dependencies**
- External reusable workflow in `containers/podman` `main`.
- Required secrets: `SECRET_CIRRUS_API_KEY`, mail server/auth/sender values.

**Integration role**
- Delegates failure detection/notification logic to shared upstream automation.

**Risks**
- Pinning to `@main` introduces behavior drift risk from upstream changes.
- Missing/invalid secrets will break notification path.

**Study notes**
- If stability is critical, pin to a commit SHA instead of `main`.
- Confirm cron timing still matches actual Cirrus completion windows.

---

### `sources/virtualization-containers/buildah/.github/workflows/issue_pr_lock.yml`
**Purpose**
- Periodically locks closed issue/PR discussions using shared policy.

**Important symbols/config**
- Trigger: daily cron `0 0 * * *` plus `workflow_dispatch`.
- Reusable workflow call: `uses: containers/podman/.github/workflows/issue_pr_lock.yml@main`.
- `secrets: inherit`.
- Permissions: `contents: read`, `issues: write`, `pull-requests: write`.

**Dependencies**
- Upstream Podman reusable workflow and its expected secret/permission model.

**Integration role**
- Centralizes moderation hygiene by reusing cross-repo locking rules.

**Risks**
- Upstream workflow changes can alter behavior unexpectedly (`@main` drift).
- Overly aggressive lock policy (defined upstream) could reduce useful follow-up discussion.

**Study notes**
- Review upstream lock criteria and exemption labels periodically.
- Consider SHA pinning if reproducibility is required.

---

### `sources/virtualization-containers/buildah/.github/workflows/pr.yml`
**Purpose**
- Validates PR commit message subject length.

**Important symbols/config**
- Trigger: `pull_request`.
- Step 1: `tim-actions/get-pr-commits@...` collects commits.
- Step 2: `tim-actions/commit-message-checker-with-regex@...` enforces pattern.
- Regex: `^.{0,72}(\n.*)*$` with error `Subject too long (max 72)`.
- Skip condition: does not run checker for branches containing `renovate/`.

**Dependencies**
- Two third-party actions pinned by commit SHA.
- `GITHUB_TOKEN` for commit retrieval.

**Integration role**
- Enforces commit hygiene/consistency in PR workflow, with bot-branch exception.

**Risks**
- Regex enforces first-line length only; other formatting conventions are not checked.
- Renovate bypass may allow nonconforming messages for automated updates.

**Study notes**
- If policy expands, add checks for imperative mood, ticket refs, or body formatting.
- Keeping SHA-pinned actions is good supply-chain practice; monitor for upstream advisories.

---

### `sources/virtualization-containers/buildah/.github/workflows/stale.yml`
**Purpose**
- Marks inactive issues/PRs stale and eventually closes them.

**Important symbols/config**
- Trigger: daily cron `0 0 * * *`.
- Action: `actions/stale@v10`.
- Stale after `30` days; close after `365` days.
- Labels/messages:
  - Issues: `stale-issue`
  - PRs: `stale-pr`
- `remove-stale-when-updated: true`.

**Dependencies**
- `actions/stale` behavior/version.
- `secrets.GITHUB_TOKEN`.
- Permissions: `issues: write`, `pull-requests: write`.

**Integration role**
- Backlog maintenance automation to keep tracker current with low manual effort.

**Risks**
- Long-tail but valid work can be auto-closed if maintainers/users miss stale notifications.
- Label/message policy impacts contributor experience.

**Study notes**
- Tune stale/close windows based on repo response cadence.
- Consider exemption labels for strategic or complex long-running items.

