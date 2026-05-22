# suspend.def research

## Purpose
Implements `suspend` builtin (JOB_CONTROL builds only) to stop the current shell until `SIGCONT`.

## Important symbols and behavior
- `suspend_builtin`: supports `-f` override for login shell or no job-control contexts.
- Validates conditions and reports errors through `sh_nojobs` / `builtin_error`.
- Uses `killpg(shell_pgrp, SIGSTOP)` to suspend shell process group.
- Installs temporary `SIGCONT` handler (`suspend_continue`) to restore prior signal disposition.

## Dependencies
- Enabled only with `JOB_CONTROL`.
- Uses `jobs.h`, signal APIs, shell process-group globals.

## Integration role
- User-facing job-control command affecting shell process lifecycle.

## Risks
- Signal handling and process group assumptions are platform-sensitive.
- Forcing suspend in unsupported contexts can degrade UX or shell recoverability.

## Study notes
- Examine interplay with `end_job_control/restart_job_control` comments for potential enhancement paths.
