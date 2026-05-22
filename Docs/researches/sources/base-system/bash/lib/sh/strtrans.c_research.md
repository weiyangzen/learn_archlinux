# File Research: sources/base-system/bash/lib/sh/strtrans.c

## Purpose
Translates/untranslates ANSI-C escape sequences and manages `$'...'` style quoting logic used by shell parsing/output.

## Important Symbols/Config
- `ansicstr(...)` escape expansion with behavior flags
- `ansic_quote(...)`, `ansic_shouldquote(...)`, `ansiexpand(...)`
- Multibyte paths under `HANDLE_MULTIBYTE` with `u32cconv`
- Parser-control handling for `CTLESC`/`CTLNUL`

## Dependencies
- Shell headers: `shell.h`, `shmbchar.h`, `shmbutil.h`
- Locale state globals (`locale_utf8locale`, `locale_mb_cur_max`)
- Wide-char conversion helpers (`mbrtowc`, `iswprint`, `mbstowcs`)

## Integration Role
Critical glue between lexical/parser internals and user-facing escape semantics (`echo -e`, `$'...'`, quoted expansions).

## Risks
- Flag-driven behavior matrix is subtle; regressions can break quoting/parsing compatibility.
- Multibyte branches depend on locale correctness and robust invalid-sequence handling.

## Study Notes
Start with `ansicstr` flag meanings (`1`, `2`, `4`) and trace how parser-specific escaping differs from display quoting.
