# Research: sources/gaming/wine/dlls/gdi32/uniscribe/indicsyllable.c

Source group: `group-018847-3c1898c56de9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/gdi32/uniscribe/bidi.c`
- **Purpose:** Core Unicode Bidirectional Algorithm (UAX #9) implementation for Uniscribe in Wine: classifies chars, resolves embedding/isolate levels, weak/neutral types, implicit levels, and visual reordering.
- **Important symbols/config:**
  - `enum directions` maps bidi classes (including isolates `LRI/RLI/FSI/PDI`).
  - `MAX_DEPTH` and explicit-stack helpers (`push_stack`, `pop_stack`, `valid_level`).
  - Rule-stage functions: `resolveExplicit`, `resolveWeak`, `resolveNeutrals`, `resolveImplicit`, `resolveResolved`.
  - Run modeling: `Run`, `IsolatedRun`, `computeIsolatingRunsSet`.
  - Public entry points: `BIDI_DetermineLevels`, `BIDI_ReorderV2lLevel`, `BIDI_ReorderL2vLevel`, `BIDI_GetStrengths`.
- **Dependencies:**
  - External tables: `bidi_direction_table`, `bidi_bracket_table`.
  - Internal helpers/types: `get_table_entry_16/32`, `usp10_array_reserve`, `SCRIPT_STATE`, `SCRIPT_CONTROL`, Wine `list` utilities.
- **Integration role:** Central bidi engine used before shaping/layout; outputs embedding levels/overrides and index reorder maps consumed by higher Uniscribe layout/render paths.
- **Risks/edge cases:**
  - `computeBracketPairs` allocates `open_stack`/`stack_index` without NULL checks.
  - Some stages are quadratic on long runs (e.g., FSI lookahead, bracket scans).
  - `ASSERT` only logs (`FIXME`) and does not abort, so invariant violations can propagate.
- **Study notes:** Best read in rule order (X* -> W* -> N* -> I* -> L*). The code keeps BN chars around intentionally and later reapplies original classes for `L1` (`resolveResolved`).

## `sources/gaming/wine/dlls/gdi32/uniscribe/bracket.c`
- **Purpose:** Auto-generated lookup table for bidi bracket pairing properties from Unicode 17 `BidiBrackets.txt`.
- **Important symbols/config:** `const unsigned short bidi_bracket_table[572]`; structured as trie offsets + values.
- **Dependencies:** Consumed via `get_table_entry_16()` in `bidi.c` (`computeBracketPairs`).
- **Integration role:** Enables rule `N0` bracket pair direction resolution in bidi processing.
- **Risks:** Generated data file; manual edits would desync behavior from Unicode source.
- **Study notes:** Value encoding is interpreted in `bidi.c` (high byte = bracket kind, low byte = delta/matching info).

## `sources/gaming/wine/dlls/gdi32/uniscribe/breaking.c`
- **Purpose:** Implements Unicode line-breaking logic (LB1–LB31) and fills `SCRIPT_LOGATTR` break flags.
- **Important symbols/config:**
  - `enum breaking_types` line break classes (mapped from table).
  - `enum breaking_class` (`b_x` no-break, `b_s` soft, `b_r` required).
  - Main API: `BREAK_line(...)`.
  - Initializes `fCharStop`, `fWhiteSpace`, `fSoftBreak`, `fWordStop`.
- **Dependencies:**
  - External table: `wine_linebreak_table`.
  - Internal lookup: `get_table_entry_32`.
  - Uniscribe structs: `SCRIPT_ANALYSIS`, `SCRIPT_LOGATTR`.
- **Integration role:** Provides per-character break opportunities used by text wrapping/editing behavior.
- **Risks/edge cases:**
  - `malloc` results for `break_class`/`break_before` are not checked.
  - Potential OOB read in LB17 path: `if (break_class[j] == b_B2)` after `while (j < count && ...)` can evaluate with `j == count`.
- **Study notes:** Rule implementation is explicit and readable; debug traces (`debug_output_breaks`) are useful for validating rule ordering effects.

## `sources/gaming/wine/dlls/gdi32/uniscribe/direction.c`
- **Purpose:** Auto-generated Unicode bidi class table from Unicode data.
- **Important symbols/config:** `const unsigned short bidi_direction_table[5862]`; multi-level trie layout.
- **Dependencies:** Queried by `classify()` in `bidi.c` through `get_table_entry_32`.
- **Integration role:** Foundation for initial bidi class assignment before rule resolution.
- **Risks:** Pure data blob; correctness depends on generator/version alignment.
- **Study notes:** Numeric values match `enum directions` expectations in `bidi.c`.

## `sources/gaming/wine/dlls/gdi32/uniscribe/indic.c`
- **Purpose:** Indic syllable parsing and character reordering orchestration for shaping.
- **Important symbols/config:**
  - Class helpers: `is_matra`, `is_joiner`, `consonant_header`.
  - Parsing: `parse_consonant_syllable`, `parse_vowel_syllable`, `Indic_process_next_syllable`.
  - Base consonant selection: `FindBaseConsonant` with GSUB feature probes (`rphf`, `blwf`, `pstf`, `pref`).
  - Public APIs: `Indic_ParseSyllables`, `Indic_ReorderCharacters`.
- **Dependencies:**
  - Callback contracts: `lexical_function`, `reorder_function`.
  - Shaping probes: `SHAPE_does_GSUB_feature_apply_to_chars`.
  - Uniscribe/script context: `HDC`, `SCRIPT_ANALYSIS`, `ScriptCache`.
- **Integration role:** Bridges script classification + GSUB feature availability to build syllable units and reorder pre-shaping.
- **Risks/edge cases:**
  - `realloc` result assigned directly to `*syllables` without failure handling.
  - Several `lex(input[next+1/+2])` checks are guarded only by `next < cChar`, so boundary safety depends on caller/input patterns.
- **Study notes:** The `modern` flag changes GSUB probe order semantics (legacy vs modern consonant+halant ordering).

## `sources/gaming/wine/dlls/gdi32/uniscribe/indicsyllable.c`
- **Purpose:** Auto-generated Indic syllabic/positional category table (Unicode 17 sources).
- **Important symbols/config:** `const unsigned short indic_syllabic_table[3018]`; trie-encoded values.
- **Dependencies:** Intended for lexical classification logic (via internal lookup helpers), though consumers are outside this snippet.
- **Integration role:** Data backbone for Indic lexical classification used by `indic.c` parsing/reordering callbacks.
- **Risks:** Generated file; opaque packed values (e.g., `0x0507`) need matching decoder logic.
- **Study notes:** Because it merges two Unicode properties, verify packing/decoding rules before modifying related lexical code.

## `sources/gaming/wine/dlls/gdi32/uniscribe/linebreak.c`
- **Purpose:** Auto-generated Unicode line-break property table from `LineBreak.txt`.
- **Important symbols/config:** `const unsigned short wine_linebreak_table[10515]`; trie offsets + value payloads.
- **Dependencies:** Used by `BREAK_line` in `breaking.c` (`get_table_entry_32`).
- **Integration role:** Supplies class IDs (`b_*`) that drive LB rule processing.
- **Risks:** Sizeable generated blob; performance and correctness depend on lookup helper consistency.
- **Study notes:** Keep Unicode version synchronized with other tables (`direction`, `mirror`, `bracket`) to avoid mixed-rule behavior.

## `sources/gaming/wine/dlls/gdi32/uniscribe/mirror.c`
- **Purpose:** Auto-generated bidi mirroring map from Unicode `BidiMirroring.txt`.
- **Important symbols/config:** `const unsigned short wine_mirror_map[1428]`.
- **Dependencies:** Consumed by mirroring logic in Uniscribe path (not shown in provided snippet).
- **Integration role:** Provides glyph counterpart code points for RTL visual mirroring.
- **Risks:** Data-only; requires caller to apply mirroring conditionally (typically by resolved bidi level and mirroring policy).
- **Study notes:** Table includes many pair mappings across ASCII, math, CJK brackets, and specialized symbols, matching bidi rendering needs.

