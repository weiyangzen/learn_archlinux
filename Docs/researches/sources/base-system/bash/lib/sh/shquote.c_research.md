# Research: sources/base-system/bash/lib/sh/shquote.c

## Purpose
Provides quoting/dequoting helpers for reusable shell-safe string serialization.

## Important symbols/config
Key APIs:
- `sh_single_quote`, `sh_double_quote`, `sh_mkdoublequoted`.
- `sh_un_double_quote`.
- `sh_backslash_quote` and `sh_backslash_quote_for_double_quotes`.
- `sh_quote_reusable` (strategy picker: ANSI-C quote / backslash / single quote).
- detectors: `sh_contains_shell_metas`, `sh_contains_quotes`.

Behavior details:
- Uses syntax table (`sh_syntaxtab`) to decide escaping in double-quote context.
- Multibyte-aware copy paths (`COPY_CHAR_P`) avoid corrupting encoded sequences.
- Default backslash escape table `bstab` covers common shell metacharacters/IFS space.

## Dependencies
- `syntax.h`, `xmalloc`, multibyte utilities, ANSI-C quoting helpers (`ansic_quote`, `ansic_shouldquote`).

## Integration role
Critical for alias/trap/prompt/string expansion features that must generate syntactically valid shell text.

## Risks
- Complex escape semantics vary by context and flags; easy to regress.
- Assumes some internal quoting chars (`CTLESC`, `CTLNUL`) are handled by parser stages.

## Study notes
This module is one of the primary “string-to-shell-source” safety boundaries in Bash internals.
