# Research: sources/base-system/bash/builtins/kill.def

## Purpose
Implements `kill` builtin with signal decoding/listing and support for both PIDs and shell jobspecs.

## Important symbols and config
- Entry point: `kill_builtin`.
- Signal parsing modes: `-s sig`, `-n num`, `-l/-L`, and legacy `-SIGNAL` prefixes.
- Decoding via `decode_signal` with flags `DSIG_NOCASE` and optional `DSIG_SIGPREFIX` when non-POSIX mode.
- Execution path uses `kill_pid(pid, sig, groupflag)`.
- Error reporting helper: `kill_error(pid_t, errno)`.

## Dependencies
- Uses trap/jobs subsystems for signal name mapping and jobspec-to-pgid resolution.
- Optional job-control branch resolves `%jobspec` to pgrp/lead pid.

## Integration role
Ensures signal operations remain available even when external `kill` cannot be executed (resource limits, jobspec syntax).

## Risks and edge cases
- Parsing must distinguish `-n` as option vs negative PID/process group target.
- POSIX mode return semantics differ: success requires no failures; non-POSIX allows partial success.
- Job-control-disabled contexts still allow PID killing; jobspec handling guarded accordingly.

## Study notes
- Validate mixed operand lists (some valid, some invalid) under both POSIX and default modes.
- Review continuation macro (`CONTINUE_AFTER_KILL_ERROR`) build-time behavior.
