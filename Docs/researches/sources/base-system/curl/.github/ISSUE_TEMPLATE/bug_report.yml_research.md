# Research: sources/base-system/curl/.github/ISSUE_TEMPLATE/bug_report.yml

Source group: `group-001308-aab68f733048`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/curl/.github/ISSUE_TEMPLATE/bug_report.yml`

**Purpose**
- Defines the GitHub Issue Form for code-related curl/libcurl bug reports.
- Guides reporters toward actionable diagnostics while diverting questions/security reports elsewhere.

**Important symbols / configuration**
- `name`, `description`: issue type metadata shown in GitHub UI.
- Intro markdown explicitly routes:
  - questions to mailing lists,
  - security issues to HackerOne.
- Form fields:
  - `reproducer` (optional),
  - `expected-behaviour` (optional),
  - `version` (required, asks for `curl -V`),
  - `os` (required, asks for `uname -a` on Unix).

**Dependencies**
- GitHub Issue Forms YAML schema (`body`, `type`, `attributes`, `validations`).
- External URLs (`curl.se/mail`, `hackerone.com/curl`) for triage routing.

**Integration role**
- Works with repo-level issue template config to enforce structured bug intake.
- Improves maintainer triage quality by requiring version/OS data.

**Risks**
- Optional reproducer/expected fields can reduce report reproducibility.
- Hardcoded placeholder version (`8.18.0`) can become stale and mildly misleading.
- If external links change, routing guidance degrades.

**Study notes**
- This template encodes project governance: bug tracker for bugs only, not support/security.
- Required environment metadata is minimal but high-value for debugging.

---

### FILE: `sources/base-system/curl/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
- Configures global GitHub issue behavior and non-issue support paths.

**Important symbols / configuration**
- `blank_issues_enabled: false`: prevents freeform issue submission.
- `contact_links`: exposes four alternatives:
  - GitHub Discussions,
  - curl mailing lists,
  - commercial support page,
  - feature-request direction (mailing list).

**Dependencies**
- GitHub issue-template config schema.
- External curl infrastructure URLs (`curl.se/*`) and GitHub Discussions.

**Integration role**
- Complements specific templates by funneling users into correct channels.
- Reduces tracker noise (questions/feature requests/support requests).

**Risks**
- Over-reliance on external links; outdated links break support routing.
- Disabling blank issues may block edge-case reports that don’t fit templates.

**Study notes**
- Shows intentional channel separation: bugs in issues, broader discussion/support elsewhere.
- Feature requests are deliberately moved off issue tracker.

---

### FILE: `sources/base-system/curl/.github/ISSUE_TEMPLATE/docs.yml`

**Purpose**
- Defines a dedicated issue form for documentation defects (typos/errors/mistakes).

**Important symbols / configuration**
- `labels: documentation`: auto-tags submitted issues for docs triage.
- Required fields:
  - `source`: demands precise doc identifier (function/URL/version),
  - `problem`: captures the actual defect description.
- Intro text routes general questions to mailing lists.

**Dependencies**
- GitHub Issue Forms schema.
- Mailing-list URL for off-topic redirection.

**Integration role**
- Separates documentation bugs from code bugs while keeping structured reports.
- Auto-labeling integrates with maintainer filtering/workflows.

**Risks**
- No explicit field for suggested fix or reproduction context; may increase follow-up cycles.
- If users misclassify issue type, docs/code triage boundary still needs manual correction.

**Study notes**
- Strongly optimized for traceability of doc source, which is critical in multi-version docs ecosystems.
- Minimal field set balances reporter friction vs. triage quality.

