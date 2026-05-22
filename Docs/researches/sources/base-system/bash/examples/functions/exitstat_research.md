# Research: sources/base-system/bash/examples/functions/exitstat
- Purpose: Prompt hook that reports non-zero exit statuses (including signal-derived exits).
- Important symbols/config: `check_exit_status` inspects `$?`, maps `>128` to signal via `kill -l`, sets `PROMPT_COMMAND=check_exit_status`.
- Dependencies: Bash prompt lifecycle, `kill -l`, stderr output.
- Integration role: Interactive diagnostics to surface recent command failures.
- Risks: Overwrites existing `PROMPT_COMMAND` rather than composing; may interfere with other prompt frameworks.
- Study notes: Minimal example of exit-status observability in interactive shells.
