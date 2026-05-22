# Research: sources/base-system/bash/lib/termcap/termcap.c

## Purpose
Core implementation of GNU-compatible termcap lookup/output routines: terminal entry loading, capability parsing, and padded output.

## Important Symbols / Config
- Public-style exported functions/macros in this file:
  - `tgetent(char *bp, char *name)`
  - `tgetnum(char *cap)`
  - `tgetflag(char *cap)`
  - `tgetstr(char *cap, char **area)`
  - `tputs(char *str, int nlines, int (*outfun)(int))`
- Global state:
  - `static char *term_entry` (current loaded entry backing later lookups)
  - `short ospeed`, `int tputs_baud_rate`, `char PC`
- Key internal helpers:
  - Capability parsing: `find_capability`, `tgetst1`
  - File scanning: `scan_file`, `gobble_line`, `name_match`, `compare_contin`
  - Memory helpers: `xmalloc`, `xrealloc`, `memory_out`
- Config hooks/macros:
  - `TERMCAP_FILE` default `/etc/termcap`
  - optional `INTERNAL_TERMINAL` fast path
  - platform-specific filename logic (`VMS`, `MSDOS`, Unix-style absolute paths)

## Dependencies
- C/POSIX headers and syscalls: `open`, `read`, `lseek`, `close`, `write`.
- Environment variables: `TERMCAP`, `TERM`.
- Local header: `ltcap.h`.

## Integration Role
Implements Bash’s fallback/libtermcap behavior for resolving terminal capabilities, including chained `:tc=` inheritance and decoding escaped string capabilities into runtime control sequences.

## Risks
- Not thread-safe: shared mutable global `term_entry`, `ospeed`, and `PC`.
- `:tc=` chaining has no explicit cycle detection; malformed databases could recurse indefinitely through repeated lookups.
- Trusts process environment (`TERMCAP`) and file contents; malicious control sequences can propagate to terminal output flows.
- Legacy parsing/number handling (`atoi`, K&R-era patterns) provides limited error diagnostics.

## Study Notes
- `tgetent` supports both file-based DB lookup and direct TERMCAP inline entry usage when `name` matches `TERM`.
- `tgetst1` decodes `^X`, octal escapes, and common backslash escapes via `esctab`.
- `tputs` parses numeric padding prefixes and emits `PC` fill characters according to line count and effective baud rate mapping.
