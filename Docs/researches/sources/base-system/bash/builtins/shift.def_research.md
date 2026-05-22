# shift.def research

## Purpose
Implements `shift` builtin for positional parameter rotation.

## Important symbols and behavior
- `shift_builtin(WORD_LIST *list)`: parses optional count using `get_numeric_arg`.
- Validates negative counts and `count > $#`; emits range errors via `sh_erange`.
- Core state updates:
- `clear_dollar_vars()` when shifting exactly all args.
- `shift_args(times)` for partial shift.
- `invalidate_cached_quoted_dollar_at()` to refresh `$@` cache.
- `print_shift_error` global controls whether overshift prints errors (used with `shopt shift_verbose`).

## Dependencies
- `shell.h`, `common.h`, i18n helpers.
- Relies on positional-parameter internals (`number_of_args`, dollar var storage).

## Integration role
- Low-level positional argument mutator used directly by scripts and indirectly by option/state tooling.

## Risks
- Small code path but critical shell-state mutation; cache invalidation omission would break expansion semantics.

## Study notes
- Pair with `wait`/`source` argument stack handling to understand full positional-var lifecycle.
