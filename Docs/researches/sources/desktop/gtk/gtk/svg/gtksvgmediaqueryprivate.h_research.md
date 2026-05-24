# Research: sources/desktop/gtk/gtk/svg/gtksvgmediaqueryprivate.h

Source group: `group-010613-19ff72f6e889`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/svg/gtksvggpa.c`
- **Purpose**: Implements GPA-style state/transition/animation/attachment machinery on top of SVG elements and timeline specs.
- **Important symbols/config**:
  - State helpers: `state_match`, `valid_state_name`, `find_named_state`, `parse_states_css`, `parse_states`, `print_states`.
  - Runtime state application: `shape_apply_state`, `apply_state`.
  - Builders: `create_states`, `create_transitions`, `create_animations`, `create_attachment`, `create_attachment_connection`.
  - Internal easing map: `easing_funcs[]` (Bezier control points).
  - Uses bitmask states (`uint64_t`, `BIT()`, `ALL_STATES`, `NO_STATES`), so max 64 named/numeric states.
- **Dependencies**:
  - Parser/values: `GtkCssParser`, many `svg_*_new` value constructors.
  - Animation/timeline/filter internals: `SvgAnimation`, `Timeline`, `TimeSpec`, filter element builders.
  - Tree recursion via `SvgElement` container/path predicates.
- **Integration role**:
  - Bridges parsed GPA directives to concrete `SvgAnimation` objects and timing dependencies.
  - Injects defs/filter nodes for morph transitions and tags IDs with `gpa:*` prefixes used later for sync/state handling.
  - Couples visibility state with animation status updates when not currently playing.
- **Risks**:
  - Heavily relies on ID prefix conventions (`gpa:transition:*`, `gpa:in-state`, `gpa:out-of-state`); renames can silently break behavior.
  - Complex timing sign logic (`delay`, negative offsets) is correctness-sensitive.
  - Recursive traversal + animation array reordering (`steal_index` + add) can be fragile if mutation assumptions change.
  - Hard 64-state ceiling.
- **Study notes**:
  - Start with `create_transition` and `create_attachment_connection_to`; they encode most timing/dependency patterns.
  - Follow `timeline_get_states/get_sync/...` implementations next to validate timing semantics.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvggpaprivate.h`
- **Purpose**: Private API surface for GPA state/transition/animation helpers.
- **Important symbols**: Declarations for state parsing/printing, applying states, and all builder entry points (`create_*`).
- **Dependencies**: Exposes GTK CSS parser, `GtkSvg`, internal enums/types (`GpaTransition`, `GpaAnimation`, `Timeline`, `SvgAnimation`).
- **Integration role**: Contract used by parser/loader or higher-level GPA integration code to instantiate runtime animation graph.
- **Risks**: Broad surface; semantic changes in `.c` can ripple widely.
- **Study notes**: Use as index of all GPA capabilities; map each declaration back to call sites.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvghref.c`
- **Purpose**: `SvgValue` implementation for href-like references (`none`, plain fragment, `url(...)`) with resolved targets.
- **Important symbols/config**:
  - Type `SvgHref` with `kind`, raw `ref`, resolved `shape`, optional `texture`, optional `animation`.
  - Constructors/accessors: `svg_href_new_*`, `svg_href_get_*`, `svg_href_set_*`.
  - `svg_href_print` preserves syntax distinction (`plain` vs `url(...)`).
- **Dependencies**: `SvgValue` vtable, `SvgElement`, `GdkTexture`, `SvgAnimation`.
- **Integration role**: Carries both source reference string and post-resolution object pointers for render/animation pipelines.
- **Risks**:
  - `svg_href_set_texture` stores pointer without ref/unref management; ownership must be external and disciplined.
  - Equality includes pointer identity for resolved objects, not deep equality.
- **Study notes**: Compare with mask/paint reference types to understand shared “raw ref + resolved pointer” pattern.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvghrefprivate.h`
- **Purpose**: Private header for href value constructors/getters/setters.
- **Important symbols**: `HrefKind`-oriented API plus shape/texture/animation attachment.
- **Dependencies**: `gdktexture`, internal SVG types/enums.
- **Integration role**: Used by parse and resolution stages to carry href metadata through lifecycle.
- **Risks**: Mixed ownership semantics (not obvious from signatures).
- **Study notes**: Track all `set_*` call sites for ownership expectations.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgkeyword.c`
- **Purpose**: Implements keyword-valued `SvgValue`s for cascade/control semantics (`inherit`, `initial`, `current`, `auto`, `unset`).
- **Important symbols/config**:
  - Static singleton values from `svg_*_new`.
  - Predicates `svg_value_is_*`.
  - `current` and `unset` are explicitly internal/convenience semantics, not strict SVG tokens in all contexts.
- **Dependencies**: Core `SvgValue` class.
- **Integration role**: Backbone for cascade initialization and animation-from-current behavior.
- **Risks**:
  - `interpolate`/`accumulate` return `NULL`; animation systems must handle non-interpolable keywords safely.
- **Study notes**: Follow where `unset` is consumed in style resolution and where `current` is replaced in animation setup.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgkeywordprivate.h`
- **Purpose**: Declarations for keyword value constructors and type checks.
- **Integration role**: Shared utility API for parser/cascade/resolve stages.
- **Risk**: Minimal; thin declaration layer.
- **Study notes**: Useful quick reference for allowed keyword sentinels.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvglanguage.c`
- **Purpose**: `SvgValue` implementation for language list values (`PangoLanguage*` array).
- **Important symbols/config**:
  - Flexible-array-like storage in `SvgLanguage`.
  - Constructors: `svg_language_new_list`, `svg_language_new`, `svg_language_new_default`.
  - Accessors: `svg_language_get_length`, `svg_language_get`.
- **Dependencies**: Pango language interned pointers, `gtk_get_default_language()`.
- **Integration role**: Represents language metadata for text/layout selection logic.
- **Risks**:
  - Relies on pointer identity equality for `PangoLanguage*` (fine with interned API, risky if assumptions change).
  - `default` cached static initialized lazily.
- **Study notes**: Check parser side to see how language tags are normalized before constructing this value.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvglanguageprivate.h`
- **Purpose**: Private API for language value creation/access.
- **Dependencies**: GLib, Pango, internal SVG types.
- **Integration role**: Consumed by attribute parsing and text style resolution.
- **Risk**: Minimal.
- **Study notes**: Pair with text rendering pipeline to see where selected language influences shaping.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvglocation.c`
- **Purpose**: Captures approximate source positions (`GtkSvgLocation`) from `GMarkupParseContext` for diagnostics.
- **Important symbols/config**:
  - Init helpers for point/tag start/tag end/tag range/attribute range.
  - GLib-version-gated APIs: offset/tag-start/attribute-position only on newer GLib.
- **Dependencies**: `GMarkupParseContext`, GLib version macros.
- **Integration role**: Error reporting UX for editor-friendly locations.
- **Risks**:
  - On older GLib, byte offsets and precise attribute ranges degrade to coarse positions.
  - Uses deprecated APIs behind ignore pragmas; future API churn possible.
- **Study notes**: Check callers to see whether they tolerate `bytes == 0` fallback semantics.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvglocationprivate.h`
- **Purpose**: Declarations for location extraction helpers.
- **Integration role**: Shared by parser/error-reporting modules.
- **Risk**: Minimal declaration wrapper.
- **Study notes**: None beyond caller mapping.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgmask.c`
- **Purpose**: `SvgValue` type for mask references (`none` or `url(...)`) with resolved `SvgElement*`.
- **Important symbols/config**:
  - `SvgMask` with `MaskKind`, raw ref, resolved shape.
  - Parser: `svg_mask_parse` accepts `none` or URL token.
  - Accessors/setter for kind/id/shape.
- **Dependencies**: `GtkCssParser`, core `SvgValue`, element internals.
- **Integration role**: Carries mask styling from parse through ID resolution and rendering.
- **Risks**:
  - Equality for URL masks compares resolved shape pointer only, not ref string.
  - `get_id` behavior differs from href: returns raw string when not `#...`.
- **Study notes**: Compare ID resolution behavior with paint/href to avoid inconsistent reference matching.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgmaskprivate.h`
- **Purpose**: Private declarations for mask value constructors/parser/access.
- **Integration role**: Interface between CSS parsing and render resolution layers.
- **Risk**: Low.
- **Study notes**: Inspect mask application/render code for expectations on `mask->shape` being non-null.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgmediaquery.c`
- **Purpose**: Parses/evaluates a constrained subset of CSS media queries for SVG style blocks.
- **Important symbols/config**:
  - Condition AST (`NOT`/`AND`/`OR`/`FEATURE`) constructors/free/evaluate.
  - Parser pipeline: `parse_media_feature` → `parse_media_condition` → `parse_media_query`.
  - Runtime update: `gtk_svg_update_media` maps GTK settings to discrete features.
  - Supported features: `prefers-color-scheme`, `prefers-contrast`, `prefers-reduced-motion`.
- **Dependencies**: GTK CSS parser/tokenization, GTK settings properties, internal media block list on `GtkSvg`.
- **Integration role**: Determines active/inactive `@media` blocks before cascading styles.
- **Risks**:
  - Limited feature/value support; unknown tokens only warn and evaluate false.
  - Warning message typo/target mismatch (`condition->feature.value` in undefined-feature warning path).
  - Feature chaining with `media->next` implies ordering dependency in linked list evaluation.
- **Study notes**:
  - Verify how `SvgCssMediaBlock.next` is populated; it impacts short-circuit behavior.
  - Confirm compatibility with full CSS grammar expectations (parentheses and operator mixing rules).

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgmediaqueryprivate.h`
- **Purpose**: Defines media query AST/block data structures and APIs.
- **Important symbols**: `SvgCssMediaCondition` union layout, `SvgCssMediaBlock` with cached boolean `value`.
- **Integration role**: Shared representation between parser and style evaluator.
- **Risks**: Manual union handling requires strict type discipline.
- **Study notes**: Keep this header aligned with parser/evaluator switch logic.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgnumber.c`
- **Purpose**: Scalar numeric `SvgValue` with unit-aware parsing, interpolation, accumulation, printing, and resolution to computed values.
- **Important symbols/config**:
  - Unit conversion helpers: absolute lengths, viewport-relative units, angles, font-relative sizing.
  - Parsing core: `svg_number_parse2` with flag-based unit policy (`SVG_PARSE_*`).
  - Resolve logic (`svg_number_resolve`) is attr- and element-type-sensitive.
  - Singleton caching for common numbers/percentages.
- **Dependencies**: CSS tokens/parser, unit enum helpers, element current values, viewport/context geometry, color/opacity semantics.
- **Integration role**: Central numeric backbone for most SVG property computation and animation math.
- **Risks**:
  - Large switch in resolve is easy to regress; behavior differs by element/property (e.g., gradients/masks/filter exceptions).
  - Assertions for unsupported units in resolve paths (`S/MS`) assume prior parse-layer filtering.
  - Floating-point exact comparisons used for singleton reuse.
- **Study notes**:
  - Read together with property metadata/defaults to validate all legal unit/property combos.
  - Focus on percentage semantics per property; this file encodes many subtle SVG rules.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgnumberprivate.h`
- **Purpose**: Number API declarations and parse flags.
- **Important symbols**: `SvgNumberParseFlags`, constructors, parse/get/unit helpers, conversion utilities.
- **Integration role**: Shared contract across parsers and compute/resolution code.
- **Risk**: Low at header level; high coupling to `.c` semantics.
- **Study notes**: Use as entry map when tracing numeric value handling end-to-end.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgnumbers.c`
- **Purpose**: Vector/list numeric `SvgValue` (multiple numbers with units), used by properties like transforms/dash arrays/etc.
- **Important symbols/config**:
  - Storage type `SvgNumbers` with per-item `{value, unit}`.
  - Constructors for generic/full/singletons (`identity_matrix`, `none`, `new1`, `new2`, `new_00`).
  - Parser `svg_numbers_parse2` loops number parsing with optional commas.
  - Resolve/interpolate functions with property-specific logic (`transform-origin` special handling).
- **Dependencies**: `svg_number_parse2`, viewport/font-size helpers, element/context internals.
- **Integration role**: Handles multi-component numeric properties from parse through computed values and animation interpolation.
- **Risks**:
  - `svg_numbers_resolve` normal path sets unit only for percentage case; non-percentage branch copies value but not explicit unit assignment (likely bug/undefined state risk).
  - `svg_numbers_drop_last` mutates in-place when `ref_count==1`; callers must respect ownership.
  - Interpolation asserts non-percentage units in source arrays.
- **Study notes**:
  - Audit the potential missing unit assignment in resolve.
  - Check callers expecting stable units post-resolve.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgnumbersprivate.h`
- **Purpose**: Declarations for list-number constructors/parsers/accessors.
- **Integration role**: Parsing and computed-style modules consume this API for multi-number properties.
- **Risk**: Minimal declaration layer.
- **Study notes**: Pair with all properties typed as `SvgNumbers`.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgorient.c`
- **Purpose**: `SvgValue` type for marker orientation (`auto`, `auto-start-reverse`, angle+unit).
- **Important symbols/config**:
  - `SvgOrient` with `OrientKind`, `start_reverse`, `angle`, `unit`.
  - Parse supports keywords or number/angle token via `svg_number_parse2`.
  - Resolve normalizes angle units to number/degrees-equivalent numeric value.
- **Dependencies**: number parsing helpers, value system, math constants.
- **Integration role**: Encodes marker orientation semantics and conversion before rendering.
- **Risks**:
  - Interpolation call appears to pass `lerp` arguments in atypical order (`lerp(v0, v1, t)` vs common `lerp(t, v0, v1)` used elsewhere); worth verifying helper signature.
- **Study notes**: Validate `lerp` prototype in `gtksvgutilsprivate.h`; this is a likely correctness hotspot.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgorientprivate.h`
- **Purpose**: Private declarations for orient value creation/parsing/access.
- **Integration role**: Parser and marker-render code entry points.
- **Risk**: Low.
- **Study notes**: None beyond call-site mapping.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgp`
- **Purpose**: No content provided (empty/stub path in manifest).
- **Important symbols/config**: None visible.
- **Dependencies/integration**: Unknown from provided data.
- **Risks**: Manifest/path truncation or incomplete extraction may hide relevant source.
- **Study notes**: Confirm whether this is an intended file or a cut-off filename (likely prefix of another source).

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgpaint.c`
- **Purpose**: Paint `SvgValue` implementation covering none/color/currentColor/context paint/symbolic/server paint with fallbacks.
- **Important symbols/config**:
  - `SvgPaint` union with `PaintKind`.
  - Parsing: `svg_paint_parse` (CSS-like) and `svg_paint_parse_gpa` (restricted GPA format).
  - Symbolic color mapping arrays and GPA symbolic conventions (`url(#gpa:...)`).
  - Resolve logic handles `currentColor`, symbolic substitution via extension feature flags, server-with-current-color fallback conversion.
- **Dependencies**:
  - GDK color internals (`GdkColor`, `GdkRGBA`, conversion/lerp/distance helpers).
  - Element current `color` property resolution.
  - GTK symbolic color enums and parser utilities.
- **Integration role**:
  - Central paint parser/value resolver for fill/stroke-like properties.
  - Bridges symbolic theming and extension behavior into concrete colors.
  - Supports gradients/pattern references through server refs and resolved shape pointers.
- **Risks**:
  - Behavior depends on `GTK_SVG_EXTENSIONS`; non-extension mode makes symbolic paint transparent.
  - Server refs may include/omit `#` across parse/print paths; consistency depends on callers.
  - Complex kind matrix increases chance of mismatch in equality/serialization/resolve edge cases.
- **Study notes**:
  - Trace all `PaintKind` switch sites to ensure new kinds stay fully handled.
  - Verify fallback semantics for symbolic/server paint against spec/GTK expectations.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgpaintprivate.h`
- **Purpose**: Private paint API declarations for constructors/parsers/accessors/utilities.
- **Important symbols**: `paint_is_server`, `parse_symbolic_color`, server-shape setters/getters.
- **Integration role**: Shared contract among parser, style compute, and rendering.
- **Risk**: Ownership semantics for server shape/fallback not explicit at signature level.
- **Study notes**: Audit setter/getter call patterns for lifecycle safety.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgpangoutils.c`
- **Purpose**: Converts `PangoLayout` glyph outlines into `GskPath`.
- **Important symbols/config**:
  - `svg_pango_layout_to_path`: uses Cairo recording surface + `pango_cairo_layout_path` + `gsk_path_builder_add_cairo_path`.
- **Dependencies**: Pango+Cairo integration and GSK path builder.
- **Integration role**: Enables text-to-path conversion for SVG text rendering/geometry workflows.
- **Risks**:
  - Uses pixel extents for recording surface bounds; could clip if extents/path mismatch in edge cases.
  - Cairo/Pango dependency stack may be performance-sensitive for frequent conversions.
- **Study notes**: Benchmark high-text workloads and verify path correctness with complex scripts.

---

### FILE: `sources/desktop/gtk/gtk/svg/gtksvgpangoutilsprivate.h`
- **Purpose**: Declaration for `svg_pango_layout_to_path`.
- **Integration role**: Minimal private bridge from SVG text code to Pango/GSK conversion utility.
- **Risk**: Low.
- **Study notes**: None beyond ensuring callers manage returned `GskPath` lifetime correctly.

