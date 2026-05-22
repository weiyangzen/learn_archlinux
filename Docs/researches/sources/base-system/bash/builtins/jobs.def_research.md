# Research: sources/base-system/bash/builtins/jobs.def

## Purpose
Implements `jobs` and `disown` builtins for job table reporting, command substitution (`jobs -x`), and job ownership/removal control.

## Important symbols and config
- Entry points: `jobs_builtin`, `disown_builtin`.
- `jobs` modes via `form` (`JLIST_STANDARD/LONG/PID_ONLY/CHANGED_ONLY`) and state filters (`JSTATE_*`).
- `jobs -x` path: `execute_list_with_replacements` substitutes `%jobspec` with process group IDs and executes synthesized simple command.
- `disown` supports:
  - `-a` / `-r` mass operations (`delete_all_jobs`/`nohup_all_jobs`)
  - `-h` mark no-HUP only (`nohup_job`) instead of removal.

## Dependencies
- Compile gate: `$DEPENDS_ON JOB_CONTROL`.
- Deep dependency on job table APIs (`get_job_spec`, `list_*_jobs`, `notify_and_cleanup`, `delete_job`).
- Uses `BLOCK_CHILD` for race-safe job lookups.

## Integration role
Provides user-visible control plane over shell job lifecycle and post-shell-signal behavior (SIGHUP protection).

## Risks and edge cases
- `jobs -x` executes constructed command with expansion inhibited, but still changes behavior based on resolved jobspecs.
- Different cleanup timing paths (`notify_and_cleanup`) depend on POSIX/interactive conditions.
- `disown` accepts numeric PID fallback to job lookup; ambiguous inputs can surprise users.

## Study notes
- Verify behavior when jobs terminate between lookup and action.
- Compare diagnostics for invalid job specs vs nonexistent jobs across `jobs`, `fg/bg`, `kill`, and `wait`.
