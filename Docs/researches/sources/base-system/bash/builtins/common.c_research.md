# Research: sources/base-system/bash/builtins/common.c

Purpose: Shared utility implementation used by many builtins: diagnostics, option validation helpers, argument/state manipulation, CWD tracking, job/signal utilities, builtin lookup wrappers, and variable-binding helpers.

Important symbols/config:
- Error/reporting APIs: `builtin_error`, `builtin_warning`, `builtin_usage`, `sh_*` family.
- Option/argument helpers: `no_options`, `get_numeric_arg`, `get_exitstat`, `read_octal`.
- Positional state: `remember_args`, `shift_args`, `number_of_args`, `changed_dollar_vars`.
- CWD state: `the_current_working_directory`, `get_working_directory`, `set_working_directory`.
- Lookup/runtime glue: `builtin_address_internal`, `find_shell_builtin`, `builtin_bind_variable`, `builtin_unbind_variable`, `builtin_arrayref_flags`, `set_expand_once`.

Dependencies:
- Pulls in broad shell subsystems (jobs, parser, execute, trap, history, variables).
- Conditionals on features (`JOB_CONTROL`, `ARRAY_VARS`, `RESTRICTED_SHELL`, history flags).

Integration role:
- Core cross-builtin infrastructure layer; almost all builtins in this group rely on it indirectly or directly.
- Bridges low-level shell state and user-facing builtin semantics.

Risks:
- High coupling and global-state mutation surface; regressions can fan out widely.
- Feature-flag branches increase test matrix complexity and portability risk.

Study notes:
- Treat as foundational API: changes should be reviewed with multiple builtin callers and POSIX/trap/job-control scenarios.
