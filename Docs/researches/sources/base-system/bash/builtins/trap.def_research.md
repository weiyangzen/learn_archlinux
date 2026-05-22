# trap.def research

## Purpose
Implements `trap` builtin for signal and pseudo-signal handlers (`EXIT`, `ERR`, `DEBUG`, `RETURN`).

## Important symbols and behavior
- `trap_builtin`: parses `-l`, `-p`, `-P`; validates mutually exclusive options.
- Modes: `SET`, `REVERT`, `IGNORE` for trap disposition changes.
- Signal parsing via `decode_signal` with case-insensitive and optional `SIG` prefix handling.
- `showtrap`/`display_traps`: render reusable trap declarations and action-only output.
- Special restoration logic for `SIGINT`, `SIGQUIT`, and interactive/job-control-related terminal signals.
- Handles subshell trap-string reset state (`SUBSHELL_RESETTRAP`) before reconfiguration.

## Dependencies
- `trap.h`, `shell.h`, signal APIs, `bashgetopt` utilities.
- Uses shell-wide trap tables (`trap_list`) and signal helper functions.

## Integration role
- Central signal-policy interface for scripts and runtime behavior control.
- Intersects heavily with parser execution loop, async signal handling, and POSIX compatibility.

## Risks
- High-risk area due to async signal semantics, interactive/non-interactive divergence, and subshell interactions.
- Output mode differences (`-p` vs `-P`) can impact scripts expecting reusable state snapshots.

## Study notes
- Regression tests should include pseudo-signals and async signal delivery while waiting/executing builtins.
