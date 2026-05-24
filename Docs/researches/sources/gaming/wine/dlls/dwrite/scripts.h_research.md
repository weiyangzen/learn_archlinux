# Research: sources/gaming/wine/dlls/dwrite/scripts.h

Source group: `group-018807-4281d6eb6038`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dwrite/scripts.c`
- **Purpose**: Auto-generated Unicode Script lookup data (`Unicode 17.0.0 Scripts.txt`) for DirectWrite shaping logic in Wine.
- **Important symbols/config**:
  - `const unsigned short wine_scripts_table[10934]`
  - Clearly partitioned into `level 1 offsets`, `level 2 offsets`, `level 3 offsets`, and `values`, indicating a compressed multi-level lookup table.
  - Header warns `DO NOT EDIT` and points to generation source.
- **Dependencies**: Only `windef.h`; this file is data-only in the snippet.
- **Integration role**: Provides the raw mapping from code points to internal script IDs used by shaping components (likely consumed by helper lookup code elsewhere).
- **Risks**:
  - Regeneration required for Unicode updates; stale generated data can desync script classification.
  - Hand edits are unsafe and likely to break table structure.
  - Table format is opaque without generator/consumer code, making debugging harder.
- **Study notes**:
  - Treat as generated artifact, not business logic.
  - For behavior changes, inspect the generator and the lookup function that traverses these levels.

### `sources/gaming/wine/dlls/dwrite/scripts.h`
- **Purpose**: Auto-generated enum of Unicode script IDs aligned with the script table.
- **Important symbols/config**:
  - `enum unicode_script_id` from `Script_Unknown = 0` through `Script_Tulu_Tigalari = 170`.
  - `Script_LastId = 170` provides a boundary constant.
- **Dependencies**: None in snippet; consumed by shapers and script resolution code.
- **Integration role**: Canonical numeric script IDs shared across shaping/classification paths; values must match `scripts.c` table entries.
- **Risks**:
  - Any mismatch between this enum and generated table values causes incorrect script routing.
  - External assumptions about fixed numeric values can break if enum is regenerated.
- **Study notes**:
  - Version-tagged to Unicode 17.0.0; review both `.h` and `.c` together when updating Unicode data.

### `sources/gaming/wine/dlls/dwrite/shape.c`
- **Purpose**: Core glyph shaping orchestration (feature collection/merge, script+language resolution, GSUB/GPOS application, feature queries).
- **Important symbols/config**:
  - Cache lifecycle: `create_scriptshaping_cache()`, `release_scriptshaping_cache()`.
  - Script/language fallback:
    - Script fallback order: `DFLT` → `dflt` → `latn`.
    - Language fallback: requested language → `dflt`.
  - Feature APIs:
    - `shape_add_feature_full()`, `shape_enable_feature()`, `shape_merge_features()`, `shape_start_next_stage()`.
  - Shaper selection:
    - `shape_set_shaper()` picks `arabic_shaper` for `Script_Arabic`/`Script_Syriac`; otherwise `default_shaper`.
  - Main flows:
    - `shape_get_glyphs()` builds GSUB feature set (`ccmp`, `locl`, `rlig`, plus direction/vertical/horizontal sets) and applies substitutions.
    - `shape_get_positions()` builds GPOS feature set (`abvm`, `blwm`, `mark`, `mkmk`, plus horizontal positioning features) and applies positioning.
  - Feature discovery/check:
    - `shape_get_typographic_features()`
    - `shape_check_typographic_feature()`
- **Dependencies**:
  - Internal: `dwrite_private.h`, `scripts.h`, `winternl.h`.
  - Debug/logging: `wine/debug.h`.
  - Heavy reliance on `opentype_layout_*` and `opentype_*` helper APIs.
- **Integration role**:
  - Central bridge between text run metadata (script, language, direction, user features) and OpenType GSUB/GPOS execution.
  - Produces glyph IDs, advances, and feature applicability used by higher-level DirectWrite text layout.
- **Risks**:
  - **Potential index initialization hazard**: several call sites invoke `shape_get_script_lang_index()` and then use `script_index/language_index` without checking return value; safety depends on downstream functions tolerating unresolved script/lang.
  - Feature merge semantics are non-trivial (global vs per-range flags, fallback flags, stage min/max behavior); regressions likely if modified casually.
  - Direction/sideways-specific feature toggles (`rtla`/`rtlm`, `ltra`/`ltrm`, `vert`) are easy to misconfigure and can silently affect shaping output.
- **Study notes**:
  - Read with the OpenType layout helper implementation to verify unresolved-script behavior.
  - Test matrix should include RTL/LTR, vertical text, and user feature ranges.

### `sources/gaming/wine/dlls/dwrite/unixlib.h`
- **Purpose**: Unix-call ABI contract for dwrite font backend operations in Wine.
- **Important symbols/config**:
  - Parameter structs for each backend call (`create_font_object`, `get_glyph_outline`, `get_glyph_advance`, bitmap/bbox/metrics, etc.).
  - Dispatch enum `font_backend_funcs` (`unix_process_attach` … `unix_get_design_glyph_metrics`, `unix_funcs_count`).
  - `UNIX_CALL(func, params)` macro wraps `WINE_UNIX_CALL`.
- **Dependencies**:
  - System/Windows headers: `stdarg.h`, `windef.h`, `winternl.h`, `dwrite.h`.
  - Internal ABI/types: `dwrite_private.h`, `wine/unixlib.h`.
- **Integration role**:
  - Defines boundary between PE-side dwrite code and Unix-side font engine implementation, passing opaque font object handles (`UINT64 object`) and IO buffers.
- **Risks**:
  - ABI fragility: field layout/type changes require synchronized updates on both call endpoints.
  - Opaque handle lifetime issues if create/release ordering is wrong.
  - Buffer ownership/size assumptions (bitmap, outline, metrics pointers) can cause memory errors if contracts drift.
- **Study notes**:
  - Validate every struct against Unix-side implementation when changing types or adding calls.
  - Keep enum order stable; it is effectively a dispatch table index contract.

