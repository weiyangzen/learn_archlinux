# Research: sources/base-system/bash/lib/glob/gm_loop.c

## Purpose
`gm_loop.c` is a shared matcher-utility template included by `gmisc.c` to produce narrow and wide implementations for extglob detection and lightweight pattern-shape heuristics.

## Important symbols/config
- `EXTGLOB_PATTERN_P`: detects `*(`, `+(`, `!(`, `@(`, `?(` prefixes.
- `MATCH_PATTERN_CHAR`: checks if current pattern token could match current string char (quick filter, not full matcher).
- `MATCHLEN`: estimates deterministic match length for a pattern segment; returns `-1` for variable-length constructs (e.g., `*`, extglob forms).
- Handles bracket-expression scanning including POSIX class/collating/equivalence syntax and escapes.

## Dependencies
- Macro definitions provided by includer: `CHAR`, `INT`, `L`, `FOLD`, `LPAREN/RPAREN`, and symbol renaming macros.
- Relies on `glob_patscan` behavior indirectly through caller workflows.

## Integration role
- Supplies common logic for both byte and wide-char helper functions used during glob/match planning and optimization.
- Enables quick pruning before expensive recursive matching.

## Risks
- `MATCHLEN` is heuristic-oriented; consumers must treat `-1` carefully to avoid incorrect fixed-length assumptions.
- Complex bracket parsing state can be fragile when extending syntax.

## Study notes
- This file does not perform full matching; it supports higher-level engines (`sm_loop.c` generated matchers).
- Extglob handling is prefix-only here; nested semantics are resolved in full matcher logic.
