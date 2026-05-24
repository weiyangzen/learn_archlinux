# Research: sources/input/xkeyboard-config/.gitlab/issue_templates/Feature Request.md

Source group: `group-022796-d2dd60af3293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/xkeyboard-config/.gitlab/issue_templates/Default.md`

**Purpose**
- Default GitLab issue template for bug/problem reports in `xkeyboard-config`.
- Forces reporters to provide environment, keyboard configuration, repro steps, and expected vs actual behavior.

**Important symbols / structure**
- Markdown section headers: `# Your setup`, `# Description of Problem`, `# How Reproducible`, `# Additional Info`.
- Required environment fields:
  - OS/version (hint: `/etc/os-release`)
  - Desktop environment
  - `xkeyboard-config` or `xkb-data` package version
  - Keyboard model/layout/variants/options
- Repro format scaffolding:
  - Numbered `Steps to Reproduce`
  - `Actual Results` vs `Expected Results`
- HTML comments (`<!-- ... -->`) provide hidden guidance to reporters.

**Dependencies**
- GitLab issue-template mechanism (`.gitlab/issue_templates` path conventions).
- Reporter access to system/package metadata (external to repo, but operationally required).

**Integration role**
- Front door for triage quality: standardizes bug intake so maintainers can reproduce XKB issues.
- Complements feature template by separating defect reporting from enhancement requests.

**Risks / gaps**
- Strongly relies on user discipline (“please fill in” placeholders can be ignored).
- No explicit prompt for locale/input method stack details beyond DE, which may matter for keyboard issues.
- No required attachment schema; logs may be omitted or inconsistent.

**Study notes**
- This is process infrastructure, not runtime code.
- Useful signal: the project treats exact keyboard model/layout/options as first-class debugging inputs.
- If researching maintainer workflow, pair with contribution docs and issue triage patterns.

---

### FILE: `sources/input/xkeyboard-config/.gitlab/issue_templates/Feature Request.md`

**Purpose**
- GitLab template for proposing new layouts/features, with explicit acceptance constraints.
- Encourages merge requests and evidence-backed rationale before maintainers invest effort.

**Important symbols / structure**
- Core sections: `# Description`, `# Rationale for the inclusion in this project`, `# Checklist`.
- Embedded policy text in comments:
  - Official-standard layouts favored.
  - Experimental/personal layouts generally rejected.
  - Must demonstrate popularity/utility with neutral, accessible evidence.
- Checklist gates:
  - Confirms guideline reading.
  - Sets expectation that acceptance/deadline is not guaranteed.
  - Requires evidentiary justification.
- Link references:
  - `[general guidelines]`
  - `[no-experimental]` anchored section in project docs.

**Dependencies**
- GitLab issue-template rendering.
- External documentation URLs (`xkeyboard-config.freedesktop.org`) for policy grounding.

**Integration role**
- Policy-enforcement at intake: shifts quality control left by requiring justification and alignment with project scope.
- Reduces ambiguous “please add X” requests and gives maintainers auditable acceptance criteria.

**Risks / gaps**
- Checklist is self-attested; low-friction bypass possible.
- External links can drift or become unavailable, weakening template guidance.
- “Popularity” evidence criteria may still be interpreted inconsistently across requests.

**Study notes**
- Captures governance model: conservative inclusion strategy, resource-constrained maintenance, standards-driven scope.
- For broader repository research, this file is a key artifact for understanding contributor expectations and rejection rationale.

