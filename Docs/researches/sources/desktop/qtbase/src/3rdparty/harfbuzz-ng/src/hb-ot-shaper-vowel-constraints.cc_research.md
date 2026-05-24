# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-vowel-constraints.cc

Source group: `group-013972-1be78dc8b915`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-indic.cc`
- **Purpose:** Full Indic OpenType shaper implementation (feature staging, syllable setup, initial/final reordering, normalization hooks).
- **Important symbols/config:** `indic_config_t`/`indic_configs[]` (per-script virama, Reph mode/position, old/new spec), `indic_features[]`, `indic_shape_plan_t`, `hb_indic_would_substitute_feature_t`.
- **Dependencies:** `hb-ot-shaper-indic-machine.hh` (syllable FSM), `hb-ot-shaper-vowel-constraints.hh`, `hb-ot-layout.hh`, common syllabic helpers.
- **Integration role:** Provides `_hb_ot_shaper_indic` entry in OT pipeline; allocates/uses buffer vars (`indic_category`, `indic_position`, `syllable`) and applies script-specific ordering/masks before/after GSUB stages.
- **Risks:** Reordering code is heuristic-heavy and compatibility-tuned (many Windows/legacy quirks); extensive `memmove` + cluster merge logic is easy to regress; old/new-spec behavior is subtle.
- **Study notes:** Trace flow in order: `collect_features_indic` → `setup_syllables_indic` → `initial_reordering_indic` → feature stages → `final_reordering_indic`; focus on base consonant search, Reph relocation, and `pref` handling.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-indic.hh`
- **Purpose:** Shared Indic position model + category API declaration.
- **Important symbols/config:** `ot_position_t` enum (`POS_PRE_M`, `POS_BASE_C`, `POS_POST_C`, etc.); `hb_indic_get_categories()`.
- **Dependencies:** `hb-ot-shaper-syllabic.hh` and core `hb.hh`.
- **Integration role:** Used by Indic/Khmer/Myanmar shapers and machine code for positional tagging.
- **Risks:** Position enum ordering is semantic; changes can silently break sort/reorder logic.
- **Study notes:** Keep this aligned with any logic that compares numeric positions (sort callbacks, range checks).

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-khmer-machine.hh`
- **Purpose:** Generated Khmer syllable state machine.
- **Important symbols/config:** `khmer_category()` buffer var macro, `khmer_syllable_type_t`, `find_syllables_khmer()`, `found_syllable` macro with 4-bit serial packing.
- **Dependencies:** `hb-ot-layout.hh`, `hb-ot-shaper-indic.hh`.
- **Integration role:** Called by Khmer shaper to classify clusters and set broken-syllable scratch flag.
- **Risks:** Generated table blob is not hand-maintainable; serial wraps at 16 by design; accidental manual edits are brittle.
- **Study notes:** Treat as generated artifact; inspect `.rl` source for logic changes, not this table file.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-khmer.cc`
- **Purpose:** Khmer shaper (feature scheduling, syllable setup, reorder, normalization tweaks).
- **Important symbols/config:** `khmer_features[]`, `KHMER_*` indices, `khmer_shape_plan_t::mask_array`, `reorder_consonant_syllable()`.
- **Dependencies:** Khmer machine, Indic category provider, OT layout, common dotted-circle insertion.
- **Integration role:** `_hb_ot_shaper_khmer`; applies Khmer-specific COENG/RO and left-matra movement, enables `clig`, disables `liga`.
- **Risks:** Reorder uses in-place moves/cluster merges; `num_coengs <= 2` and `cfar` marking are behavior-critical compatibility heuristics.
- **Study notes:** Compare feature timing vs Indic/Myanmar: Khmer applies basic features together (no pause between each), then clears syllable var.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-myanmar-machine.hh`
- **Purpose:** Generated Myanmar syllable state machine.
- **Important symbols/config:** `myanmar_category()`, `myanmar_position()`, `myanmar_syllable_type_t`, `find_syllables_myanmar()`.
- **Dependencies:** `hb-ot-layout.hh`, `hb-ot-shaper-indic.hh`.
- **Integration role:** Cluster segmentation and broken-cluster detection for Myanmar reordering.
- **Risks:** Large generated transition tables; correctness depends on category mapping consistency.
- **Study notes:** Like Khmer machine, update via `.rl`/generator path rather than hand editing.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-myanmar.cc`
- **Purpose:** Myanmar shaper plus special Zawgyi no-op shaper.
- **Important symbols/config:** `myanmar_basic_features[]`, `myanmar_other_features[]`, category checks (`M_Cat(...)`), `initial_reordering_consonant_syllable()`.
- **Dependencies:** Myanmar machine, Indic category provider, OT layout, syllabic dotted-circle helper.
- **Integration role:** `_hb_ot_shaper_myanmar` does category/position assignment and reorder; `_hb_ot_shaper_myanmar_zawgyi` disables shaping normalization/features.
- **Risks:** Category-driven positional FSM in code is compact but fragile; ordering assumptions (Kinzi detection, left-matra reversal) are easy to regress.
- **Study notes:** Reordering is mostly encoded in one loop over `myanmar_category`; that loop is the key to behavior.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-syllabic.cc`
- **Purpose:** Shared helpers for syllabic shapers.
- **Important symbols/config:** `hb_syllabic_insert_dotted_circles()`, `hb_syllabic_clear_var()`.
- **Dependencies:** Buffer scratch flags, font nominal glyph lookup, messaging hooks.
- **Integration role:** Inserts dotted-circle glyph into broken syllables for Indic/Khmer/Myanmar/USE; clears `syllable` var via GSUB pause callback.
- **Risks:** If font lacks U+25CC glyph, insertion is skipped; buffer rewrite path must preserve clusters/masks correctly.
- **Study notes:** Understand `repha_category` and `dottedcircle_position` parameters; they are script-engine customization points.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-syllabic.hh`
- **Purpose:** Declarations for shared syllabic helpers.
- **Important symbols/config:** API for dotted-circle insertion and syllable var clear.
- **Dependencies:** `hb-ot-shaper.hh`.
- **Integration role:** Thin cross-shaper interface layer.
- **Risks:** Minimal; mostly contract stability.
- **Study notes:** Use this to locate all shapers that rely on common broken-cluster handling.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-thai.cc`
- **Purpose:** Thai/Lao shaping preprocess + fallback PUA shaping.
- **Important symbols/config:** Consonant/mark classifiers, above/below state machines, `thai_pua_shape()`, `preprocess_text_thai()`.
- **Dependencies:** Core OT shaper interface; no script-specific machine file.
- **Integration role:** `_hb_ot_shaper_thai` preprocesses text (notably SARA AM decomposition/reordering), and optionally maps to legacy PUA glyphs when Thai GSUB is absent.
- **Risks:** Fallback depends on legacy PUA availability; script-specific reorder logic is intentionally heuristic and compatibility-driven.
- **Study notes:** Distinguish always-on SARA AM normalization from conditional PUA fallback (`plan->map.found_script[0]` check).

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-use-machine.hh`
- **Purpose:** Generated Universal Shaping Engine syllable FSM with iterator prefiltering.
- **Important symbols/config:** `use_syllable_type_t`, `use_category()`, `machine_index_t`, `find_syllables_use()` filters (CGJ skip, conditional ZWNJ handling).
- **Dependencies:** `hb-ot-shaper-syllabic.hh`, HarfBuzz iterator utilities.
- **Integration role:** Produces USE cluster boundaries/types and broken-cluster flagging.
- **Risks:** Complex generated machine + iterator adaptation; index mapping bugs can mis-tag syllables.
- **Study notes:** The prefilter pipeline before FSM execution is as important as transition tables.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-use-table.hh`
- **Purpose:** Generated Unicode-to-USE-category lookup tables.
- **Important symbols/config:** Category macros (`B`, `VPre`, `H`, etc.), packed arrays (`hb_use_u8`, `hb_use_u16`), `hb_use_get_category()`, dual layout for `HB_OPTIMIZE_SIZE`.
- **Dependencies:** USE category enum from machine header; Unicode data generated inputs.
- **Integration role:** Runtime category assignment in `setup_masks_use`.
- **Risks:** Generated-data drift versus expected Unicode version; macro namespace pollution (mitigated by `#undef`s at end).
- **Study notes:** Never hand-edit; regenerate from documented scripts/data set.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-use.cc`
- **Purpose:** Universal Shaping Engine (USE) runtime logic.
- **Important symbols/config:** Feature groups (`use_basic_features`, topographical and other features), `use_shape_plan_t` (`rphf_mask`, optional `arabic_plan`), callbacks (`record_rphf_use`, `record_pref_use`, `reorder_use`).
- **Dependencies:** USE machine/table, Arabic shaper plan/masks, vowel constraints preprocessor, syllabic dotted-circle helper.
- **Integration role:** `_hb_ot_shaper_use` orchestrates setup, feature application phases, reordering, topographical joining masks, and cleanup.
- **Risks:** Category mutation based on GSUB substitution flags is order-sensitive; reorder logic depends on category classes and ligature component checks.
- **Study notes:** Read feature pipeline in `collect_features_use` first; it defines when each callback observes buffer state.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-vowel-constraints.cc`
- **Purpose:** Generated preprocess pass injecting dotted circles into script-specific invalid vowel sequences.
- **Important symbols/config:** `_hb_preprocess_text_vowel_constraints()`, `_output_dotted_circle()`, large per-script codepoint pattern switch.
- **Dependencies:** `hb-ot-shaper-vowel-constraints.hh`; buffer rewrite API.
- **Integration role:** Called by Indic/USE preprocess stage before shaping proper.
- **Risks:** Data is compatibility-driven and generated from external invalid-cluster lists; manual changes are likely to be overwritten.
- **Study notes:** Behavior is disabled by `HB_NO_OT_SHAPER_VOWEL_CONSTRAINTS` or buffer flag `DO_NOT_INSERT_DOTTED_CIRCLE`.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper-vowel-constraints.hh`
- **Purpose:** Declaration of vowel-constraints preprocessing entry point.
- **Important symbols/config:** `_hb_preprocess_text_vowel_constraints(...)`.
- **Dependencies:** `hb-ot-shaper.hh`.
- **Integration role:** Shared include for shapers that need this normalization/preprocess rule set.
- **Risks:** Low; interface stability only.
- **Study notes:** Useful anchor when tracing where invalid-cluster fixes are applied.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-shaper.hh`
- **Purpose:** Core OT shaper interface + shaper dispatch policy.
- **Important symbols/config:** `hb_ot_shaper_t` callback contract, buffer var macros (`ot_shaper_var_u8_category`, `...auxiliary`), shaper registry macro list, `hb_ot_shaper_categorize()`.
- **Dependencies:** OT layout/shape/normalize core headers.
- **Integration role:** Central contract every script shaper implements; categorizer routes scripts/tags to `default`, `arabic`, `indic`, `khmer`, `myanmar`, `thai`, `use`, etc.
- **Risks:** Routing rules are nuanced (script + direction + GSUB tag); incorrect edits can globally misselect shapers.
- **Study notes:** For behavior debugging, always confirm selected shaper first via `hb_ot_shaper_categorize` logic before diving into script-specific files.

