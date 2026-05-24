# Research: sources/base-system/util-linux/.github/dependabot.yml

Source group: `group-009221-a041df11c3f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/.github/dependabot.yml`

**Purpose**
- Configures Dependabot for this repository.
- Limits automated dependency update checks to GitHub Actions workflows.

**Important symbols / configuration**
- `version: 2`: Uses Dependabot v2 config schema.
- `updates` entry:
  - `package-ecosystem: github-actions`: Only scans action references in workflow files.
  - `directory: /`: Applies from repo root.
  - `schedule.interval: monthly`: Runs update checks once per month.

**Dependencies**
- Depends on GitHub’s Dependabot service and repository-hosted GitHub Actions workflow files.

**Integration role**
- Keeps CI/CD action versions current with low operational churn (monthly cadence).
- Helps reduce security/staleness risk in workflow dependencies without touching non-Action ecosystems.

**Risks**
- Monthly cadence may delay urgent security updates versus weekly/daily schedules.
- Scope is narrow: no npm/pip/etc. ecosystems are covered by this file.

**Study notes**
- If broader dependency hygiene is desired, add additional `package-ecosystem` blocks.
- Consider tighter cadence or security-specific update strategy for high-sensitivity repos.

---

### `sources/base-system/util-linux/.github/labeler.yml`

**Purpose**
- Defines labeling rule(s), likely for PR classification based on branch patterns.

**Important symbols / configuration**
- `STABLE`: Label name to apply.
- Rule: `base-branch: 'stable/.*'`
  - Regex-like pattern targeting base branches named under `stable/*`.

**Dependencies**
- Intended for use with a labeling automation action/app that reads `.github/labeler.yml` (exact action not shown in provided context).

**Integration role**
- Automates tagging of PRs targeting stable maintenance branches.
- Supports release/maintenance workflow triage and visibility.

**Risks**
- Behavior depends on the specific labeler tool’s pattern semantics; regex support/anchoring can differ by implementation.
- If stable branches don’t follow `stable/<name>` naming, rule won’t trigger.
- Requires the `STABLE` label to exist (or automation that can create it).

**Study notes**
- Verify which labeling action is installed in workflows and confirm `base-branch` syntax compatibility.
- Confirm branch naming conventions and label capitalization consistency across repo governance.

