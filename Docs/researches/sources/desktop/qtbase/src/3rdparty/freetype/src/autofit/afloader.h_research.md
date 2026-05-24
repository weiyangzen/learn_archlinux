# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afloader.h

Source group: `group-013915-406f63cc68c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/aflatin.c`
- **Purpose**
  - Core Latin-script auto-hinter implementation: computes global metrics (stems/blues), analyzes glyph geometry (segments/edges), and applies grid-fitting.
- **Important symbols/configuration**
  - `FLAT_THRESHOLD(x)`: heuristic for round-vs-flat decisions.
  - Metrics init path: `af_latin_metrics_init_widths`, `af_latin_metrics_init_blues`, `af_latin_metrics_check_digits`, `af_latin_metrics_init`.
  - Scaling path: `af_latin_metrics_scale_dim`, `af_latin_metrics_scale`.
  - Feature analysis: `af_latin_hints_compute_segments` → `af_latin_hints_link_segments` → `af_latin_hints_compute_edges`.
  - Blue handling: `af_latin_hints_compute_blue_edges`, blue flags (`AF_LATIN_BLUE_*`).
  - Hint application: `af_latin_hints_apply`, `af_latin_hint_edges`, stem snapping via `af_latin_compute_stem_width`.
  - Vertical separation/diacritic logic: tilde stretch/align helpers and `af_glyph_hints_apply_vertical_separation_adjustments`.
  - Render-mode switches in `af_latin_hints_init` (`MONO`, `LCD`, `LIGHT`, italic horizontal disable).
- **Dependencies**
  - FreeType core (`FT_Load_Glyph`, outlines, scaling, render modes).
  - Autofit internals: `afglobal.h`, `aflatin.h`, `afadjust.h`, hint structs/allocators.
  - HarfBuzz shaping path when enabled (`ft_hb_enabled`, shaper buffer/cluster APIs).
  - Adjustment DB lookup (`af_adjustment_database_lookup`) and reverse charmap hash.
- **Integration role**
  - Registered as `af_latin_writing_system_class` via `AF_DEFINE_WRITING_SYSTEM_CLASS`; called by generic loader/writing-system dispatch.
  - Supplies standard widths used by other module features (notably stem darkening in loader).
- **Risks**
  - Heavy heuristic tuning (many magic thresholds like 5, 20, 40, 48, 64): behavior can regress subtly across scripts/sizes.
  - Complex contour/segment merge logic and special-case accent movement can introduce edge-case distortions.
  - Optional HarfBuzz/non-HarfBuzz paths differ; cluster behavior mismatch risk.
  - Blue-zone absence disables style hinting by rewriting `glyph_styles` entries.
- **Study notes**
  - Trace execution in this order: metrics init/scale → detect features → blue assignment → edge hinting → point alignment → vertical separation adjustments.
  - Compare behavior per render mode and with/without `AF_NONBASE` to understand blue-zone applicability.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/aflatin.h`
- **Purpose**
  - Public/semi-public Latin hinter specification: constants, structs, flags, and function declarations.
- **Important symbols/configuration**
  - `AF_LATIN_CONSTANT(metrics,c)`: scales heuristics from UPEM 2048 baseline.
  - Blue property macros (`AF_LATIN_IS_*`) and runtime blue flags (`AF_LATIN_BLUE_*`).
  - Hinting flags (`AF_LATIN_HINTS_*`) and gate macros (`AF_LATIN_HINTS_DO_*`).
  - Data models: `AF_LatinBlueRec`, `AF_LatinAxisRec`, `AF_LatinMetricsRec`.
- **Dependencies**
  - `afhints.h` for shared hint/edge/width types and macros.
- **Integration role**
  - Contract between `aflatin.c` and other writing systems/autofit components; exposes reusable segment/edge compute functions.
- **Risks**
  - Bit-flag semantics must stay aligned with `aflatin.c`; drift causes mis-hinting.
  - `AF_LATIN_MAX_WIDTHS` hard cap (16) may truncate width diversity for unusual designs.
- **Study notes**
  - Read this header first to map field semantics before following `aflatin.c` flow.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afloader.c`
- **Purpose**
  - Glyph loading pipeline for autofit: face-global setup, per-glyph style resolution, optional emboldening (stem darkening), hint execution, and metric reconstruction.
- **Important symbols/configuration**
  - Lifecycle: `af_loader_init`, `af_loader_reset`, `af_loader_done`.
  - Main entry: `af_loader_load_glyph`.
  - Emboldening: `af_loader_embolden_glyph_in_slot`, `af_loader_compute_darkening`.
  - Uses `size->internal->autohint_metrics` and target mode to recompute scales.
  - Adjusts phantom points `pp1/pp2`, `lsb_delta/rsb_delta`, and final slot metrics.
- **Dependencies**
  - `afglobal`, `afhints`, `afmodule`, FreeType internals (`ftcalc`, glyph loader, outline ops).
  - Writing-system vtable (`style_metrics_scale`, `style_hints_init`, `style_hints_apply`, `style_metrics_getstdw`).
- **Integration role**
  - Central runtime bridge between FreeType glyph loading and script-specific hinters (`af_latin_*`, etc.).
  - Applies module properties (stem darkening toggles/params) to actual outline processing.
- **Risks**
  - Metric correction logic is intricate; small changes can break spacing consistency.
  - Embolden+scale-down compensation is heuristic and size/script dependent.
  - Commented limitation: no fractional x-position support for warper path.
- **Study notes**
  - Follow data mutation points: raw load → (optional) embolden/transform handling → script hints → advance/bbox recompute.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afloader.h`
- **Purpose**
  - Loader API and state struct declaration for autofit glyph processing.
- **Important symbols/configuration**
  - `AF_LoaderRec` fields: current `face/globals`, per-glyph `hints/metrics`, transform state, phantom points.
  - Declares `af_loader_load_glyph` and darkening helper.
- **Dependencies**
  - `afhints.h`, `afmodule.h`, `afglobal.h`.
- **Integration role**
  - Shared interface consumed by autofit module driver (`afmodule.c`) and implementation (`afloader.c`).
- **Risks**
  - State reuse is explicit; callers must reset lifecycle correctly to avoid stale face/style state.
- **Study notes**
  - Pair with `af_loader_load_glyph` implementation to understand which fields are transient vs persistent.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afmodule.c`
- **Purpose**
  - Autofitter module glue for FreeType: property service, module init/done, glyph-load callback, module/interface registration.
- **Important symbols/configuration**
  - Property set/get handlers for:
    - `fallback-script`, `default-script`
    - `increase-x-height`
    - `darkening-parameters`
    - `no-stem-darkening`
    - `glyph-to-script-map` (getter)
  - `af_autofitter_load_glyph`: constructs hints/loader and delegates to `af_loader_load_glyph`.
  - `FT_DEFINE_AUTOHINTER_INTERFACE` and `FT_DEFINE_MODULE`.
- **Dependencies**
  - `afglobal`, `afloader`, `aferrors`, FreeType module/service/property internals.
  - Optional dynamic HarfBuzz init/teardown.
  - Optional debug dump helpers under `FT_DEBUG_AUTOFIT`.
- **Integration role**
  - Entry point FreeType uses to expose and run autofit as a hinter module.
  - Control plane for runtime tuning via properties.
- **Risks**
  - Property validation is critical; malformed darkening params can destabilize rendering behavior.
  - Global debug hints path differs from normal path; debug-only behavior divergence possible.
- **Study notes**
  - Start here for high-level control flow, then descend into loader/writing-system code.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afmodule.h`
- **Purpose**
  - Defines extended module struct and declares module/autohinter interfaces.
- **Important symbols/configuration**
  - `AF_ModuleRec`: `fallback_style`, `default_script`, `no_stem_darkening`, `darken_params[8]`, optional `hb_funcs`.
  - Interface declarations: `af_autofitter_interface`, `autofit_module_class`.
- **Dependencies**
  - FreeType module/object headers; `ft-hb.h` for optional HarfBuzz dynamic hooks.
- **Integration role**
  - Shared ABI contract for module state accessed in `afmodule.c` and loader/darkening logic.
- **Risks**
  - Compile-time feature flags (`FT_CONFIG_OPTION_USE_HARFBUZZ*`) change struct shape/behavior; callers must respect guards.
- **Study notes**
  - Map fields directly to property handlers in `afmodule.c`.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afranges.c`
- **Purpose**
  - Data table of Unicode ranges per script for script/style assignment, plus non-base subsets used to suppress blue-zone effects on marks/diacritics.
- **Important symbols/configuration**
  - Arrays `af_<script>_uniranges[]` and `af_<script>_nonbase_uniranges[]`, terminated by `(0,0)`.
  - Conditional blocks for `AF_CONFIG_OPTION_INDIC` and `AF_CONFIG_OPTION_CJK`.
  - Comments define ordering assumptions for style coverage computation and fallback-script behavior.
- **Dependencies**
  - `afranges.h`; consumed by style coverage logic (referenced comment: `af_face_globals_compute_style_coverage`).
- **Integration role**
  - Feeds `glyph_styles` mapping with script and non-base properties, affecting which hinter runs and whether blue zones apply.
- **Risks**
  - Range mistakes or subset violations can misclassify scripts or mark base/non-base incorrectly.
  - Unicode evolution requires periodic updates; stale ranges reduce correctness for newer code points.
- **Study notes**
  - For script bugs, verify both primary and non-base ranges, and style ordering assumptions noted in header comments.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afranges.h`
- **Purpose**
  - Declares all script range arrays via macro expansion over `afscript.h`.
- **Important symbols/configuration**
  - Two macro passes over `afscript.h`:
    - declare `af_<script>_uniranges`
    - declare `af_<script>_nonbase_uniranges`
- **Dependencies**
  - `aftypes.h`, `afscript.h`.
- **Integration role**
  - Central declaration layer ensuring range symbols are generated consistently with script registry.
- **Risks**
  - Macro-contract coupling: script list changes in `afscript.h` require matching definitions in `afranges.c`.
- **Study notes**
  - Useful for quickly enumerating expected range symbols when adding/removing scripts.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afscript.h`
- **Purpose**
  - Master script registry (macro list) for autofit: script identifiers, display names, HarfBuzz tags, hint direction preference, and standard-character strings.
- **Important symbols/configuration**
  - `SCRIPT(...)` entries encode:
    - script key (`latn`, `cyrl`, etc.)
    - `HB_SCRIPT_*` or `HB_SCRIPT_INVALID` for fallback scripts
    - hinting direction (`HINTING_BOTTOM_TO_TOP` / `HINTING_TOP_TO_BOTTOM`)
    - UTF-8 sample chars used for standard stem extraction.
  - Includes optional `AF_CONFIG_OPTION_INDIC` and `AF_CONFIG_OPTION_CJK` blocks.
- **Dependencies**
  - Consumed by multiple macro expansions across autofit code (`afranges.h`, likely style/script tables).
- **Integration role**
  - Single source of truth tying script metadata to shaping and metric initialization behavior.
- **Risks**
  - Poor standard-character choices can degrade width/blue derivation quality.
  - Incorrect direction flag can flip edge-order assumptions in hinting.
- **Study notes**
  - Treat as authoritative script catalog; when debugging script-specific hinting, verify this metadata first.

