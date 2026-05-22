# wait.def research

## Purpose
Implements `wait` builtin for child/job completion status retrieval, with separate behavior depending on `JOB_CONTROL` support.

## Important symbols and behavior
- `wait_builtin`: options include `-n`, `-f`, `-p var` in job-control builds.
- Interrupt handling:
- global `wait_intr_flag`
- `setjmp_sigs(wait_intr_buf)` recovery
- converts trapped signal to `128+signal` status
- `-p var` validation supports identifiers (and array refs when enabled), unsets target first, then binds winning pid/job id.
- `-n` mode paths:
- optional precheck of non-job children/procsubs (`check_nonjobs`)
- `set_waitlist` marks selected jobs/procsubs with waiting flags
- `wait_for_any_job` returns next completed target
- Non-`-n`: waits for all background pids (no args) or iterates pid/job specs individually.
- Cleanup helper `unset_waitlist` clears transient wait markers.

## Dependencies
- `jobs.h`, `trap.h`, `sig.h`, `execute_cmd.h`, shell variable APIs.
- Optional process-substitution paths and array-var validation logic.

## Integration role
- Core synchronization primitive for async shell execution and job control.
- Links signal-trap handling with job table/procsub lifecycle.

## Risks
- High concurrency/signal complexity; race conditions around child status retrieval are possible.
- Status code normalization (`127`, `>128`) must remain POSIX-consistent across many branches.

## Study notes
- Focus tests on `wait -n -p`, mixed job specs and pids, trapped SIGINT/SIGCHLD, and procsub completion paths.
