# Research: sources/base-system/bash/jobs.h

## Purpose
Declares job-control/public process-management interfaces and shared data structures used by `jobs.c` (and compatibility users like `nojobs.c`).

## Important symbols and configuration
- Listing modes: `JLIST_*` (`STANDARD`, `LONG`, `PID_ONLY`, `POSIX`, etc.).
- Wait flags: `JWAIT_*` (`PERROR`, `FORCE`, `NOWAIT`, `WAITING`, `NOTERM`).
- Process model:
  - `PROCESS` with circular pipeline links and runtime flags (`PROC_WAITING`, `PROC_PROCSUB`, `PROC_COMSUB`, `PROC_LASTPIPE`).
  - Process state macros: `PRUNNING`, `PSTOPPED`, `PEXITED`, `PALIVE`, `PDEADPROC`.
- Job model:
  - `JOB` and `JOB_STATE` (`JRUNNING`, `JSTOPPED`, `JDEAD`, `JMIXED`) with flags (`J_FOREGROUND`, `J_NOTIFIED`, `J_ASYNC`, `J_PIPEFAIL`, `J_WAITING`, etc.).
- Shell-wide stats bookkeeping: `struct jobstats js` fields for slots/counters/current/previous/child totals.
- Background status storage types: `pidstat`, `bgpids`, `procstat`, `procchain`.
- Global externs and API surface: `make_child`, `wait_for*`, job listing/control, terminal control, job-freezing, process-substitution helpers.

## Dependencies
- Includes `quit.h`, `siglist.h`, `stdc.h`, `posixwait.h` and depends on parser/executor types (`COMMAND`, `WORD_LIST`, etc.) from broader shell headers.

## Integration role
Acts as the contract between execution engine, builtins, and job subsystem. Also enables seamless swap between full job-control (`jobs.c`) and no-job-control (`nojobs.c`) implementations.

## Risks and study notes
- Bitflag semantics are dense; incorrect flag combinations can silently alter wait/notification behavior.
- Keep macro expectations synchronized with runtime code (`jobs.c`) when extending flags/states.
