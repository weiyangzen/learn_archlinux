# Research: sources/base-system/zstd/.github/ISSUE_TEMPLATE/feature_request.md

Source group: `group-009519-f7d911135c18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/.github/ISSUE_TEMPLATE/bug_report.md`

**Purpose**
- GitHub issue template for bug submissions in `zstd`, guiding reporters to provide reproducible defect details.

**Important symbols / configuration**
- YAML front matter:
  - `name: Bug report`
  - `about: Create a report to help us improve`
  - `title`, `labels`, `assignees` left empty (repo can set at submission time).
- Structured prompts:
  - Bug description, reproduction steps, expected behavior.
  - Evidence section (`Screenshots and charts`).
  - Environment matrix: OS, version, compiler, flags, hardware specs, build system.
  - Freeform `Additional context`.

**Dependencies**
- Relies on GitHub Issue Forms/Issue Template parsing of markdown + front matter.
- No runtime/code dependency; purely repo workflow metadata.

**Integration role**
- Standardizes incoming bug reports to improve triage quality and reproducibility for maintainers.
- Encourages inclusion of build/toolchain details critical for low-level compression-library debugging.

**Risks**
- Empty default `labels`/`assignees` may reduce triage automation unless handled by repo settings.
- Free-text format can still yield inconsistent detail quality.
- Repro step example text may bias users toward incomplete or vague steps if not edited.

**Study notes**
- Good coverage for systems-level debugging (compiler flags/build system included).
- Could be strengthened with explicit version fields (`zstd version`, commit hash) and minimal reproducer attachment guidance.

---

### FILE: `sources/base-system/zstd/.github/ISSUE_TEMPLATE/feature_request.md`

**Purpose**
- GitHub issue template for feature proposals, capturing problem statement, desired solution, and alternatives.

**Important symbols / configuration**
- YAML front matter:
  - `name: Feature request`
  - `about: Suggest an idea for this project`
  - `title`, `labels`, `assignees` empty.
- Prompt sections:
  - Problem linkage (“related to a problem”).
  - Desired solution.
  - Alternatives considered.
  - Additional context/screenshots.

**Dependencies**
- Depends on GitHub’s template rendering from `.github/ISSUE_TEMPLATE`.
- No application/runtime dependency.

**Integration role**
- Creates a consistent intake path for enhancement ideas, helping maintainers compare requests and evaluate tradeoffs.

**Risks**
- No required fields for impact, compatibility, or performance implications (important for compression libraries).
- Empty `labels`/`assignees` may slow prioritization if no external automation exists.
- Lacks request for API/CLI surface details, potentially causing back-and-forth.

**Study notes**
- Solid lightweight template for ideation.
- For stricter product/process governance, consider adding prompts for use case scale, backward compatibility, and expected benchmarks.

