# Research: sources/base-system/bash/tests/misc/wait-bg.tests

## Purpose
Stress-tests background process tracking and `wait <pid>` return values for a configurable number of jobs.

## Important symbols and config
- Parameterized by `$1` job count.
- Spawns `/bin/sh -c "sleep 4; exit 0" &` repeatedly.
- Captures `$!` into dynamic vars via `eval bg_pid_$i=$pid`.
- Second loop resolves each PID (`eval wpid=\$bg_pid_$i`) and executes `wait $wpid`.
- Logs parent PID `$$`, child PID, spawn return code, and wait return value.

## Dependencies
- `/bin/sh` availability.
- Bash arithmetic expansion and `eval`.

## Integration role
Useful for verifying bulk background scheduling/reaping behavior and per-PID wait correctness.

## Risks
- `eval` introduces quoting/robustness concerns if adapted beyond controlled numeric values.
- Missing argument `$1` leads to test misbehavior (`[ $i -lt $1 ]` errors).

## Study notes
Design makes child exit status deterministic (`exit 0`) to isolate wait mechanics from command failures.
