# Research: sources/base-system/bash/builtins/break.def

Purpose: Implements loop-flow builtins `break` and `continue`.

Important symbols/config:
- Globals: `loop_level`, `breaking`, `continuing`.
- APIs: `break_builtin`, `continue_builtin`, private `check_loop_level`.
- Numeric argument parsing via `get_numeric_arg` with shell-context-sensitive fatal mode.

Dependencies:
- Requires execution engine state from `execute_cmd.h` and shared helpers from `common.h`.
- Optional warning behavior controlled by compile-time `BREAK_COMPLAINS` and runtime `posixly_correct`.

Integration role:
- Communicates control intent to command execution loops by setting global counters.

Risks:
- Global mutable control flags mean correctness depends on executor consuming/resetting them properly.
- Invalid counts set `breaking = loop_level` in error path, which can surprise readers.

Study notes:
- This file is small but critical for shell control-flow semantics and POSIX compatibility edge behavior.
