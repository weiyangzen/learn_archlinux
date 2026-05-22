# Research: sources/base-system/bash/builtins/fg_bg.def

## Purpose
Implements job-control builtins `fg` and `bg`, including argument parsing and transition of jobs to foreground/background execution.

## Important symbols and config
- Entry points: `fg_builtin`, `bg_builtin`.
- Shared worker: `static int fg_bg(WORD_LIST *list, int foreground)`.
- Determines foreground mode by trailing `&` detection in `fg_builtin`.
- Uses `last_asynchronous_pid` update for background starts per POSIX notes.
- Child-signal critical section via `BLOCK_CHILD/UNBLOCK_CHILD`.

## Dependencies
- Compile/runtime gate: `$DEPENDS_ON JOB_CONTROL`, `if (job_control == 0)` failure path.
- Job APIs: `get_job_spec`, `get_job_by_jid`, `start_job`, `IS_JOBCONTROL`.
- Shared builtin helpers from `common.h` and getopt handling via `bashgetopt.h`.

## Integration role
Provides shell-native job spec handling (`%1`, current job, etc.) and maps user intent to job table operations while preserving shell global async bookkeeping.

## Risks and edge cases
- `bg_builtin` iterates list but `fg_bg` consumes only first node; behavior depends on this contract.
- If `start_job` fails in background path, `last_asynchronous_pid` restoration must remain correct.
- Improper blocking around job table lookup would introduce races with SIGCHLD/job notifications.

## Study notes
- Cross-check `fg` trailing `&` behavior against parser-level backgrounding semantics.
- Validate duplicate/invalid job spec diagnostics (`BAD_JOBSPEC`, `DUP_JOB`) across jobs-related builtins.
