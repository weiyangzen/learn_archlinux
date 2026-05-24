# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/aferrors.h

Source group: `group-013914-79475ca08ffe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afcjk.c`
- **Purpose:** Full CJK autofit implementation (metrics discovery, blue-zone setup, feature detection, edge/stem fitting, point alignment) and writing-system class registration.
- **Important symbols/config:** `AF_CONFIG_OPTION_CJK` gate; `af_cjk_metrics_init_widths`, `af_cjk_metrics_init_blues`, `af_cjk_metrics_scale_dim`, `af_cjk_hints_detect_features`, `af_cjk_hint_edges`, `af_cjk_hints_apply`; `AF_LIGHT_MODE_*` thresholds; `AF_DEFINE_WRITING_SYSTEM_CLASS(af_cjk_writing_system_class, ...)`.
- **Dependencies:** FreeType core (`FT_Load_Glyph`, `FT_Outline`, scaling math), shared autofit core (`afhints`, `aflatin` segment/link helpers, `afglobal` style/script metadata), optional HarfBuzz shaping buffer path.
- **Integration role:** Provides the CJK writing-system backend used by autofit style classes; also reused by Indic backend for large parts of behavior.
- **Risks:** Many heuristic constants and threshold branches can cause script/font-specific regressions; skipped stem alignment fallback/interpolation paths are complex; behavior depends on cmap/HarfBuzz availability and glyph mapping to single-glyph clusters.
- **Study notes:** Trace the pipeline in order: metrics init → scale → detect segments/edges → blue-edge tagging → edge hinting → strong/weak point interpolation. Pay attention to how `major_dir`, serif handling, and `AF_EDGE_DONE` drive control flow.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afcjk.h`
- **Purpose:** Type and API contract for CJK autofit metrics/hinting.
- **Important symbols/config:** Blue-property macros (`AF_CJK_IS_TOP_BLUE`, `AF_CJK_IS_HORIZ_BLUE`), limits (`AF_CJK_MAX_WIDTHS`), flags (`AF_CJK_BLUE_ACTIVE/TOP/ADJUSTMENT`), structs `AF_CJKBlueRec`, `AF_CJKAxisRec`, `AF_CJKMetricsRec`; public-local APIs for metrics/hints.
- **Dependencies:** `afhints.h`, `aflatin.h` types and width abstractions.
- **Integration role:** Shared interface consumed by `afcjk.c` and by `afindic.c` (Indic reuses CJK metrics/hint logic).
- **Risks:** Fixed-size arrays (`widths`, `blues`) cap collected data; correctness depends on consistent interpretation of top/right and horiz/vert blue properties.
- **Study notes:** Map each field to lifecycle stage: `org_*` for cached source scale/delta, `scale/delta` for active scaled state, `width_count/standard_width` for stem snapping behavior.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afcover.h`
- **Purpose:** X-macro list of OpenType “coverage” feature tags used by autofit style/coverage machinery.
- **Important symbols/config:** Repeated `COVERAGE(name, NAME, description, tagchars...)`; several features intentionally disabled with `#if 0`.
- **Dependencies:** No direct code; requires includer to define `COVERAGE`.
- **Integration role:** Central feature list for generation/expansion of enums/tables in other autofit units.
- **Risks:** Misordered/incorrect tags break coverage mapping silently; disabled entries indicate known modeling gaps.
- **Study notes:** Track where `COVERAGE` is expanded to understand exact runtime effect (style mapping and shaping feature selection).

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afdummy.c`
- **Purpose:** No-op writing system when hinting is intentionally bypassed.
- **Important symbols/config:** `af_dummy_hints_init`, `af_dummy_hints_apply`, `af_dummy_writing_system_class`.
- **Dependencies:** `afhints` reload/save path, `aferrors`.
- **Integration role:** Fallback writing-system implementation (`AF_WRITING_SYSTEM_DUMMY`) in class registry.
- **Risks:** Minimal logic; still depends on valid outline reload/save path.
- **Study notes:** Useful baseline for understanding what autofit core does without script-specific edge/stem logic.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afdummy.h`
- **Purpose:** Declaration header for dummy writing system.
- **Important symbols/config:** `AF_DECLARE_WRITING_SYSTEM_CLASS(af_dummy_writing_system_class)`.
- **Dependencies:** `aftypes.h`.
- **Integration role:** Exposes dummy backend to writing-system registry.
- **Risks:** None significant.
- **Study notes:** Mostly wiring; no algorithmic content.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/aferrors.h`
- **Purpose:** Autofit-local error namespace setup.
- **Important symbols/config:** `FT_ERR_PREFIX AF_Err_`, `FT_ERR_BASE FT_Mod_Err_Autofit`, includes `fterrors.h`.
- **Dependencies:** FreeType module error framework (`ftmoderr.h`).
- **Integration role:** Gives all autofit sources consistent error codes.
- **Risks:** Macro-order sensitivity; wrong include ordering could alter error namespace.
- **Study notes:** Pure preprocessor plumbing; check when debugging error-code origins.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afglobal.c`
- **Purpose:** Global autofit orchestration: class tables, glyph→style coverage mapping, per-face globals lifecycle, lazy metrics creation.
- **Important symbols/config:** Macro-generated class arrays (`af_writing_system_classes`, `af_script_classes`, `af_style_classes`), `af_face_globals_compute_style_coverage`, `af_face_globals_new/free/get_metrics/is_digit`; HarfBuzz+GSUB initialization path.
- **Dependencies:** `afranges`, `afshaper`, `afws-*`, optional `afgsub` and HarfBuzz bridge; FreeType charmap/glyph APIs.
- **Integration role:** Central dispatcher connecting glyphs to styles/writing systems and constructing style metrics on demand.
- **Risks:** Coverage assignment order/fallback behavior can mask missing script coverage; Unicode charmap selection failures degrade to fallback style; special `error == -1` retry path is subtle.
- **Study notes:** Understand bit packing in `glyph_styles` (`AF_STYLE_MASK`, `AF_DIGIT`, `AF_NONBASE`, `AF_HAS_CMAP_ENTRY`) and the two-phase coverage process (direct ranges then feature-based shaping coverage).

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afglobal.h`
- **Purpose:** Public-local declarations for autofit global registries, face-global structure, style flag constants, and lifecycle APIs.
- **Important symbols/config:** fallback/default macros (`AF_STYLE_FALLBACK`, `AF_SCRIPT_DEFAULT`), style-bit flags, `AF_FaceGlobalsRec` fields including HarfBuzz/GSUB caches and darkening data.
- **Dependencies:** `aftypes.h`, `afmodule.h`, `afshaper.h`, script/style macro headers.
- **Integration role:** Shared contract for all components needing style lookup, metrics retrieval, digit checks, or global per-face state.
- **Risks:** Bitmask misuse can corrupt style assignment; feature fields under `FT_CONFIG_OPTION_USE_HARFBUZZ` must stay guarded consistently.
- **Study notes:** Treat this as the core data-model header for autofit runtime state.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afgsub.c`
- **Purpose:** Parses and validates GSUB lookup subtables relevant to autofit (SingleSubst, AlternateSubst, including extension lookups), then maps substitutions into hash structures.
- **Important symbols/config:** `af_parse_gsub`, `af_validate_*`, `af_map_lookup`, `af_hash_insert`; compile-gated by `FT_CONFIG_OPTION_USE_HARFBUZZ`.
- **Dependencies:** SFNT table loading (`FT_Load_Sfnt_Table`), OpenType tags, stream helpers, `ft_hash_*` map helpers via autofit types; `AF_FaceGlobals`.
- **Integration role:** Supplies substitution-aware glyph coverage for style/feature detection when shaping-enabled paths are active.
- **Risks:** Defensive parser is offset/length sensitive; malformed tables are silently ignored (intentional non-fatal behavior), which can reduce feature coverage quality without obvious failure.
- **Study notes:** Key design detail is multi-substitute encoding in 32-bit hash keys (`glyph + high-16 count/index semantics`).

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afgsub.h`
- **Purpose:** Header for GSUB parse/mapping entry points.
- **Important symbols/config:** `af_parse_gsub`, `af_map_lookup`.
- **Dependencies:** `afglobal.h` (for `AF_FaceGlobals`, `FT_Hash` context).
- **Integration role:** Interface boundary between global initialization/coverage code and GSUB parser.
- **Risks:** Minimal; depends on compile-time HarfBuzz path consistency in callers.
- **Study notes:** Small but important API seam for substitution-aware coverage.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afhints.c`
- **Purpose:** Core generic hint infrastructure: sorting/quantization helpers, segment/edge allocation, outline reload/save, direction analysis, strong/weak interpolation, debug dump utilities.
- **Important symbols/config:** `af_glyph_hints_reload/save/init/done/rescale`, `af_axis_hints_new_segment/new_edge`, `af_direction_compute`, `af_glyph_hints_align_strong_points`, `af_glyph_hints_align_weak_points`, `af_sort_and_quantize_widths`; extensive `FT_DEBUG_AUTOFIT` diagnostics.
- **Dependencies:** FreeType math/debug internals and outline orientation APIs; shared types from `afhints.h`.
- **Integration role:** Foundational engine used by all writing-system-specific hinters (CJK/Latin/Indic/etc.).
- **Risks:** Complex memory growth/embedded-buffer switching; point classification heuristics (`near_limit`, direction thresholds) are delicate and can affect all scripts.
- **Study notes:** Reload pass is critical: it builds contour topology, direction metadata, and weak-point tagging that script-specific code assumes.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afhints.h`
- **Purpose:** Master data model and API for glyph hinting internals.
- **Important symbols/config:** enums `AF_Dimension`, `AF_Direction`; flags for points/edges; structs `AF_PointRec`, `AF_SegmentRec`, `AF_EdgeRec`, `AF_AxisHintsRec`, `AF_GlyphHintsRec`; behavior macros (`AF_HINTS_DO_HORIZONTAL/VERTICAL/BLUES/...`).
- **Dependencies:** `aftypes.h`.
- **Integration role:** Shared contract across generic hint core and writing-system-specific analyzers.
- **Risks:** Struct/flag semantics are tightly coupled to algorithm phases; accidental changes can cascade broadly.
- **Study notes:** Read the long in-file conceptual comments; they map directly to implementation stages and terminology (segments, edges, stems, serifs, strong/weak points).

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afindic.c`
- **Purpose:** Indic writing system backend that reuses CJK metrics/hinting pipeline, with Indic-specific initialization choices.
- **Important symbols/config:** `AF_CONFIG_OPTION_INDIC` gate; `af_indic_metrics_init/scale`, `af_indic_hints_init/apply`, `af_indic_get_standard_widths`, class declaration `af_indic_writing_system_class`.
- **Dependencies:** `aflatin.h`, `afcjk.h` and CJK implementation entry points.
- **Integration role:** Registers `AF_WRITING_SYSTEM_INDIC` while delegating most behavior to CJK routines.
- **Risks:** Blue-zone init is intentionally skipped (`#if 0` block), so Indic rendering relies on partial CJK model; may underfit script-specific vertical/horizontal zone behavior.
- **Study notes:** Good example of backend reuse via shared metrics type `AF_CJKMetricsRec`.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afindic.h`
- **Purpose:** Declaration header for Indic writing system class.
- **Important symbols/config:** `AF_DECLARE_WRITING_SYSTEM_CLASS(af_indic_writing_system_class)`.
- **Dependencies:** `afhints.h`.
- **Integration role:** Enables registry wiring from global tables.
- **Risks:** None significant.
- **Study notes:** Pure interface header; algorithmic behavior lives in `afindic.c` and reused CJK code.

