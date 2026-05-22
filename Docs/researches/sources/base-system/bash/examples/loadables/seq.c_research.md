# Research: sources/base-system/bash/examples/loadables/seq.c

## Purpose
Provides a loadable `seq` builtin that prints numeric sequences with integer and floating-point paths, optional format string, separator, and equal-width padding.

## Important symbols/config
- `seq_builtin(WORD_LIST *list)`: parses `-f`, `-s`, `-w` and positional numeric args.
- Numeric conversion: `getfloatmax()` with `strtold`/`strtod` selected by feature macros.
- Format handling: `long_double_format()` validates/adjusts printf formats.
- Auto-format logic: `genformat()`, `getprec()` choose precision/width.
- Printers: `print_intseq()` (fast integer path) and `print_fltseq()` (floating path).
- Globals: `equal_width`, `separator`, `conversion_error`, locale `decimal_point`.

## Dependencies
- Bash internals: `loadables.h`, `bashintl.h`, `sh_invalidnum`, `internal_getopt`, `sh_chkwrite`, `QUIT`.
- libc/POSIX: `printf`, `fputs`, `strspn`, `strchr`, `strtod/strtold`.
- Locale interaction via `locale_decpoint()`.

## Integration role
Recreates coreutils-like `seq` behavior inside Bash process, reducing fork/exec overhead and supporting scripting use-cases where builtin availability is preferred.

## Risks
- Floating point accumulation (`first + n * incr`) can introduce rounding surprises.
- Very large ranges can generate massive output and tie up the shell.
- Format-string errors are user-facing and strict; malformed formats fail quickly.

## Study notes
- Contains explicit handling for negative numeric arguments during option parsing so `-1` is treated as data, not an option.
- Integer fast-path is used only when all args are digit-only and no custom format is provided.
