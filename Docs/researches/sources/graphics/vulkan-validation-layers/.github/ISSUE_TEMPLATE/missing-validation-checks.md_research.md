# Research: sources/graphics/vulkan-validation-layers/.github/ISSUE_TEMPLATE/missing-validation-checks.md

Source group: `group-021993-d5ea02eb21b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/.github/ISSUE_TEMPLATE/bug_report.md`

**Purpose**
- GitHub issue template for reporting validation-layer bugs or incorrect behavior.
- Guides reporters to provide reproducible environment + evidence so maintainers can triage quickly.

**Important symbols / configuration**
- Front matter:
  - `name: Bug report`
  - `about: Request attention for validation layer bugs or incorrect behavior`
  - `title`, `labels`, `assignees` left blank (no forced defaults).
- Required content prompts:
  - Environment block (`OS`, `GPU/driver`, `SDK/header version`, enabled options like synchronization/best-practices).
  - Issue description with explicit link to minimal reproducible example guidance.
  - Expected behavior.
  - `Valid Usage ID` section for validation messages / VUIDs.
  - Collapsible `<details>` block with `sh` fenced output for callstacks/crashes/logs.

**Dependencies**
- GitHub Issue Forms/template rendering (Markdown + YAML front matter).
- Vulkan validation message conventions (VUID-style identifiers).

**Integration role**
- Part of repository governance/triage pipeline in `.github/ISSUE_TEMPLATE`.
- Complements feature/request templates by channeling defect reports into a consistent structure.

**Risks / gaps**
- No mandatory labels or assignees may reduce automatic routing.
- “If applicable” on VUID may yield low-signal reports when omitted.
- Free-form fields can still produce incomplete reproduction info despite guidance.

**Study notes**
- Template emphasizes MRE and concrete validation output, indicating maintainers prioritize reproducibility over narrative.
- Good source to infer what runtime/config dimensions matter most for validation-layer debugging.


### FILE: `sources/graphics/vulkan-validation-layers/.github/ISSUE_TEMPLATE/missing-validation-checks.md`

**Purpose**
- Template for requesting **missing validation coverage** (not runtime bug behavior).
- Targets gaps where expected VUID checks are absent.

**Important symbols / configuration**
- Front matter:
  - `name: Missing Validation Checks`
  - `about: Request validation coverage for missing VUIDs`
  - `labels: Incomplete` (auto-applied triage signal).
  - `title`, `assignees` blank.
- Prompts:
  - Situation/issue description.
  - Explicit list of requested Valid Usage IDs.
  - Additional context section.

**Dependencies**
- GitHub issue template/front matter handling.
- Vulkan spec VUID taxonomy (reporter expected to cite concrete IDs).

**Integration role**
- Specialized intake path separating “missing checks” from generic bug reports.
- Supports backlog building for validation completeness work via `Incomplete` label.

**Risks / gaps**
- Sparse structure compared with `bug_report.md`; may produce under-detailed requests.
- Heavy reliance on reporter knowing/citing correct VUIDs.
- No explicit repro/environment fields may hinder prioritization when context is ambiguous.

**Study notes**
- Presence of dedicated template implies validation coverage tracking is a first-class maintenance workflow.
- Auto-labeling as `Incomplete` suggests these reports likely feed coverage gap triage rather than immediate defect fixing.

