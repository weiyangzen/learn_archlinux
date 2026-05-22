# Research: sources/base-system/bash/builtins/printf.def

## Purpose
Implements Bash `printf` builtin with standard C conversions plus Bash extensions (`%b`, `%q`, `%Q`, `%(fmt)T`, `-v` assignment target).

## Important symbols and config
- Entry point: `printf_builtin`.
- Core output macros: `PC`, `PF`, `PRETURN` (centralized cleanup + stdout/assignment error handling).
- Argument readers: `getstr`, `getchr`, `getint`, `getintmax`, `getuintmax`, `getdouble`, `getfloatmax`, `asciicode`.
- Formatting helpers:
  - `printstr` / `printwidestr`
  - `tescape` + `bexpand` for `%b` escape decoding
  - `mklong` format modifier insertion
  - `vbadd`/`vbprintf` dynamic buffer for `-v` mode.
- Optional multibyte paths under `HANDLE_MULTIBYTE`.

## Dependencies
- Arithmetic conversion libs (`strtoimax/strtoumax/strtod/strtold`), stdio formatting, shell quoting helpers (`ansic_quote`, `sh_backslash_quote`, `sh_single_quote`).
- Uses shell vars and assignment API for `-v` and `%n` variable assignment.

## Integration role
Acts as shell-safe formatter with tighter integration than external `printf`: can assign directly to variables, respect shell quoting rules, and format shell times (`shell_start_time`, `NOW`).

## Risks and edge cases
- Format parser is complex and supports extensions; malformed formats can trigger nuanced errors.
- `%n` writes to variable names supplied by arguments, which is powerful but potentially dangerous in untrusted data flows.
- Mixed byte/character precision semantics (`%Q`, wide char handling) are easy regression points.
- Large outputs rely on dynamic buffers and cleanup path correctness.

## Study notes
- Build targeted tests for `%b` escape behavior (`\c`, octal/hex/unicode) and `%Q` precision handling.
- Validate return status behavior for partial conversion errors vs write failures.
