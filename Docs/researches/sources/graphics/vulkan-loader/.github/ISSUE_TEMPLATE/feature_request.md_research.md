# Research: sources/graphics/vulkan-loader/.github/ISSUE_TEMPLATE/feature_request.md

Source group: `group-021899-3cdcdfb37502`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-loader/.github/ISSUE_TEMPLATE/bug_report.md`

**Purpose**
- GitHub issue template for Vulkan Loader bug reports, guiding reporters to provide reproducible diagnostics.

**Important symbols / configuration**
- YAML front matter:
  - `name: Bug report`
  - `about: Loader bug report`
  - `labels: bug`
  - `title`, `assignees` left empty for user/maintainer fill-in.
- Structured report fields request:
  - Environment matrix (`OS`, `Bitdepth`, `GPU`, `Graphics Driver`, SDK/header version, enabled layers)
  - Repro steps
  - `VK_LOADER_DEBUG=all` output attachment
  - Additional context

**Dependencies**
- Depends on GitHub Issue Template rendering and repository issue workflow.
- Operational dependency on Vulkan loader runtime/debug env var (`VK_LOADER_DEBUG`) for diagnostics.

**Integration role**
- First-line intake for defect triage.
- Standardizes bug metadata so maintainers can reproduce platform/driver-specific loader problems.

**Risks / gaps**
- Free-text template (not enforced schema) can lead to incomplete reports.
- Example values can age quickly (driver versions/OS naming).
- Minor typo in example driver text (`AMD Desktpo`) may reduce polish.

**Study notes**
- Good emphasis on loader-specific debug output; this is likely high-value for root-cause analysis.
- Could be compared with GitHub Issue Forms if stricter required fields are desired.

---

## FILE: `sources/graphics/vulkan-loader/.github/ISSUE_TEMPLATE/feature_request.md`

**Purpose**
- GitHub issue template for enhancement proposals to the Vulkan Loader.

**Important symbols / configuration**
- YAML front matter:
  - `name: Feature request`
  - `about: Suggest an idea for this project`
  - `labels: enhancement`
  - `title`, `assignees` empty.
- Prompts for:
  - Detailed enhancement description
  - Platform specificity (single OS or not)
  - Additional context

**Dependencies**
- Depends on GitHub Issue Template mechanism and label-based triage in repo workflow.

**Integration role**
- Intake path for non-bug changes.
- Separates enhancement requests from defects, helping maintainers prioritize roadmap items.

**Risks / gaps**
- No explicit request for use case impact, alternatives considered, or compatibility concerns.
- Platform question is useful but still broad; may yield underspecified implementation constraints.

**Study notes**
- Minimal template keeps submission friction low.
- Could be expanded with expected behavior, motivation, and backward-compatibility fields if maintainers need stronger proposal quality.

