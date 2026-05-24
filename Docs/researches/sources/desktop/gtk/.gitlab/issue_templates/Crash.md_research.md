# Research: sources/desktop/gtk/.gitlab/issue_templates/Crash.md

Source group: `group-010367-15e0f6d810c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/.gitlab/issue_templates/Bug.md`

**Purpose**
- GitLab issue template for non-crash GTK bugs, structured to enforce reproducibility and environment detail.

**Important symbols / configuration**
- Required reporting blocks: `Steps to reproduce`, `Current behavior`, `Expected outcome`, `Version information`, `Additional information`.
- Strong guidance to reproduce with GTK `demos/` or `tests/`, or provide a small self-contained C example.
- Includes a pointer to GTK Inspector (`Show Details` → `Global` → copy as GitLab markup) for standardized environment metadata.

**Dependencies**
- Process/documentation dependency on `CONTRIBUTING.md` in GTK repo.
- Runtime/debug context dependency on GTK Inspector output.
- Optional evidence dependencies: screenshots/videos and terminal warnings.

**Integration role**
- Sits under `.gitlab/issue_templates`, so it drives reporter input quality directly in GitLab’s “new issue” flow.
- Acts as a triage normalization layer: behavior + repro steps + system matrix.

**Risks**
- Most guidance is in HTML comments; reporters may submit sparse issues if they ignore comments.
- No hard validation of required fields, so incomplete issues still possible.
- Requests many environment details; may increase reporter friction and drop-off.

**Study notes**
- Good example of balancing UX bug evidence (media) with deterministic repro instructions.
- The “video without repro text may be closed” policy is explicit and triage-oriented.
- Useful pattern: point users to tooling that auto-collects diagnostics to reduce ambiguity.

---

### FILE: `sources/desktop/gtk/.gitlab/issue_templates/Crash.md`

**Purpose**
- GitLab issue template specialized for crash reports, emphasizing diagnostics (warnings + backtrace) over UX description.

**Important symbols / configuration**
- Core sections: `Steps to reproduce`, `Version information`, `Warnings`, `Backtrace`.
- Explicit instructions to gather stack traces with GDB and format in fenced code blocks.
- Links both GTK `CONTRIBUTING.md` and GNOME Handbook (issue reporting + stack trace instructions).

**Dependencies**
- Documentation dependencies: GNOME Handbook pages for reporting and stack traces.
- Tooling dependency: GDB (or equivalent) to generate actionable backtraces.
- Repro dependencies: GTK `demos/`/`tests/` or minimal reproducer.

**Integration role**
- Crash-focused intake path in GitLab templates; funnels reports toward debug-ready artifacts for maintainers.
- Complements `Bug.md` by separating generic behavior bugs from failure/termination class issues.

**Risks**
- Missing symbols/debug packages can yield unusable backtraces; template does not enforce symbolized traces.
- Template does not request compositor/windowing/driver details explicitly (less context for graphics-related crashes).
- Self-contained example requested but not strictly constrained (language requirement looser than `Bug.md`).

**Study notes**
- Clear triage maturity: warnings + stack trace are first-class fields.
- Practical markdown hint (triple backticks) prevents formatting loss in pasted traces.
- Useful split-template strategy: reduce noise by tailoring required evidence to issue type.

