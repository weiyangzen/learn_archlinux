# Research: sources/desktop/qtbase/util/unicode/data/ArabicShaping.txt

Source group: `group-017494-7d484b5c1ae0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/unicode/data/ArabicShaping.txt`
- **Purpose:** Normative UCD contributory data for cursive joining behavior. Defines `Joining_Type` and `Joining_Group` used in shaping for Arabic-family and related scripts (Arabic, Syriac, N’Ko, Mandaic, Manichaean, Mongolian, Phags-pa, Hanifi Rohingya, etc.).
- **Important symbols/config:**
  - Record format: `code point ; schematic name ; joining type ; joining group`.
  - `Joining_Type` values: `R`, `L`, `D`, `C`, `U`, `T`.
  - Critical default rule: unlisted `Mn/Me/Cf` => `T`; other unlisted => `U`.
  - Notable compatibility note: historical `Teh_Marbuta_Goal`/`Hamza_On_Heh_Goal` alias behavior around `U+06C2` and `U+06C3`.
- **Dependencies:** Relies on Unicode general category data for deriving implicit `T`; references `DerivedJoiningType.txt` and `PropertyValueAliases.txt`.
- **Integration role:** Input to text shaping/joining logic (letter form connection behavior), especially for RTL/vertical cursive scripts.
- **Risks:** Miscomputing implicit `T`, treating `L/R` semantics incorrectly for vertical scripts, and hardcoding outdated joining-group assumptions.
- **Study notes:** Prefer consuming `DerivedJoiningType.txt` for complete joining type resolution; use this file mainly for explicit per-code-point/group assignments.

### `sources/desktop/qtbase/util/unicode/data/BidiMirroring.txt`
- **Purpose:** Informative UCD contributory mapping for `Bidi_Mirroring_Glyph` (character-to-character mirror substitutions).
- **Important symbols/config:**
  - Record format: `from_cp ; to_cp`.
  - `@missing` default is `<none>` (no mirror counterpart).
  - Comments mark `[BEST FIT]` pairs where mapping is approximate.
  - Tail comment block lists `Bidi_Mirrored=Yes` characters with no suitable mirror character.
- **Dependencies:** Tied to UAX #9 (bidi algorithm) and UAX #44 property model; historically diverges from frozen OpenType OMPL list.
- **Integration role:** Used by bidi/layout fallback logic when character-based mirroring is needed (distinct from pure glyph-level mirroring).
- **Risks:** Confusing this with full rendering mirroring, ignoring `[BEST FIT]` quality, or assuming OMPL-era completeness.
- **Study notes:** Treat as a directed property table with mostly symmetric pairs; renderer still needs glyph-level handling for no-counterpart cases.

### `sources/desktop/qtbase/util/unicode/data/Blocks.txt`
- **Purpose:** Defines Unicode `Block` property ranges for Unicode 17.0.0.
- **Important symbols/config:**
  - Format: `start..end ; block name`.
  - `@missing` default: `No_Block`.
  - Name matching rule ignores case, whitespace, hyphens, and underscores.
  - Ranges are 16-code-point aligned (`...0` to `...F`).
- **Dependencies:** Follows UAX #44 property conventions.
- **Integration role:** Fast block classification for tooling/UI/diagnostics/parsers that need coarse Unicode range grouping.
- **Risks:** Treating block as linguistic/script truth (it is only a range taxonomy), and stale behavior when new Unicode versions add/repartition blocks.
- **Study notes:** Parsing is straightforward range lookup; keep version in sync with other UCD files to avoid mixed-property inconsistencies.

### `sources/desktop/qtbase/util/unicode/data/CaseFolding.txt`
- **Purpose:** Defines Unicode case-fold mappings for caseless matching.
- **Important symbols/config:**
  - Record format: `code ; status ; mapping`.
  - Status semantics: `C` (common), `F` (full/multi-code-point), `S` (simple single-code-point), `T` (Turkic-special I rules).
  - Usage model: simple fold = `C+S`; full fold = `C+F`; `T` optional by locale policy.
  - Explicit warning: case folding may break normalization.
- **Dependencies:** Generated from `UnicodeData.txt` + `SpecialCasing.txt`; tied to default case algorithms in the Unicode spec.
- **Integration role:** Core input for case-insensitive compare/search/indexing behavior.
- **Risks:** Using simple fold where full fold is needed (`ß`-like cases), applying `T` globally, and mishandling normalization order.
- **Study notes:** Same code point can appear multiple times (different statuses); implementation must choose mapping set by mode/locale policy, not “first match wins.”

