# Research: `sources/base-system/bash/variables.c`

## Purpose
`variables.c` is Bash's central implementation for variable/function state management. It initializes shell variables from process environment, handles scoping and lookup across function/builtin temp contexts, supports dynamic variables (e.g., `SECONDS`, `RANDOM`, `LINENO`), builds exported environment arrays, and applies side effects for special variables.

## Important symbols and config
- Core globals: `global_variables`, `shell_variables`, `shell_functions`, `temporary_env`, `invalid_env`, `export_env`, `variable_context`.
- Context model: `VAR_CONTEXT` chains with flags (`VC_FUNCENV`, `VC_BLTNENV`, `VC_TEMPENV`, etc.) and hash tables.
- Lookup/assignment pipeline: `find_variable_internal`, `find_variable*`, `bind_variable_internal`, `bind_variable`, `bind_global_variable`, `assign_in_env`.
- Dynamic var hooks: `dynamic_value` and `assign_func` pointers in `SHELL_VAR`; initializers in `initialize_dynamic_variables`.
- Name reference handling: `find_variable_nameref*`, `NAMEREF_MAX`, loop-detection sentinels (`nameref_maxloop_value`, `INVALID_NAMEREF_VALUE`).
- Export environment construction: `mk_env_string`, `make_var_export_array`, `make_func_export_array`, `maybe_make_export_env`, `update_export_env_inplace`.
- Feature-guarded logic: extensive `#if` blocks for `ARRAY_VARS`, `READLINE`, `HISTORY`, `JOB_CONTROL`, `STRICT_POSIX`, `FUNCTION_IMPORT`, `ARRAY_EXPORT`, `DEBUGGER`, `RESTRICTED_SHELL`.

## Dependencies
- Internal Bash subsystems: parser/execution (`parser.h`, `execute_cmd.h`), options/flags, hashing, arrays/associative arrays, history/readline glue, path hashing, job control, mail handling, locale/intl.
- C/POSIX APIs: process IDs, time (`gettimeofday`, optional `clock_gettime`), environment (`environ`), stdio, optional platform-specific headers.
- Relies on many external globals and helpers (e.g., `posixly_correct`, `interactive_shell`, `current_user`, parser/executor state flags).

## Integration role
- Startup: `initialize_shell_variables` imports environment, applies defaults (`PATH`, prompts, `IFS`, `SHLVL`, version vars), seeds random, and initializes dynamic/special var semantics.
- Runtime lookups/assignments: all major variable read/write paths flow through this file, including local scoping and temp env behavior used by builtins, functions, and subshell-adjacent execution.
- Environment handoff: materializes `export_env` used for external command execution, including exported functions and (optionally) arrays.
- Side effects: special variable handlers (`sv_*`) synchronize shell state with variable changes (history, locale, `PATH` hash, xtrace fd, POSIX mode, etc.).

## Risks and sharp edges
- Complexity and coupling: this file has very broad responsibility and many global-state interactions; regressions can surface as parser/execution/environment mismatches.
- Nameref corner cases: circular references, invalid targets, and cross-scope resolution are guarded but still subtle.
- Compile-time variability: behavior diverges significantly by build flags (`ARRAY_VARS`, `STRICT_POSIX`, etc.), so testing must match target build options.
- Temp env propagation rules: POSIX special-builtin vs function behavior is nuanced and partly annotated as standards-evolution sensitive.
- Export cache correctness: stale `exportstr` bugs are prevented via `INVALIDATE_EXPORTSTR`, but missed invalidations would leak incorrect env values.

## Study notes
- Read in this order for orientation: `initialize_shell_variables` -> lookup functions -> `bind_variable_internal` -> context push/pop -> export env builder -> `sv_*` hooks.
- Track data ownership carefully: many branches transfer/free strings and array values differently (`att_nofree`, array/assoc conversions, cached export strings).
- For debugging behavior, inspect state triples together: variable attributes, context level, and container table (`temporary_env` vs local/global contexts).
