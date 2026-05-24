# Research: sources/gaming/dxvk-nvapi/.github/ISSUE_TEMPLATE/bug_report.md

Source group: `group-017768-458954396704`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk-nvapi/.github/ISSUE_TEMPLATE/bug_report.md`

### Purpose
Defines the GitHub Issue template for bug reports in `dxvk-nvapi`. It standardizes reporter input so maintainers get reproducible diagnostics (software setup, system details, and logs).

### Important Symbols / Configuration
- **Issue template front matter**:
  - `name: Bug report`
  - `about: Report issues, crashes etc.`
  - empty defaults for `title`, `labels`, `assignees`
- **Requested report fields**:
  - App/game name
  - DXVK-NVAPI / DXVK / VKD3D-Proton settings (env vars or config files)
  - GPU, driver, launcher, Proton/Wine version, component versions
- **Debug/log env vars and commands**:
  - `DXVK_NVAPI_LOG_PATH=/tmp/ DXVK_NVAPI_LOG_LEVEL=info %command%`
  - `PROTON_LOG=1 %command%`
- **Expected log artifacts**:
  - `nvapi.log`, `nvapi64.log`, `nvofapi64.log` in `/tmp/`
  - `steam-xxxxx.log` in home directory

### Dependencies
- GitHub Issue Templates (Markdown + YAML front matter behavior).
- External documentation links:
  - DXVK-NVAPI Wiki
  - README troubleshooting section
  - GitHub collapsed-sections formatting docs
- Runtime ecosystems referenced by reporters: Proton, Wine, Steam launch options.

### Integration Role
Acts as an intake contract between users and maintainers:
- Redirects users to self-help docs before opening issues.
- Forces inclusion of environment/version context critical for graphics translation bugs.
- Encourages attach-as-file logging workflow and discourages large inline logs.

### Risks / Gaps
- `labels` and `assignees` are blank, so triage automation may be limited unless repo-level defaults exist.
- Reporter compliance risk: users may omit versions/logs despite prompts.
- Log path assumptions (`/tmp/`, home dir) are Linux/Proton-centric and may be less clear for atypical setups.

### Study Notes
- This template encodes maintainers’ debugging priorities: exact component versions + reproducible logs.
- Environment variables listed here are effectively “first-line support knobs” worth tracking in broader DXVK-NVAPI operational docs.
- The strong instruction to remove debug settings after capture suggests performance/noise implications when left enabled.

