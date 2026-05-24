# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-gsub-table.hh

Source group: `group-013968-8986f85afcf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-base-table.hh`

- **Purpose**: Implements OpenType `BASE` table parsing/runtime access/subsetting/sanitization for baseline coordinates, min/max extents, script/langsys scoping, and optional variation store support.
- **Important symbols/configuration**:
  - `BaseCoordFormat1/2/3`, `BaseCoord`: baseline coordinate variants; format 3 integrates `Device`/variation deltas.
  - `MinMax`, `FeatMinMaxRecord`, `BaseValues`, `BaseScript`, `BaseScriptList`, `Axis`, `BASE`: full BASE hierarchy.
  - `BASE::subset_varstore()` handles varstore instancing/remap (`base_variation_idx_map` rewrite).
  - Version gate: varStore only when `version >= 0x00010001`.
- **Dependencies**:
  - `hb-open-type.hh`, `hb-ot-layout-common.hh`.
  - Uses `ItemVariationStore`, `Device`, HarfBuzz serializer/sanitizer/subset plan maps and sets.
- **Integration role**:
  - Queried by shaping/layout APIs for baseline and min/max values (`get_baseline`, `get_min_max`).
  - Cooperates with subset pipeline to drop unused scripts/features and remap variation indices.
- **Risks/edge cases**:
  - `BaseCoordFormat2::get_coord()` has `/* TODO */` and currently ignores reference-glyph/point semantics.
  - Behavior depends on plan flags (`pinned_at_default`, `all_axes_pinned`, script/feature filters); incorrect plan state can silently prune needed data.
  - Var-index remap failures return false during subset; can drop BASE output.
- **Study notes**:
  - Follow the data flow: `BASE -> Axis -> BaseScriptList -> BaseScript -> BaseValues/MinMax`.
  - Compare with OpenType BASE spec to validate fallback behavior (`DFLT` script fallback and null-offset handling).

---

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-common.hh`

- **Purpose**: Core OpenType Layout shared infrastructure used by GSUB/GPOS/GDEF/MATH/variation paths: record/offset helpers, script-feature-lookup graph structures, class definitions, feature variations, device tables, and item variation stores.
- **Important symbols/configuration**:
  - Subset helper functors: `subset_offset_array`, `subset_record_array`, `serialize_math_record_array`.
  - Layout graph types: `Feature`, `LangSys`, `Script`, `Lookup`, `RecordListOf*`, `LookupOffsetList`.
  - Class defs: `ClassDefFormat1_3`, `ClassDefFormat2_4`, `ClassDef`; remap via `ClassDef_remap_and_serialize`.
  - Variation engine: `VarRegionList`, `VarData`, `ItemVariationStore`, `MultiItemVariationStore`, `DeltaSetIndexMap`, instancers.
  - Feature variations: `Condition*`, `ConditionSet`, `FeatureTableSubstitution*`, `FeatureVariations`.
  - Device handling: `HintingDevice`, `VariationDevice`, `Device`.
  - Compile-time feature switches: `HB_NO_VAR`, `HB_NO_HINTING`, `HB_NO_LAYOUT_FEATURE_PARAMS`, `HB_NO_BEYOND_64K`.
- **Dependencies**:
  - Depends on core HarfBuzz containers/utilities (`hb-set`, `hb-map`, `hb_hashmap`, serializers/sanitizers, iter pipelines).
  - Includes new layout component headers (`OT/Layout/Common/Coverage.hh`, `types.hh`) plus legacy compatibility aliases.
- **Integration role**:
  - Serves as the shared ABI/data-model layer all layout tables build on.
  - Central to closure, shaping dispatch, and subsetting consistency (index remapping, pruning, and serialization).
  - Bridges variable-font deltas into runtime positioning/substitution decisions.
- **Risks/edge cases**:
  - Several `Condition*::subset` branches are `TODO` and return false; format support is partial in subsetting.
  - Many paths rely on map/set completeness and strict index remapping; mismatches can invalidate lookup/feature references.
  - Complex delta serialization/packing (`VarData`, long/short word thresholds) is error-prone and sensitive to overflow/ordering.
  - Performance-sensitive code paths rely on caches (`hb_scalar_cache_t`) and heuristic branching.
- **Study notes**:
  - Start with `Lookup`, `Feature`, `LangSys`, `Script` for shaping graph basics.
  - Then read `ClassDef` and `Coverage` interactions for glyph classification.
  - Finally track variable-font flow: `ItemVariationStore` + `Device` + `FeatureVariations` condition evaluation.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-gdef-table.hh`

- **Purpose**: Thin wrapper header exposing GDEF implementation through `OT/Layout/GDEF/GDEF.hh`.
- **Important symbols/configuration**:
  - No local types/functions; only include guard and include directive.
- **Dependencies**:
  - Direct dependency: `OT/Layout/GDEF/GDEF.hh`.
- **Integration role**:
  - Compatibility/aggregation include point for callers expecting legacy file layout.
- **Risks/edge cases**:
  - Minimal local risk; behavior entirely delegated to included header.
- **Study notes**:
  - Real logic is in the included path; this file is primarily an API surface shim.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-gpos-table.hh`

- **Purpose**: Wraps GPOS definitions and provides out-of-class recursion dispatch implementations for `PosLookup`.
- **Important symbols/configuration**:
  - `PosLookup::dispatch_recurse_func<context_t>()` generic + specializations for:
    - `hb_closure_lookups_context_t`
    - `hb_ot_apply_context_t`
  - `HB_NO_OT_LAYOUT` guards runtime shaping/closure code.
- **Dependencies**:
  - `OT/Layout/GPOS/GPOS.hh`.
  - Uses face table access (`c->face->table.GPOS`), lookup accelerators, apply/closure contexts.
- **Integration role**:
  - Executes nested lookup recursion while preserving/restoring lookup state and match-position stacks during apply.
- **Risks/edge cases**:
  - State restoration correctness is critical; incorrect save/restore would corrupt apply context.
  - Assumes accelerator existence/path validity (`accel && accel->apply`).
- **Study notes**:
  - Compare recursion handling with GSUB counterpart; patterns are intentionally symmetric.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-layout-gsub-table.hh`

- **Purpose**: Wraps GSUB definitions and provides recursion helpers for substitution lookups, including closure-specific behavior.
- **Important symbols/configuration**:
  - `ExtensionSubst::is_reverse()`.
  - `SubstLookup::dispatch_recurse_func<context_t>()` generic + specializations for closure/apply.
  - `SubstLookup::closure_glyphs_recurse_func()` tracks sequence ranges for non-1:1 substitutions.
  - `HB_NO_OT_LAYOUT` guard.
- **Dependencies**:
  - `OT/Layout/GSUB/GSUB.hh`.
  - Uses GSUB table access, lookup accelerators, closure/apply contexts.
- **Integration role**:
  - Core recursion bridge for substitution execution and closure analysis in shaping/subsetting planning.
- **Risks/edge cases**:
  - Reverse/non-1:1 lookup handling is subtle; mistakes can break closure correctness.
  - Same context save/restore sensitivity as GPOS during recursive apply.
- **Study notes**:
  - Pay attention to `may_have_non_1to1()` impact on closure sets; it affects conservative glyph retention.

