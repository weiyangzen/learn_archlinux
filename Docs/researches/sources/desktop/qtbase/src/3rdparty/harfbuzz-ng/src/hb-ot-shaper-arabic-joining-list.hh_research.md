# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-arabic-joining-list.hh

Source group: `group-013971-44cef51dfffc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shape-normalize.cc`
- **Purpose:** Implements `_hb_ot_shape_normalize()`, a font-aware normalization pipeline (decompose → reorder marks → optional recompose) used before GSUB/GPOS.
- **Important symbols/config:** `decompose_current_character`, `decompose_multi_char_cluster`, `handle_variation_selector_cluster`, `HB_OT_SHAPE_NORMALIZATION_MODE_*`, `normalizer_glyph_index()`, `HB_BUFFER_SCRATCH_FLAG_*` flags (space fallback, CGJ, variation selector fallback).
- **Dependencies:** `hb_buffer_t`, `hb_font_t`, `hb_unicode_funcs_t`, `hb_ot_shape_plan_t`, shaper callbacks (`decompose`, `compose`, `reorder_marks`).
- **Integration role:** Core pre-substitution normalization called from `hb_ot_substitute_default()` in `hb-ot-shape.cc`.
- **Risks:** Behavior is highly branchy around missing glyphs/variation selectors; short-circuit modes trade canonical equivalence for speed; mark reorder is O(n²) bounded by `HB_OT_SHAPE_MAX_COMBINING_MARKS`.
- **Study notes:** Track buffer index/output mechanics (`next_glyph`, `output_glyph`, `skip_glyph`, `sync`) to understand cluster mutation safety.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shape-normalize.hh`
- **Purpose:** Declares normalization modes, API, and normalization context object.
- **Important symbols/config:** `hb_ot_shape_normalization_mode_t`, `_hb_ot_shape_normalize`, `hb_ot_shape_normalize_context_t`, `override_decompose_and_compose`.
- **Dependencies:** `hb.hh`, `hb-unicode.hh`, forward `hb_ot_shape_plan_t`.
- **Integration role:** Shared contract between shapers and normalization engine; enables per-shaper Unicode compose/decompose overrides.
- **Risks:** Function-pointer overrides must preserve canonical logic expectations; incorrect override can break script shaping.
- **Study notes:** `normalizer_glyph_index()` macro aliases a temporary buffer var (`var1.u32`) used across normalization/mapping.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shape.cc`
- **Purpose:** Main OpenType shaping pipeline and plan compilation logic.
- **Important symbols/config:** `hb_ot_shape_planner_t::compile`, `hb_ot_shape_internal`, `hb_set_unicode_props`, `hb_ot_substitute_pre/post`, `hb_ot_position`, feature arrays (`common_features`, `horizontal_features`), plan flags (`apply_gpos`, `apply_kern`, `apply_kerx`, `fallback_mark_positioning`, etc.).
- **Dependencies:** OT/AAT layout modules, shaper registry (`hb-ot-shaper.hh`), normalization, fallback modules, Unicode utilities.
- **Integration role:** Central orchestrator from text codepoints to positioned glyphs; exports public helpers (`hb_ot_shape_plan_collect_lookups`, `hb_ot_shape_glyphs_closure`, feature-tag query).
- **Risks:** Many conditional codepaths behind compile flags and script/direction logic; order-sensitive stages (mask setup, fallback handling, default-ignorable behavior) can regress shaping subtly.
- **Study notes:** Use this as the control-flow map; then drill into script shapers (Arabic/Hangul/Hebrew/Indic) and normalization hooks.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shape.h`
- **Purpose:** Public C API declarations for OT-shaping helper queries.
- **Important symbols/config:** `hb_ot_shape_glyphs_closure`, `hb_ot_shape_plan_collect_lookups`, `hb_ot_shape_plan_get_feature_tags`, `HB_OT_SHAPE_BUFFER_FORMAT_SERIAL`, `hb_ot_shape_get_buffer_format_serial`.
- **Dependencies:** `hb.h`; included via `<hb-ot.h>`.
- **Integration role:** Exposes introspection/query APIs to consumers, not the internal shaping loop.
- **Risks:** Buffer format serial must stay in sync with internal struct layout changes.
- **Study notes:** Minimal surface, mostly forwards to internals in `hb-ot-shape.cc`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shape.hh`
- **Purpose:** Internal C++ definitions for OT shape plan key, planner, and plan object.
- **Important symbols/config:** `hb_ot_shape_plan_key_t` (feature-variation indices), `hb_ot_shape_plan_t` bitfields and masks, `collect_lookups()`, `hb_ot_shape_planner_t`.
- **Dependencies:** `hb-ot-map.hh`, `hb-aat-map.hh`, layout feature-variation APIs.
- **Integration role:** Data backbone passed through full shaping pipeline.
- **Risks:** Dense bitfield state can be hard to reason about; compile-time feature flags change object behavior.
- **Study notes:** Read with `compile()` implementation in `hb-ot-shape.cc` for full semantics.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-arabic-fallback.hh`
- **Purpose:** Builds/applies synthetic Arabic GSUB fallback lookups when font/script features are insufficient.
- **Important symbols/config:** `arabic_fallback_features`, synthesis helpers (`*_single`, `*_ligature`), `arabic_fallback_plan_t`, `arabic_fallback_plan_init_unicode`, `arabic_fallback_plan_init_win1256`, `arabic_fallback_plan_shape`.
- **Dependencies:** Arabic shaping tables (`shaping_table`, ligature tables), OT GSUB serializer/accelerator types.
- **Integration role:** Invoked as GSUB pause callback from Arabic shaper.
- **Risks:** Heuristic Windows-1256 detection can misclassify unusual fonts; synthetic lookups must match glyph availability precisely.
- **Study notes:** This is the compatibility layer for legacy/non-standard Arabic fonts.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-arabic-joining-list.hh`
- **Purpose:** Generated script whitelist for Arabic-joining behavior.
- **Important symbols/config:** `has_arabic_joining(hb_script_t)`.
- **Dependencies:** Generated from Unicode ArabicShaping/Scripts data.
- **Integration role:** Fast gate for whether Arabic joining data applies to a script.
- **Risks:** Must be regenerated with Unicode updates; stale list can miss new scripts.
- **Study notes:** Marked generated; edit generator inputs, not this file.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-arabic-pua.hh`
- **Purpose:** Generated packed lookup tables for Arabic PUA mapping (simple/traditional).
- **Important symbols/config:** `_hb_arabic_pua_u8`, `_hb_arabic_pua_u16`, `_hb_arabic_pua_simp_map`, `_hb_arabic_pua_trad_map`.
- **Dependencies:** Generated by `gen-arabic-pua.py`.
- **Integration role:** Provides efficient mapping helpers for Arabic shaping fallback paths.
- **Risks:** Opaque compressed tables are hard to audit manually; regeneration correctness is critical.
- **Study notes:** Treat as data artifact; verify with generator + Unicode test corpus.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-arabic-table.hh`
- **Purpose:** Generated Arabic joining/shape data and ligature tables.
- **Important symbols/config:** `joining_type()`, `shaping_table`, `SHAPING_TABLE_FIRST/LAST`, `ligature_table`, `ligature_mark_table`, `ligature_3_table`.
- **Dependencies:** Unicode ArabicShaping/Blocks/UnicodeData inputs.
- **Integration role:** Core data source for Arabic state machine and fallback lookup synthesis.
- **Risks:** Data drift vs Unicode versions impacts joining correctness.
- **Study notes:** Essential reference for fallback substitutions and joining classification.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-arabic-win1256.hh`
- **Purpose:** Encodes a static GSUB-like fallback table for Windows-1256 Arabic fonts using macro-based binary table construction.
- **Important symbols/config:** OT table-building macros, `arabic_win1256_gsub_lookups`, manifest entries for `init/medi/fina/rlig`.
- **Dependencies:** Included twice pattern (`OT_MEASURE`) to compute sizes then emit data.
- **Integration role:** Secondary Arabic fallback path when Unicode-form synthesis is not suitable.
- **Risks:** Macro-heavy binary layout is fragile; small macro changes can corrupt table offsets.
- **Study notes:** Avoid manual edits unless fully validating emitted offsets and lookup semantics.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-arabic.cc`
- **Purpose:** Arabic-script shaper implementation (feature collection, joining state machine, fallback triggering, `stch` postprocess, mark reorder).
- **Important symbols/config:** `arabic_state_table`, `arabic_action_t`, `collect_features_arabic`, `setup_masks_arabic_plan`, `arabic_fallback_shape`, `record_stch`, `apply_stch`, `reorder_marks_arabic`, `_hb_ot_shaper_arabic`.
- **Dependencies:** Arabic tables/fallback modules, buffer scratch flags, OT shaper hooks.
- **Integration role:** Script-specific behavior plugged into generic OT pipeline via `hb_ot_shaper_t`.
- **Risks:** Joining and stretch logic is stateful and sensitive to context/cluster boundaries; fallback plan initialization uses atomics and lazy construction.
- **Study notes:** Key file for understanding Arabic shaping decisions beyond pure GSUB.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-arabic.hh`
- **Purpose:** Arabic shaper internal interface declarations.
- **Important symbols/config:** `data_create_arabic`, `data_destroy_arabic`, `setup_masks_arabic_plan`, forward `arabic_shape_plan_t`.
- **Dependencies:** `hb-ot-shaper.hh`.
- **Integration role:** Header glue for Arabic shaper internals across compilation units.
- **Risks:** Low; mostly declarations.
- **Study notes:** Read alongside `hb-ot-shaper-arabic.cc`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-default.cc`
- **Purpose:** Defines default (and AAT “dumber”) shaper vtables.
- **Important symbols/config:** `_hb_ot_shaper_default`, `_hb_ot_shaper_dumber`; normalization and zero-mark policy defaults.
- **Dependencies:** `hb-ot-shaper.hh`; conditional AAT build.
- **Integration role:** Baseline script behavior and AAT fallback mode when specialized shaper isn’t used.
- **Risks:** Small config changes here affect many scripts globally.
- **Study notes:** Useful baseline when comparing script-specific shaper customizations.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-hangul.cc`
- **Purpose:** Hangul-specific preprocessing and mask setup (algorithmic compose/decompose and tone-mark handling).
- **Important symbols/config:** `collect_features_hangul`, `override_features_hangul` (disable `calt`), `preprocess_text_hangul`, jamo feature tags (`ljmo/vjmo/tjmo`), `_hb_ot_shaper_hangul`.
- **Dependencies:** Unicode Hangul composition constants, font glyph availability checks, buffer mutation APIs.
- **Integration role:** Runs before generic substitution to shape syllables into expected precomposed/decomposed forms.
- **Risks:** Reordering and decomposition logic can affect cluster boundaries; dotted-circle insertion and tone behavior depend on glyph width heuristics.
- **Study notes:** Good example of script-specific preprocessing rather than relying solely on GSUB.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-hebrew.cc`
- **Purpose:** Hebrew custom compose fallback and mark reordering.
- **Important symbols/config:** `compose_hebrew` (presentation forms when no mark GPOS), `reorder_marks_hebrew`, `_hb_ot_shaper_hebrew` (`gpos_tag='hebr'`).
- **Dependencies:** Normalization compose callback path; Unicode categories/combining classes.
- **Integration role:** Injects Hebrew-specific normalization behavior into generic normalize/reorder stages.
- **Risks:** Legacy presentation-form fallback intentionally diverges from strict normalization; may interact with font-specific expectations.
- **Study notes:** Focus on guarded fallback (`!plan->has_gpos_mark`) and special-case compositions.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-indic-machine.hh`
- **Purpose:** Generated Ragel state machine for Indic syllable segmentation/classification.
- **Important symbols/config:** `indic_syllable_type_t`, `find_syllables_indic`, `found_syllable` macro, large transition tables, `indic_category()/indic_position()` buffer vars.
- **Dependencies:** `hb-ot-shaper-indic.hh`, OT layout headers, generated category enums.
- **Integration role:** Produces syllable boundaries/types consumed by Indic shaping logic; sets broken-syllable scratch flag.
- **Risks:** Auto-generated DFA is hard to debug manually; category mapping errors propagate into syllable classification failures.
- **Study notes:** Treat as generated engine; debug via input categories and resulting `info[i].syllable()` tags.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-indic-table.cc`
- **Purpose:** Generated compressed mapping from Unicode codepoint to Indic category+position plus inclusion of Indic/Khmer/Myanmar machine headers.
- **Important symbols/config:** `hb_indic_get_categories`, packed arrays (`_hb_indic_values`, `_hb_indic_u8`), `INDIC_COMBINE_CATEGORIES`.
- **Dependencies:** `hb-ot-shaper-indic.hh`, generated machine headers, Unicode property source files.
- **Integration role:** Fundamental data provider for Indic-family shapers’ per-codepoint classification.
- **Risks:** Stale generator inputs or packing bugs can silently break shaping across multiple scripts.
- **Study notes:** This is data plumbing; validate by regeneration and script-specific shaping regression tests.

