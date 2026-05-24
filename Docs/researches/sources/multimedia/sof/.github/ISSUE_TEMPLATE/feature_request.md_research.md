# Research: sources/multimedia/sof/.github/ISSUE_TEMPLATE/feature_request.md

Source group: `group-025670-ff06915274e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/.github/ISSUE_TEMPLATE/bug_report.md`

### Purpose
Defines the GitHub Issue Form template for SOF bug reports, aiming to standardize triage-ready bug submissions with reproducibility and environment detail.

### Important symbols / configuration
- YAML front matter:
  - `name: Bug report`
  - `title: "[BUG]"`
  - `labels: bug`
  - `about`, `assignees`
- Required content prompts:
  - Bug description + attempted diagnosis/workarounds
  - Reproduction steps and reproduction rate (explicit frequency guidance)
  - Expected behavior and impact
  - Environment matrix:
    - Linux kernel SHA
    - SOF SHA
    - topology filename
    - platform name
  - Logs/artifacts guidance:
    - `dmesg` (kernel log)
    - `sof-logger` (firmware log)
- External docs referenced:
  - SOF bug tracking process page
  - SOF logger/debugability page

### Dependencies
- GitHub issue template rendering behavior (`.github/ISSUE_TEMPLATE` + front matter keys).
- SOF project documentation URLs for submission quality and logging instructions.
- Tooling expectations on reporter side (`dmesg`, `sof-logger`).

### Integration role
Acts as an intake contract between users/reporters and maintainers: captures minimum diagnostic metadata needed to correlate firmware/topology/kernel combinations and reproduce platform-specific faults.

### Risks
- Template is advisory, not strict validation; users may omit SHA/log sections.
- Placeholder fields (`{SHA}`, `{FILE}`, `{PLATFORM}`) can be left unchanged, reducing report quality.
- Reliance on external links; if docs move, guidance quality drops.

### Study notes
- Strong emphasis on reproducibility quality (rate variability + exact env IDs), which is critical for audio/firmware issues.
- Explicit dual-repo SHA capture reflects SOF’s split integration surface (kernel + firmware/topology).


## FILE: `sources/multimedia/sof/.github/ISSUE_TEMPLATE/feature_request.md`

### Purpose
Defines a lightweight GitHub template for enhancement proposals, guiding users to frame problem, desired solution, alternatives, and context.

### Important symbols / configuration
- YAML front matter:
  - `name: Feature request`
  - `title: "[FEATURE]"`
  - `labels: enhancement`
  - `about`, `assignees`
- Prompt structure:
  - Problem statement
  - Desired solution
  - Alternatives considered
  - Additional context/screenshots

### Dependencies
- GitHub issue template front matter and markdown rendering.
- Maintainer workflow likely keyed on `enhancement` label and `[FEATURE]` title prefix.

### Integration role
Standardizes non-bug intake so feature discussions are comparable and reviewable, with minimal friction and enough structure for prioritization.

### Risks
- No required technical/environment fields; requests may be vague.
- Lack of explicit acceptance criteria can lead to ambiguous scope.
- No direct links to contribution/design-process docs, unlike bug template.

### Study notes
- Intentionally shorter than bug template: optimized for ideation, not diagnostics.
- Complements bug intake by separating enhancement traffic via title/label conventions.

