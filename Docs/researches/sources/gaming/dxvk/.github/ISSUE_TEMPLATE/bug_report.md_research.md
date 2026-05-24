# Research: sources/gaming/dxvk/.github/ISSUE_TEMPLATE/bug_report.md

Source group: `group-017787-8aee576934f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/.github/ISSUE_TEMPLATE/bug_report.md`

**Purpose**
Defines the structured GitHub issue form for bug reports (crashes, rendering issues), guiding reporters to provide reproducible diagnostics.

**Important symbols / configuration**
- YAML front matter:
  - `name: Bug report`
  - `about: Report crashes, rendering issues etc.`
  - empty defaults for `title`, `labels`, `assignees`
- Required info blocks in body:
  - Software info (game, settings, mods)
  - System info (`GPU`, `Driver`, `Wine version`, `DXVK version`)
  - Apitrace link section
  - Log collection instructions for Proton, Wine, and Windows DXVK logs

**Dependencies**
- GitHub Issue Templates feature (`.github/ISSUE_TEMPLATE`)
- External docs/pages referenced:
  - DXVK wiki Windows page
  - DXVK wiki apitrace instructions
- User ability to generate Proton/Wine logs

**Integration role**
Primary intake contract for bug triage quality. Standardizes data needed for maintainers to reproduce/diagnose graphics and runtime issues across Linux/Wine/Proton/Windows usage paths.

**Risks**
- Empty `labels`/`assignees` means no automatic routing/tagging.
- Template relies on user compliance; incomplete submissions can still occur.
- External wiki links can drift or become outdated, reducing guidance quality.

**Study notes**
- Strong emphasis on reproducibility artifacts (logs + apitrace) indicates maintainer workflow is evidence-driven.
- Cross-platform diagnostic instructions suggest mixed native Windows and Wine/Proton support expectations.

---

## FILE: `sources/gaming/dxvk/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
Repo-level issue-template behavior control.

**Important symbols / configuration**
- `blank_issues_enabled: false`

**Dependencies**
- GitHub repository issue-template configuration parser.

**Integration role**
Forces users to pick a defined template instead of opening unstructured blank issues, improving consistency and triage hygiene.

**Risks**
- If templates are too rigid or incomplete, users may misclassify issues.
- May discourage edge-case reports if no suitable template exists.

**Study notes**
- Works in tandem with `bug_report.md` and `other.md` to channel intake into predefined paths.

---

## FILE: `sources/gaming/dxvk/.github/ISSUE_TEMPLATE/other.md`

**Purpose**
Catch-all template for non-bug discussions (questions, feature requests, etc.), while explicitly excluding bug reporting.

**Important symbols / configuration**
- YAML front matter:
  - `name: Other`
  - `about: Questions, feature requests etc.`
  - empty `title`, `labels`, `assignees`
- Inline HTML comment:
  - directs users not to report bugs here and to use Bug report template.

**Dependencies**
- GitHub Issue Templates mechanism.
- Behavioral dependency on users reading template guidance.

**Integration role**
Secondary intake lane to separate discussion/requests from actionable bug diagnostics, reducing noise in bug triage.

**Risks**
- No auto-labeling/assignment may still require manual triage.
- “Other” can become a broad bucket and attract misfiled bug reports despite warning comment.

**Study notes**
- Minimal body suggests intentional low-friction path for non-bug communication, balanced by the explicit bug-template redirect.

