# Research: sources/desktop/gnome-shell/.gitlab/issue_templates/Feature.md

Source group: `group-010200-1b952eb4f28e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/.gitlab/issue_templates/Bug.md`

**Purpose**
- GitLab issue template for GNOME Shell bug reports.
- Forces reporters to provide reproducibility and environment details before triage.

**Important symbols / configuration**
- Section prompts: `Affected version`, `Bug summary`, `Steps to reproduce`, `What happened`, `What did you expect to happen`, `Relevant logs, screenshots, screencasts etc.`
- Embedded guidance links:
  - GNOME Shell reporting guide (`README` reporting section)
  - GNOME release calendar (supported versions)
  - GNOME handbook stack trace instructions
- Explicit extension-isolation guidance: disable extensions and restart session.
- Auto-label command at end: `/label ~"1. Bug"`.

**Dependencies**
- GitLab issue templates feature under `.gitlab/issue_templates/`.
- GitLab quick-action parser for `/label`.
- External docs/URLs for reporting and stack-trace collection.

**Integration role**
- Standardizes incoming bug reports for maintainers.
- Improves triage quality by requiring OS/session/version context and crash diagnostics.
- Applies a consistent issue taxonomy via `1. Bug` label.

**Risks**
- If linked docs move, instructions degrade.
- Reporter non-compliance is still possible (template cannot enforce completeness).
- Label naming drift (`1. Bug`) could break taxonomy consistency if project labels change.

**Study notes**
- Template is comment-heavy; rendered issue body stays clean while preserving contributor guidance.
- Restart requirement after disabling extensions is a key diagnostic guardrail.
- Crash handling expectation includes debug symbols for GNOME Shell and Mutter.

---

## `sources/desktop/gnome-shell/.gitlab/issue_templates/Feature.md`

**Purpose**
- GitLab issue template for feature requests/enhancements.
- Collects concise problem statement plus proposed behavior/design hints.

**Important symbols / configuration**
- Section prompts: `Feature summary`, `How would you like it to work`, `Relevant links, screenshots, screencasts etc.`
- Includes link to reporting guidance at top.
- Auto-label command at end: `/label ~"1. Feature"`.

**Dependencies**
- GitLab issue template mechanism.
- GitLab quick-action `/label`.
- Optional external references (mockups, code, comparable desktop behavior).

**Integration role**
- Channels feature discussions into a consistent structure.
- Separates enhancement intake from bug intake through dedicated label and prompt set.
- Helps maintainers assess feasibility by requesting suggested interaction model.

**Risks**
- Top comment references “reporting-bugs” even in feature template; could confuse contributors.
- Request quality may vary if users skip concrete workflow descriptions.
- Label taxonomy coupling (`1. Feature`) can break if labels are renamed/removed.

**Study notes**
- Minimal but focused structure; lower friction than bug template.
- Emphasis is on user capability gap and desired UX, not implementation detail.
- Ends with mandatory label line marker comment to preserve auto-label behavior.

