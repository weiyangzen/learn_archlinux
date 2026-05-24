# Research: sources/base-system/systemd/.github/ISSUE_TEMPLATE/feature_request.yml

Source group: `group-008407-fea240d93092`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/.github/ISSUE_TEMPLATE/bug_report.yml`

**Purpose**
Defines the GitHub issue form for bug reports in `systemd`, steering reporters toward actionable, upstream-relevant bug submissions.

**Important symbols / configuration**
- `name`, `description`, `labels: ["bug 🐛"]`: classifies new issues as bugs.
- `body` fields capture:
  - `version` (required): explicitly limits support to two most recent major releases and asks for distro package version format.
  - `distro`, `kernel`, `architecture`, `component`: environment + scope metadata.
  - behavior fields (`expected-behaviour`, `unexpected-behaviour`, `steps-to-reproduce`) and logs (`additional-information` with `render: sh`).
- `component` dropdown is multi-select and very broad; inline comment ties it to `.github/advanced-issue-labeler.yml`.

**Dependencies**
- GitHub Issue Forms YAML schema.
- External policy/docs links:
  - `systemd-stable/tags`
  - `systemd.io/CONTRIBUTING#filing-issues`
  - OBS testing repo URL
- Implicit dependency on labeler policy file for component-to-label automation consistency.

**Integration role**
Front door for bug triage quality: enforces version policy, gathers reproducibility data, and supplies structured fields likely consumed by maintainers and labeling automation.

**Risks**
- Drift risk: component list must stay synchronized with labeler policy.
- UX risk: large component list can cause misclassification.
- Policy text may become stale (release/version wording, links).

**Study notes**
- Compare component options with `feature_request.yml`; they are intentionally mirrored.
- Check whether required-ness is sufficient for triage (many diagnostic fields are optional).

---

### `sources/base-system/systemd/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
Repository-level GitHub issue template config controlling fallback behavior and support redirection.

**Important symbols / configuration**
- `blank_issues_enabled: true`: allows free-form issues outside templates.
- `contact_links` to `systemd-devel` mailing list with guidance to ask questions there instead of issues.
- Includes SPDX/license header and editor modeline comments (non-functional for GitHub parsing).

**Dependencies**
- GitHub issue template config schema.
- Freedesktop mailing list URL availability.

**Integration role**
Acts as policy guardrail around templates: keeps issue tracker open while nudging non-bug/support discussion to mailing list.

**Risks**
- Allowing blank issues can reduce structured intake quality.
- If contact link/policy text changes upstream, config can become inconsistent with maintainer expectations.

**Study notes**
- Evaluate whether `blank_issues_enabled` aligns with current maintainer triage capacity.
- Cross-check messaging consistency with CONTRIBUTING docs.

---

### `sources/base-system/systemd/.github/ISSUE_TEMPLATE/feature_request.yml`

**Purpose**
Defines GitHub issue form for RFEs (feature requests), collecting problem/solution framing and component targeting.

**Important symbols / configuration**
- `name`, `description`, `labels: ["RFE 🎁"]`: routes submissions into feature-request lane.
- `component` multi-select dropdown mirrors bug template list (with same sync warning about labeler policy).
- Core RFE prompts:
  - `description` (problem statement),
  - `solution`,
  - `alternatives`.
- Optional `version` field asks reporter to verify against latest upstream release before requesting feature.

**Dependencies**
- GitHub Issue Forms YAML schema.
- Implicit coupling to `.github/advanced-issue-labeler.yml`.
- Release-awareness expectation (reporter checks latest systemd).

**Integration role**
Standardizes enhancement requests for prioritization and design discussion, while encouraging duplicate/obsolete request reduction via version check.

**Risks**
- Component-list drift with labeler policy (same as bug template).
- All fields optional may lower submission quality/decisionability.
- Duplicate list maintenance across bug/RFE templates increases update overhead.

**Study notes**
- Candidate refactor: generate shared component list to avoid manual duplication.
- Review whether some RFE fields should be required for better triage quality.

