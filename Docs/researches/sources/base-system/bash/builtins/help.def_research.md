# Research: sources/base-system/bash/builtins/help.def

## Purpose
Implements `help` builtin display modes: topic list, summary (`-d`), pseudo-manpage (`-m`), and short synopsis (`-s`) with glob/prefix matching.

## Important symbols and config
- Entry points: `help_builtin`, `builtin_help`.
- Display helpers: `show_longdoc`, `show_desc`, `show_manpage`, `show_builtin_command_help`.
- Uses `open_helpfile` + `zmapfd/zcatfd` when long_doc is external file path (`/abs/path` sentinel convention).
- Matching strategy: two passes (exact/glob first, then prefix fallback).
- Column rendering includes multibyte-aware variant (`wdispcolumn`) under `HANDLE_MULTIBYTE`.

## Dependencies
- Compile gate: `$DEPENDS_ON HELP_BUILTIN`.
- Relies on generated `shell_builtins` metadata (`short_doc`, `long_doc`, flags).
- Uses glob/pattern matching (`strmatch`, `glob_pattern_p`) and shell-version/license display helpers.

## Integration role
Primary documentation interface for builtins/reserved words; can consume either compiled-in long docs or generated external helpfiles.

## Risks and edge cases
- External helpfile path handling assumes absolute-path marker and readable file; runtime packaging errors surface as open/read failures.
- Text truncation markers (`>`) in columns can hide important distinctions among similar builtins.
- Wide-char width computations are complex and terminal-dependent.

## Study notes
- Check generated doc conventions in `mkbuiltins` to ensure `long_doc` shape matches runtime assumptions.
- Validate behavior for disabled builtins (`*` marker) and translated strings in narrow terminals.
