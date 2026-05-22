# Research: `sources/base-system/bash/syntax.h`

## Purpose
Defines shell character syntax classes and macros used by lexer/parser/expansion code to classify characters (meta, quote, glob, expansion, blanks, etc.).

## Important symbols and config
- Character sets for generator and runtime use:
  - `shell_meta_chars`, `shell_break_chars`, `shell_quote_chars`, `shell_glob_chars`.
  - `slashify_in_quotes`, `slashify_in_here_document` define backslash-retention contexts.
- Feature-dependent character sets:
  - `shell_exp_chars` includes `<`/`>` when `PROCESS_SUBSTITUTION` is enabled.
  - `ext_glob_chars` enabled by `EXTENDED_GLOB`.
- Syntax-bit constants in `sh_syntaxtab`: `CSHMETA`, `CSHBRK`, `CQUOTE`, `CEXP`, `CGLOB`, `CXGLOB`, `CBLANK`, etc.
- Runtime macros: `shellmeta`, `shellbreak`, `shellquote`, `shellblank`, `issyntype`, `notsyntype`, `shellexp`, `PATTERN_CHAR`, `GLOB_CHAR`.
- Control-byte markers used by expansion internals: `CTLESC` and `CTLNUL`.

## Dependencies
- `sh_syntaxtab` and `sh_syntabsiz` are provided elsewhere (generated/initialized by syntax-table machinery).
- Heavily consumed by parser and expansion code (`subst`/tokenization paths).

## Integration role
- Shared truth source for character semantics across parsing and word expansion.
- Keeps feature toggles (`PROCESS_SUBSTITUTION`, `EXTENDED_GLOB`) consistent at classification time.

## Risks and edge cases
- Syntax table and macro logic must stay in sync; drift causes parser/expansion mismatches.
- `CTLESC`/`CTLNUL` markers are non-printable sentinels; mishandling them can corrupt quoting state.
- Locale-aware blank behavior is partly abstracted, but parser uses explicit `parserblank` for stability.

## Study notes
- Treat this header as policy, not implementation: behavior appears in consumers using these macros.
- For parsing anomalies, verify character-class assumptions before deeper parser debugging.
