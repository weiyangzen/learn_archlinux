# Research: sources/gaming/wine/dlls/dwrite/shapers/arabic_table.c

Source group: `group-018808-889e95e6d6cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dwrite/shapers/arabic.c`

**Purpose**
- Implements Arabic/Syriac joining logic for Wine’s DirectWrite shaper and maps joining outcomes to OpenType feature masks (`isol/fina/fin2/fin3/medi/med2/init`).
- Exposes `arabic_shaper` with two pipeline hooks: `collect_features` and `setup_masks`.

**Important symbols/configuration**
- `arabic_features[]`: ordered feature tags; order matters because actions index into this array.
- `enum arabic_shaping_action`: compact action IDs (`ISOL..INIT`, `NONE`) stored in `glyph_infos[].props` bits 16..19.
- `feature_is_syriac()`: identifies Syriac-only alternates (`fin2`, `fin3`, `med2`).
- `arabic_collect_features()`:
  - Enables `ccmp`, `locl`, then staged joining features.
  - Adds `FEATURE_HAS_FALLBACK` only for Arabic script and non-Syriac features.
  - Enables `rlig` with `FEATURE_MANUAL_ZWJ | FEATURE_HAS_FALLBACK`; `rclt`/`calt` with manual ZWJ; final `mset`.
- Joining model:
  - `enum arabic_joining_type` (`U/L/R/D/ALAPH/DALATH_RISH/T`).
  - `arabic_state_table[states][joining_type]`: DFA driving previous/current glyph actions and next state.
- `arabic_get_joining_type()` delegates lookup to generated `arabic_shaping_table`.
- `arabic_setup_masks()`:
  - Runs DFA over glyphs, skipping `T` (transparent) for joining progression.
  - Converts chosen action to feature mask via `shape_get_feature_1_mask()`.
  - Marks shaped spans `unsafe_to_break` for non-`NONE` actions.

**Dependencies**
- Internal shaping framework (`scriptshaping_context`, `shaping_features`, `shape_*` helpers).
- OpenType layout helpers (`opentype_layout_unsafe_to_break`).
- Generated data symbol `arabic_shaping_table` from companion file.
- Script enum values from `scripts.h` (`Script_Arabic`).

**Integration role**
- Core script-specific module plugged into DirectWrite shaping; determines which glyphs receive joining feature masks before GSUB/positioning stages.

**Risks / maintenance concerns**
- DFA correctness is critical; subtle regressions affect ligation and cursor/break behavior.
- Bitfield packing in `props` is implicit; collisions possible if other code repurposes bits 16..19.
- Arabic vs Syriac fallback split is hardcoded by tag list; future script/feature expansions need synchronized updates.

**Study notes**
- Validate with edge cases: transparent marks between joiners, ALAPH/DALATH_RISH transitions, ZWJ-driven forms.
- Cross-check action-to-mask mapping assumptions when changing feature order or enum values.


## FILE: `sources/gaming/wine/dlls/dwrite/shapers/arabic_table.c`

**Purpose**
- Provides generated Unicode Arabic joining-type lookup table (`arabic_shaping_table`) used at runtime by `arabic_get_joining_type()`.

**Important symbols/configuration**
- `const unsigned short arabic_shaping_table[3656]`.
- Header states source: Unicode 17.0.0 `ArabicShaping.txt`; marked `DO NOT EDIT`.
- Layout appears as multi-level offset trie (`level 1/2/3 offsets`) plus terminal `values` block for compact codepoint classification.

**Dependencies**
- Included by/linked with Arabic shaper logic in `arabic.c`.
- Lookup performed through generic helper `get_table_entry_32(...)` (outside this file).

**Integration role**
- Data backbone for script classification; converts Unicode codepoint to joining class used by DFA in `arabic.c`.

**Risks / maintenance concerns**
- Regeneration drift: table must stay in sync with generator logic and Unicode version expectations.
- Opaque numeric blob is hard to review manually; accidental edits are high-risk and low-detectability without tests.
- If `JOINING_TYPE_*` numeric conventions change, table value semantics must be kept aligned.

**Study notes**
- Treat as generated artifact; review generator/toolchain rather than hand-editing.
- Add/update shaping regression tests when bumping Unicode data version to catch classification changes.

