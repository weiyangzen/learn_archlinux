# Research: sources/base-system/bash/general.c

## Purpose
Provides shared shell utility implementations: POSIX-mode toggling, identifier/assignment validation, fd/pipe helpers, path helpers, tilde expansion wiring, group membership handling, and misc defaults.

## Important symbols/config
- POSIX option machinery: `posix_initialize`, `save_posix_options`, `get/set_posix_options` with `posix_vars[]` bitmap.
- Validation: `valid_number`, `valid_identifier`, `valid_function_name`, `valid_function_word`, `assignment`, `valid_nameref_value`.
- FD/pipe utilities: `sh_unset_nodelay_mode`, `move_to_high_fd`, `sh_openpipe`, `sh_closepipe`, `sh_validfd`, `fd_ispipe`.
- Path stack: `absolute_program`, `absolute_pathname`, `make_absolute`, `full_pathname`, `trim_pathname`, `extract_colon_unit`, `printable_filename`.
- Tilde integration: `tilde_initialize`, `bash_tilde_find_word`, `bash_tilde_expand`, special handling for `~+`, `~-`, and directory stack forms.
- Group APIs: `group_member`, `get_group_list`, `get_group_array` with lazy `initialize_group_array`.
- Misc: `conf_standard_path`, `default_columns`, `check_binary_file`.

## Dependencies
Deeply coupled to parser/execution/runtime (`shell.h`, `parser.h`, `flags.h`, `findcmd.h`, `trap.h`, `pathexp.h`, builtins/common).

## Integration role
Acts as the “shared substrate” for many unrelated subsystems; numerous modules rely on these helpers as canonical policy implementations.

## Risks
- High fan-in makes regressions broad-impact.
- Several helpers mutate static/global state (`saved_posix_vars`, group caches, `tdir`) and are not thread-safe.
- Platform-specific branches (Cygwin/MSYS/BeOS/etc.) increase testing complexity.

## Study notes
When tracing odd parser/execution behavior, check here first for policy gates (`assignment`, function-name checks, POSIX toggles) before diving into higher-level modules.
