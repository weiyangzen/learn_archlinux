# Research: sources/graphics/wayland/.gitlab/issue_templates/default.md

Source group: `group-022240-ee8c24ea21f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland/.gitlab/issue_templates/default.md`

### Purpose
Defines the default GitLab issue template guidance for this repository, clarifying issue scope before users submit reports.

### Important symbols / configuration
- HTML comment block (`<!-- ... -->`) contains all template text.
- Key policy in text:
  - Repository scope is limited to Wayland protocol descriptions and `libwayland` IPC helper library.
  - Day-to-day Wayland usage bugs are likely compositor bugs, not repository bugs.
  - Reporter is asked to remove the comment before filing.

### Dependencies
- Depends on GitLab issue template discovery convention (`.gitlab/issue_templates/default.md`).
- No runtime/build dependencies; this is repository metadata/documentation.

### Integration role
- Acts as triage guardrail at issue-creation time.
- Reduces misfiled issues and redirects users toward compositor projects when appropriate.
- Supports maintainer workflow quality by setting expectations early.

### Risks
- Typo/wording quality risk: text currently includes awkward/incorrect phrasing (“bug with in this repository”), which may reduce clarity.
- If users do not remove comments, guidance may be hidden in final issue body (depending on GitLab editor behavior).
- Overly strong wording could discourage valid bug reports if users misinterpret scope.

### Study notes
- This file is process/governance content, not source code.
- For repo-wide research, classify under “contribution workflow / issue triage policy.”
- Potential improvement area: tighten wording for precision and contributor friendliness without changing policy intent.

