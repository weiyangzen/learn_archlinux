# Research: sources/gaming/wine/libs/icucommon/ubidi_props_data.h

Source group: `group-020068-52c421e84b1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/icucommon/ubidi.cpp`
- **Purpose:** Core ICU BiDi engine implementation (`ubidi_setPara`, paragraph analysis, explicit/implicit level resolution, bracket handling, run preparation inputs).
- **Important symbols/config:**
  - Object lifecycle: `ubidi_open*`, `ubidi_close`, `ubidi_getMemory`.
  - Mode/options: `ubidi_setReorderingMode`, `ubidi_setReorderingOptions`, inverse/reorder flags.
  - Main pipeline: `getDirProps` → `resolveExplicitLevels`/`checkExplicitLevels` → `resolveImplicitLevels` → `adjustWSLevels`.
  - Bracket algorithm helpers: `BracketData`, `bracketProcess*`, `fixN0c`.
  - State-machine tables: `impTabProps`, `impTab_*`, `impAct*` encode W/N/I behavior per mode.
- **Dependencies:** ICU unicode APIs (`u_charDirection`, `u_getBidiPairedBracket`, UTF-16 macros), low-level props (`ubidi_props.*`), internal structs/macros (`ubidiimp.h`), ICU memory utils.
- **Integration role:** Produces `dirProps`, `levels`, flags, isolate/bracket state, and metadata consumed by line/run/mapping logic in `ubidiln.cpp`.
- **Risks/edge cases:**
  - Large, stateful algorithm with many mode-specific paths (default, inverse, numbers special, runs-only).
  - Memory growth paths (`realloc`) and multiple dynamic buffers.
  - Subtle correctness around isolates/FSI/PDI, overrides, streaming mode, and contextual prologue/epilogue.
  - Recursive `fixN0c` bracket-context adjustments are correctness-sensitive.
- **Study notes:** Trace `ubidi_setPara()` control flow first; then follow one mixed paragraph through explicit levels and implicit resolution; separately map inverse modes and insert/remove mark behavior.

## `sources/gaming/wine/libs/icucommon/ubidi_props.cpp`
- **Purpose:** Runtime accessors for BiDi/shaping properties from compiled data tables.
- **Important symbols/config:**
  - Property APIs: `ubidi_getClass`, `ubidi_getMirror`, `ubidi_isBidiControl`, joining/bracket accessors.
  - `ubidi_addPropertyStarts` exports property boundary starts for `UnicodeSet` consumers.
  - `getMirror()` handles delta vs mirror-table lookup.
- **Dependencies:** `ubidi_props_data.h` singleton tables, `utrie2` lookup, ICU property enums/types.
- **Integration role:** Supplies character classification and paired-bracket info used heavily by `ubidi.cpp` rule processing.
- **Risks:** Data/schema mismatch would corrupt classification globally; mirror lookup uses linear scan on mirror table (small but still behavior-critical).
- **Study notes:** Validate bit extraction macros against `ubidi_props.h`; understand trie lookup + mirror indirection before touching classification logic.

## `sources/gaming/wine/libs/icucommon/ubidi_props.h`
- **Purpose:** Internal contract for BiDi property data layout, masks, and accessor declarations.
- **Important symbols/config:**
  - Data identity/version constants (`UBIDI_DATA_NAME/TYPE`, format bytes).
  - `indexes[]` layout (`UBIDI_IX_*`).
  - 16-bit property word bitfields (`UBIDI_*_SHIFT`, masks, mirror delta extraction).
  - Mirror table encoding (`UBIDI_GET_MIRROR_CODE_POINT`, `UBIDI_GET_MIRROR_INDEX`).
- **Dependencies:** ICU core types and data-swap/set internals.
- **Integration role:** Defines decoding rules consumed by `ubidi_props.cpp` and assumed by generated data.
- **Risks:** Any bitfield/index constant drift breaks all property interpretation silently.
- **Study notes:** Treat as ABI-like; changes require coordinated regeneration/validation of `ubidi_props_data.h`.

## `sources/gaming/wine/libs/icucommon/ubidi_props_data.h`
- **Purpose:** Machine-generated static BiDi property dataset (trie/indexes/mirror/joining arrays + singleton init).
- **Important symbols/config:**
  - `ubidi_props_indexes`, `ubidi_props_trieIndex`, `ubidi_props_mirrors`, `ubidi_props_jgArray*`.
  - `ubidi_props_singleton` binds raw arrays into `UTrie2` + metadata.
- **Dependencies:** Included only from `ubidi_props.cpp` (`INCLUDED_FROM_UBIDI_PROPS_C` gate).
- **Integration role:** Data backend for all BiDi property queries in this ICU slice.
- **Risks:** Generated artifact; manual edits are high-risk and non-maintainable; version/index mismatch can cause systemic misclassification.
- **Study notes:** Don’t hand-edit; trace generation tooling (`genprops/bidipropsbuilder.cpp`) when investigating data issues.

## `sources/gaming/wine/libs/icucommon/ubidiimp.h`
- **Purpose:** Internal BiDi engine types, macros, flags, constants, and `UBiDi` struct definition.
- **Important symbols/config:**
  - DirProp enum aliases (`L`, `R`, `EN`, …, `FSI/LRI/RLI/PDI`, `ENL/ENR`).
  - Flag masks (`MASK_LTR/RTL`, `MASK_EXPLICIT`, `MASK_ISO`, `MASK_WS`, etc.).
  - Core structs: `UBiDi`, `Run`, `Para`, `Isolate`, `BracketData`, `InsertPoints`.
  - Memory helper macros (`getDirPropsMemory`, `getRunsMemory`, etc.) and validity/argument guard macros.
- **Dependencies:** ICU public BiDi/uchar headers + low-level property header.
- **Integration role:** Shared internal foundation for `ubidi.cpp` (analysis/resolution) and `ubidiln.cpp` (runs/mapping APIs).
- **Risks:** Macro-heavy; subtle bit/flag misuse can break invariants broadly. Notable suspicious line: `PURE_DIRPROP(prop)` appears malformed in provided snapshot and should be verified in-source.
- **Study notes:** Build a quick map of `UBiDi` field lifecycle (set/consumed/reset) to reason about correctness and memory ownership.

## `sources/gaming/wine/libs/icucommon/ubidiln.cpp`
- **Purpose:** Line-level operations and logical/visual mapping over resolved BiDi levels/runs.
- **Important symbols/config:**
  - Line extraction: `ubidi_setLine` (must stay within one paragraph).
  - Level/run accessors: `ubidi_getLevels`, `ubidi_getLevelAt`, `ubidi_getLogicalRun`, `ubidi_getVisualRun`, `ubidi_countRuns`.
  - Run construction/reordering: `ubidi_getRuns`, `reorderLine`, `setTrailingWSStart`.
  - Mapping APIs: `ubidi_getVisualIndex`, `ubidi_getLogicalIndex`, `ubidi_getLogicalMap`, `ubidi_getVisualMap`, `ubidi_invertMap`.
- **Dependencies:** Requires precomputed `dirProps/levels` and metadata from `ubidi_setPara` in `ubidi.cpp`.
- **Integration role:** Converts algorithm output into consumable runs and index maps for rendering/editing pipelines.
- **Risks:** Complex handling of inserted marks and removed controls can produce off-by-one/map-nowhere errors if modified carelessly; shared paragraph arrays in line objects require strict non-mutating behavior.
- **Study notes:** Test mentally with three cases: trivial LTR/RTL, mixed with trailing WS, and mixed with insert/remove options to understand map adjustments.

