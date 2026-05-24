# Research: sources/gaming/gamemode/.github/ISSUE_TEMPLATE/feature_request.md

Source group: `group-017837-5c7c9bc4f968`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamemode/.github/ISSUE_TEMPLATE/bug_report.md`

**Purpose**
Standardizes bug submissions for GameMode so maintainers get reproducible diagnostics instead of free-form reports.

**Important symbols / configuration**
- YAML front matter:
  - `name: Bug report`
  - `about: Create a report to help us improve`
- Prompt blocks guide reporter input:
  - Bug description
  - Reproduction steps (explicit 1–4 flow mentioning `gamemod`, game launch, output, error)
  - Expected behavior
  - System metadata (`OS and version`, `GameMode Version`)
  - Additional context

**Dependencies**
- Relies on GitHub Issue Templates behavior (`.github/ISSUE_TEMPLATE/*.md` with front matter).
- No runtime/code dependency on GameMode binaries; process/documentation-only asset.

**Integration role**
- Part of repository triage workflow.
- Improves issue quality for debugging daemon/client behavior across distros and versions.

**Risks / gaps**
- Repro section is generic; users may omit logs/commands unless maintainers enforce follow-up.
- Mentions example versions (`Ubuntu 18.04`, `1.1`) that may age and anchor outdated reporting habits.
- No explicit fields for logs, hardware, session type (X11/Wayland), kernel, or package source, which are often critical for performance tooling issues.

**Study notes**
- If researching maintainer workflow maturity, compare this template with actual closed bug issues for completion rate.
- Candidate enhancement: convert to GitHub issue forms (`.yml`) with required fields and structured validation.

---

### FILE: `sources/gaming/gamemode/.github/ISSUE_TEMPLATE/feature_request.md`

**Purpose**
Captures structured feature proposals, separating problem statement, desired solution, and alternatives.

**Important symbols / configuration**
- YAML front matter:
  - `name: Feature request`
  - `about: Suggest an idea for this project`
- Prompt blocks:
  - Problem linkage (“related to a problem”)
  - Desired solution
  - Alternatives considered
  - Additional context/screenshots

**Dependencies**
- Uses GitHub Issue Templates mechanism only.
- No direct dependency on GameMode internals.

**Integration role**
- Supports roadmap/discussion intake by nudging users toward rationale and tradeoff framing.
- Helps maintainers evaluate feature value vs. existing behavior.

**Risks / gaps**
- All sections are optional in markdown templates; low-signal requests can still pass through.
- No prompts for scope/impact (performance, compatibility, security), so prioritization data may be missing.
- No duplicate-check prompt, potentially increasing triage overhead.

**Study notes**
- Good baseline template, but could be tightened with required structured form fields.
- For repo-wide research, map whether feature requests are being redirected to discussions/PRs or handled directly as issues.

