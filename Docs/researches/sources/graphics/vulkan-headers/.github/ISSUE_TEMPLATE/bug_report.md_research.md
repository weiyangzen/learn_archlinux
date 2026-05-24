# Research: sources/graphics/vulkan-headers/.github/ISSUE_TEMPLATE/bug_report.md

Source group: `group-021883-e082e8708754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-headers/.github/ISSUE_TEMPLATE/bug_report.md`

**Purpose**
- Defines the GitHub bug-report issue template for Vulkan-Headers.
- Primary goal is scope-gating: directs users to report issues in other Vulkan repos unless the problem is in files owned by this repo.

**Important symbols / configuration**
- YAML front matter:
  - `name: Bug report`
  - `about: Create a report to help us improve`
  - empty defaults for `title`, `labels`, `assignees`
- Explicit ownership/scope list embedded in template body:
  - Build/docs/meta files (`BUILD.gn`, `BUILD.md`, `CMakeLists.txt`, etc.)
  - `tests/*`
  - Non-API headers: `include/vulkan/vk_icd.h`, `include/vulkan/vk_layer.h`
- Structured sections for report quality:
  - bug description, expected behavior, screenshots, additional context, and collapsible code/output block.

**Dependencies**
- GitHub Issue Templates rendering and front matter parsing.
- Repository governance/docs alignment (ownership boundaries described here must match actual policy/docs).

**Integration role**
- Acts as first-line triage control in the repo’s contribution workflow.
- Reduces noise by steering spec/API-origin issues away from Vulkan-Headers and toward source repos (e.g., Vulkan-Docs / Vulkan-Hpp).

**Risks**
- Scope list can become stale if repo ownership changes, causing misrouting.
- Empty `labels`/`assignees` means no automatic triage metadata unless handled elsewhere.
- Users may still file out-of-scope issues if instructions are skipped.

**Study notes**
- Cross-check this template against `README.md` / contributing guidance for consistency on ownership boundaries.
- Compare with other issue templates (if any) to see whether labels/assignees automation is intentionally omitted.
- If triage load is high, consider adding default labels or issue forms for stricter routing.

