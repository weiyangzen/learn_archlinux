# set.def research

## Purpose
Implements `set` and `unset` builtins, including shell flag toggling, `set -o` long options, positional parameter assignment, and environment-facing `SHELLOPTS` synchronization.

## Important symbols and behavior
- `o_options[]`: mapping of `set -o` names to short flags or direct variables/setters/getters.
- `set_builtin`: parses `-/+` flag clusters, handles `-o option-name`, `--`/`-` semantics, positional arg assignment via `remember_args`.
- `set_minus_o_option`, `minus_o_option_value`, `list_minus_o_opts`: long-option control and reporting.
- `set_shellopts`, `parse_shellopts`, `initialize_shell_options`, `reset_shell_options`: manage readonly `SHELLOPTS` mirror.
- Custom mutators: `set_posix_mode`, `set_ignoreeof`, readline/history-specific handlers.
- `unset_builtin`: handles variable/function/nameref unsetting, array element targets, POSIX failure semantics.

## Dependencies
- Core: `shell.h`, `parser.h`, `flags.h`, `common.h`, `bashgetopt.h`.
- Optional feature gates: `READLINE`, `HISTORY`, `JOB_CONTROL`, `ARRAY_VARS`, `BANG_HISTORY`.
- Interacts with variable subsystem (`bind_variable`, attributes), command flags, and job/history modules.

## Integration role
- Central switchboard for interpreter execution modes (`errexit`, `nounset`, `pipefail`, `posix`, tracing).
- Governs shell startup/imported option behavior through `SHELLOPTS` parsing.
- `unset` is core state mutation path for vars, funcs, namerefs, and arrays.

## Risks
- High coupling to global flags and optional compile-time features.
- Complex POSIX compatibility branches; easy to introduce behavior drift.
- `unset` logic has many corner cases (readonly, temp vars, nameref chains, array tokens).

## Study notes
- Trace flag lifecycle: CLI option -> internal flag -> `SHELLOPTS` string.
- Regression-test matrix should include POSIX mode + non-POSIX, interactive/non-interactive, and array/nameref operations.
