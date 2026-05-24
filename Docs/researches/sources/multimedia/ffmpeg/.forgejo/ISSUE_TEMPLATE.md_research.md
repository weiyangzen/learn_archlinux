# Research: sources/multimedia/ffmpeg/.forgejo/ISSUE_TEMPLATE.md

Source group: `group-023260-2c390b6bfb7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/.forgejo/CODEOWNERS`

- **Purpose**
  - Defines reviewer routing rules for PRs in the Forgejo-hosted FFmpeg mirror.
  - Explicitly states this is for expected reviewers (expertise-based), not strict ownership.

- **Important symbols / configuration**
  - Path-matching uses **Go-style regular expressions** (`regexp/syntax`), not GitHub-style glob-only rules.
  - Rule format: `<regex-path> <@reviewer ...>`.
  - Organized by subsystem: `libavcodec`, `libavfilter`, `libavformat`, `libavutil`, `libswresample`, `libswscale`, tools, docs, framework-wide patterns, tests, and repo meta files.
  - Includes catch-all framework patterns like `.*d3d12va.*` and `.*vulkan.*` that can crosscut modules.
  - Self-referential governance rules:
    - `.forgejo/CODEOWNERS @michaelni`
    - `MAINTAINERS @michaelni`

- **Dependencies**
  - Depends on Forgejo’s CODEOWNERS evaluation behavior and regex support as documented in comments.
  - Depends on reviewer handle validity and continued maintainer activity.

- **Integration role**
  - Sits in CI/review workflow as a reviewer assignment policy layer.
  - Encodes subsystem expertise map, effectively documenting who reviews what across FFmpeg domains and architectures.

- **Risks**
  - Regex misuse/ambiguity can misroute reviews (overbroad matches, unintended precedence effects).
  - Stale usernames or inactive reviewers can slow review throughput.
  - Crosscutting patterns may overlap subsystem rules; unclear precedence could surprise contributors.
  - “Alphabetical order” is advisory only; drift may reduce maintainability.

- **Study notes**
  - Treat this as process metadata, not code ownership semantics.
  - For contributor workflow analysis, correlate these rules with PR latency and subsystem bottlenecks.
  - If editing rules, validate expected matching behavior against representative changed paths.

## FILE: `sources/multimedia/ffmpeg/.forgejo/ISSUE_TEMPLATE.md`

- **Purpose**
  - Minimal bug-report template to improve issue quality and reproducibility.

- **Important symbols / configuration**
  - Two required narrative sections:
    - `# Summary of the bug`
    - `# Steps to reproduce`
  - Prompts reporters for exact CLI command, sample inputs, logs, scripts.

- **Dependencies**
  - Depends on Forgejo issue-template rendering and user compliance.
  - Operationally depends on reporters providing artifacts that maintainers can run.

- **Integration role**
  - Front door for bug intake; standardizes initial triage data.
  - Complements technical workflows by nudging for reproducible FFmpeg command lines and media samples.

- **Risks**
  - Template is intentionally lightweight; may omit environment/build metadata (OS, compiler, FFmpeg commit hash/config flags), causing back-and-forth.
  - No explicit section for expected vs actual output, which can reduce clarity for behavior regressions.

- **Study notes**
  - Good baseline for low-friction reporting, but triage efficiency may improve with optional fields for version/commit, configure flags, and platform details.
  - Useful signal: this repo favors concise issue intake over strict structured forms.

