# Research: sources/base-system/bash/lib/glob/glob_loop.c

## Purpose
`glob_loop.c` is a template fragment that detects whether a pattern contains active glob/meta syntax. It is included twice with macro remapping to produce byte and wide-char variants.

## Important symbols/config
- Template function: `INTERNAL_GLOB_PATTERN_P(const GCHAR *pattern)`.
- Recognized meta triggers:
- Wildcards `?`, `*`.
- Completed bracket expressions `[...]`.
- Extglob introducers `+(`, `@(`, `!(`.
- Tracks escapes (`\`) and bracket openness.

## Dependencies
- Macro-provided types/names (`GCHAR`, `CHAR`, `INT`, `L`, `INTERNAL_GLOB_PATTERN_P`) from includer (`glob.c`).

## Integration role
- Fast pre-check used by `glob_pattern_p`/`glob_vector` to short-circuit directory scans when no real glob exists.
- Supports both single-byte and multibyte pattern paths without duplicated handwritten logic.

## Risks
- Disabled `bsquote ? 2 : 0` return path (`#if 0`) means escaped-only patterns are not distinguished by this template alone; behavior depends on higher-level logic.
- Template-style inclusion can obscure function origins in debuggers/static analyzers.

## Study notes
- The file intentionally undefines template macros at end to avoid namespace contamination.
- Pattern validity expectations (e.g., matched `]`) follow POSIX-ish “complete bracket expression” rules.
