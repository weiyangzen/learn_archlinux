# Research: sources/base-system/bash/lib/intl/printf-args.c

## Purpose
Fetches variadic arguments into a typed argument array used by gettext's positional-printf replacement path.

## Important Symbols / Config
- Main routine: `PRINTF_FETCHARGS(va_list, arguments*)` (macro-parameterized name/staticness).
- Switches on `arg_type` (from `printf-args.h`) and reads each via `va_arg`.
- Handles null string fallbacks for `%s`, `%ls`, and optional unistdio `%U` forms.

## Dependencies
- Depends on `printf-args.h` type model and compile switches (`HAVE_WINT_T`, `HAVE_WCHAR_T`, `HAVE_LONG_LONG_INT`, `ENABLE_UNISTDIO`).

## Integration Role
Second stage after format parsing: once argument types are inferred, this code materializes actual values for formatter backends.

## Risks / Edge Cases
- Type mismatches from parser stage lead to undefined behavior or `-1` failure.
- Null-pointer substitution changes strict C behavior for robustness/debug friendliness.

## Study Notes
- Keep this aligned with `printf-parse.c` type inference; they form one logical subsystem.
