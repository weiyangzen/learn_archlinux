# Research: sources/base-system/bash/braces.c

## Purpose
Implements Bash brace expansion engine (`{a,b}`, `{1..10}`, `{a..z..2}`) executed before most other shell expansions.

## Important symbols/config
- Compile gate: `#if defined (BRACE_EXPANSION)`.
- Primary public function: `char **brace_expand(char *text)`.
- Expansion classifiers:
  - `BRACE_COMMA`, `BRACE_SEQ`, `BRACE_NONE`
  - `brace_gobbler` parser-like scanner handling quotes, escapes, nesting, and command substitution forms.
- Sequence support:
  - `valid_seqterm`, `expand_seqterm`, `mkseq`
  - type classes `ST_INT`, `ST_CHAR`, `ST_ZINT` (zero-padded integers)
  - overflow-safe arithmetic via `<stdckdint.h>` checked operations.
- Combination logic: `expand_amble` and cartesian product builder `array_concat`.

## Dependencies
- Heavy use of Bash utility/runtime helpers: string vectors, multibyte stepping, parser utilities (`extract_command_subst`, `extract_function_subst` under `SHELL` builds), interrupt macros.
- Uses `typemax.h`, `chartypes.h`, `general.h`, `shmbutil.h`.

## Integration role
- Core word-expansion stage consumed by broader expansion pipeline.
- Handles both syntactic validation and concrete generation of expanded token vectors.
- Includes non-shell test harness path (`#if defined(TEST)`) for standalone testing.

## Risks
- High parser complexity: quoting/substitution/nesting interactions are easy regression points.
- Expansion cardinality can grow rapidly (cartesian concatenation), affecting memory/time.
- Sequence edge cases (overflow, invalid increments, malformed terms) require careful checked arithmetic paths to avoid undefined behavior.

## Study notes
- Read order: `brace_expand` -> `brace_gobbler` -> `expand_amble` -> sequence helpers.
- Important design detail: comma-style and sequence-style braces are distinguished early and handled by different pipelines.
