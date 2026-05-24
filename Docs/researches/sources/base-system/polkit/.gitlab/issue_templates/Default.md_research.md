# Research: sources/base-system/polkit/.gitlab/issue_templates/Default.md

Source group: `group-004326-873fb80fd926`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/polkit/.gitlab/issue_templates/Default.md`

**Purpose**
- GitLab issue template for reporting generic polkit problems.
- Standardizes bug reports to improve triage quality and reproducibility.

**Important symbols / configuration**
- Markdown section headers define required report structure:
  - `## Current behaviour, description of the problem`
  - `## Desired behaviour`
  - `## Reproducer`
  - `## Detailed description`
- Placeholder prompts with `#` markers indicate fields users should fill:
  - Biggest issue statement
  - Expected behavior
  - Reproduction steps
  - Extra metadata: polkit version, OS version, other context
- No executable config or logic; this is process/documentation scaffolding.

**Dependencies**
- Depends on GitLab’s issue template discovery convention (`.gitlab/issue_templates/*.md`).
- Relies on human reporters to replace placeholders with actionable content.

**Integration role**
- Feeds maintainers’ debugging workflow by enforcing minimal diagnostic data.
- Supports faster root-cause analysis through explicit “Reproducer” and version capture fields.
- Acts as default/fallback template for unspecified issue categories.

**Risks / limitations**
- Placeholder-only structure allows low-quality submissions if users leave vague text or keep `#`.
- No enforced schema validation at file level (quality depends on GitLab UI/process rules).
- Broad template may miss subsystem-specific diagnostics unless supplemented by specialized templates.

**Study notes**
- Compare with any other templates in the same directory to see whether this is truly the default catch-all.
- Check project contribution docs for required issue-reporting practices that complement this template.
- If improving triage quality, likely targets are stricter prompts (logs, exact policy/rules, expected authorization path).

