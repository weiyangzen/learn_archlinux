# Research: sources/base-system/bash/flags.c

## Purpose
Owns runtime shell option flags (`set -/+<flag>`), default/reset behavior, and special-case side effects when toggling options.

## Important symbols/config
- Global flag variables: `errexit_flag`, `hashing_enabled`, `noclobber`, `privileged_mode`, `jobs_m_flag`, `function_trace_mode`, `error_trace_mode`, etc.
- `shell_flags[]`: central char-to-variable table driving parsing and serialization of `$-`.
- `change_flag`: validates/toggles flags and applies side effects (`-e`, `-n`, `-p`, job control, history expansion, restricted mode).
- State snapshot utilities: `which_set_flags`, `get_current_flags`, `set_current_flags`.
- Initialization/reset: `initialize_flags`, `reset_shell_flags`.

## Dependencies
- Core runtime from `shell.h`, `execute_cmd.h`.
- Optional integrations: `bashhist.h` (`BANG_HISTORY`), `set_job_control` (`JOB_CONTROL`), restricted-shell hooks.

## Integration role
Serves as the mutable option backend used by builtins (`set`, startup option processing) and by execution logic that reads these globals.

## Risks
- Global mutable state increases implicit cross-module dependencies.
- `change_flag` side effects can surprise callers expecting pure state flips.
- Compile-time feature guards change available flag set and behaviors.

## Study notes
`errexit_flag` and `exit_immediately_on_error` are distinct; the latter is internal effective behavior and can diverge while builtins temporarily ignore errexit.
