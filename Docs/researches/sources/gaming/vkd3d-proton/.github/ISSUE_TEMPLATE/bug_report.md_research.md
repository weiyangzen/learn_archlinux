# Research: sources/gaming/vkd3d-proton/.github/ISSUE_TEMPLATE/bug_report.md

Source group: `group-018298-03812465e812`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/.github/ISSUE_TEMPLATE/bug_report.md`

### Purpose
Defines a GitHub Issue template for bug reports in `vkd3d-proton`, guiding users to submit reproducible crash/rendering problems with required environment and logs.

### Important Symbols / Configuration
- YAML front matter:
  - `name: Bug report`
  - `about: Report crashes, rendering issues etc.`
  - `title`, `labels`, `assignees` left empty (no forced defaults).
- Required report structure in body:
  - **Software information** (game name/settings).
  - **System information** fields:
    - `GPU`
    - `Driver`
    - `Wine version`
    - `VKD3D-Proton version`
  - **Log files** instructions:
    - Proton: `PROTON_LOG=1 %command%` and attach `steam-xxxxx.log`.
    - Wine: `wine game.exe > game.log 2>&1` and attach `game.log`.

### Dependencies
- GitHub Issue Templates feature (`.github/ISSUE_TEMPLATE`).
- Reporter access to Proton/Wine runtime and shell command usage.
- Log file generation behavior from Proton/Wine.

### Integration Role
Acts as intake normalization for triage/diagnostics: ensures maintainers receive baseline hardware/software/version context plus logs, reducing back-and-forth before debugging DX12-on-Vulkan translation issues.

### Risks / Gaps
- No mandatory fields enforced beyond template guidance; users may still submit incomplete reports.
- `labels`/`assignees` unset, so routing/prioritization is manual unless repo-level automation exists elsewhere.
- No explicit prompt for reproduction steps, expected vs actual behavior, or regression range.
- Proton log filename pattern `steam-xxxxx.log` may be unclear for some users with multiple runs/logs.

### Study Notes
- This template is minimal but practical: emphasizes logs and environment versions, which are high-value for graphics compatibility debugging.
- If improving research focus, compare with other templates (feature request/regression) to see whether triage metadata is intentionally centralized elsewhere.

