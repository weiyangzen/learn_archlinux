# Research: sources/desktop/gtk/gtk/gtkcsslineheightvalueprivate.h

Source group: `group-010517-f38c2ddba145`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/gtkcssimagepaintable.c`
- Purpose: `GtkCssImage` implementation that renders a `GdkPaintable`.
- Important symbols/configuration: `get_paintable()`, `gtk_css_image_paintable_get_static_image()`, `GDK_PAINTABLE_IMMUTABLE`, vfunc wiring in `class_init`.
- Dependencies: `GdkPaintable` intrinsic-size/snapshot APIs; `GtkCssImage` virtual interface.
- Integration role: bridge used by other image loaders (for example URL/data-backed textures) to enter CSS image pipeline.
- Risks: `print()` is placeholder (`"none /* FIXME */`); `equal()` is pointer-identity based; `is_dynamic()`/`is_computed()` semantics depend entirely on paintable flags.
- Study notes: follow `compute()`/`get_dynamic_image()` path to see how static snapshots are frozen from dynamic paintables.

## FILE: `sources/desktop/gtk/gtk/gtkcssimagepaintableprivate.h`
- Purpose: private type declaration for `GtkCssImagePaintable`.
- Important symbols/configuration: struct fields `paintable` (observed source) and `static_paintable` (render target for computed value).
- Dependencies: extends `GtkCssImage`.
- Integration role: internal contract used by paintable/image URL code.
- Risks: dual-pointer model is subtle; callers must pass valid ownership/ref semantics.
- Study notes: key to understanding why computed value may differ from live paintable.

## FILE: `sources/desktop/gtk/gtk/gtkcssimageprivate.h`
- Purpose: core abstract interface for all CSS image types.
- Important symbols/configuration: `GtkCssImageClass` vfuncs (`parse`, `compute`, `snapshot`, `transition`, `is_dynamic`, `resolve`, etc.).
- Dependencies: parser/tokenizer/value/style infrastructure, `GtkSnapshot`, cairo helpers.
- Integration role: central polymorphic boundary for image parsing, compute-time resolution, rendering, transitions, and serialization.
- Risks: subtype correctness depends on consistently implementing computed/current-color/dynamic contracts.
- Study notes: read this first when tracing any concrete image subtype behavior.

## FILE: `sources/desktop/gtk/gtk/gtkcssimageradial.c`
- Purpose: parser/computation/renderer for `radial-gradient()` and `repeating-radial-gradient()`.
- Important symbols/configuration: radius resolution by shape/size keywords, color stop parsing with optional transition hints, `GtkCssRadialSize`, color-space/hue interpolation fields.
- Dependencies: CSS number/color/position values, `GskGradient`, `GtkSnapshot` radial gradient API.
- Integration role: full gradient lifecycle (parse → compute → transition/equality → snapshot).
- Risks: complex stop interpolation math; unsupported non-sRGB interpolation currently warns; many edge cases around omitted offsets/hints.
- Study notes: focus on `gtk_css_image_radial_snapshot()` and `gtk_css_image_radial_parse_first_arg()` for correctness hotspots.

## FILE: `sources/desktop/gtk/gtk/gtkcssimageradialprivate.h`
- Purpose: private data model for radial CSS images.
- Important symbols/configuration: `GtkCssImageRadialColorStop`, `GtkCssRadialSize` enum, fields for position/sizes/stops/colorspace/repeating/circle.
- Dependencies: `GtkCssImage`, `GtkCssValue`.
- Integration role: shared struct layout consumed by parse/compute/snapshot/transition code.
- Risks: mixed optional values (`offset`, `transition_hint`) require strict NULL handling.
- Study notes: map struct fields directly to CSS grammar pieces.

## FILE: `sources/desktop/gtk/gtk/gtkcssimagerecolor.c`
- Purpose: implements `-gtk-recolor(url(...), [palette])` symbolic recoloring image function.
- Important symbols/configuration: lazy loader `gtk_css_image_recolor_load_paintable()`, matrix-based recolor fallback, symbolic palette keys (`foreground/success/warning/error/accent`).
- Dependencies: `GtkSvg`, `GdkTexture`, `GtkSymbolicPaintable`, palette/color CSS values, style provider error reporting.
- Integration role: theme-driven icon recoloring path for symbolic SVG/PNG assets.
- Risks: format/path suffix heuristics drive behavior; load failures are runtime-reported; unsupported assets silently no-op in snapshot if paintable missing.
- Study notes: compare symbolic-paintable path vs color-matrix fallback path.

## FILE: `sources/desktop/gtk/gtk/gtkcssimagerecolorprivate.h`
- Purpose: private type for recolor CSS image.
- Important symbols/configuration: fields `file`, `color`, `palette`, cached `paintable`, cached `width/height`.
- Dependencies: `GtkCssImage`, `GtkCssValue`, `GFile`.
- Integration role: backing storage for parse-time URL plus compute-time resolved paintable/palette.
- Risks: state partially initialized across parse/compute; callers rely on lazy load invariants.
- Study notes: width/height are only meaningful after paintable load.

## FILE: `sources/desktop/gtk/gtk/gtkcssimagescaled.c`
- Purpose: implements `-gtk-scaled(...)` multi-resolution image selection.
- Important symbols/configuration: parse packs `(image, scale)` tuples; compute selects best match for provider scale; currently keeps one chosen image.
- Dependencies: style provider scale API, `GtkCssImage` compute/snapshot/print.
- Integration role: CSS-level HiDPI asset selection.
- Risks: snapshot contains `FIXME apply scale` (potential rendering mismatch); scale inference defaults can hide author mistakes.
- Study notes: review best-candidate selection logic around exact match vs nearest scale.

## FILE: `sources/desktop/gtk/gtk/gtkcssimagescaledprivate.h`
- Purpose: private container for scaled image variants.
- Important symbols/configuration: arrays `images[]`, `scales[]`, `n_images`.
- Dependencies: `GtkCssImage`.
- Integration role: in-memory representation of parsed `-gtk-scaled`.
- Risks: parallel arrays require consistent allocation/free lengths.
- Study notes: validate `dispose()` symmetry with parse allocation.

## FILE: `sources/desktop/gtk/gtk/gtkcssimageurl.c`
- Purpose: `url(...)` CSS image loader with lazy file/data URL decode.
- Important symbols/configuration: `gtk_css_image_url_load_image()`, data-URL decode path (`gtk_css_data_url_parse`), fallback to `gtk_css_image_invalid_new()`.
- Dependencies: `GFile`, `GdkTexture`, parser URL resolution, invalid/paintable image subtypes.
- Integration role: primary bridge from CSS URL syntax into concrete image objects.
- Risks: equality is file-based and explicitly cannot compare raw data URLs (`FIXME`); load errors defer until compute/get-size/snapshot.
- Study notes: trace parse-time handling for `data:` vs normal URL and where errors surface.

## FILE: `sources/desktop/gtk/gtk/gtkcssimageurlprivate.h`
- Purpose: private state for URL CSS image.
- Important symbols/configuration: `file` source and `loaded_image` cache.
- Dependencies: `GtkCssImage`, `GFile`.
- Integration role: memoization layer so multiple operations share one loaded child image.
- Risks: `loaded_image` may be invalid sentinel; code must tolerate both valid and invalid cached images.
- Study notes: key for understanding lazy-loading semantics across API calls.

## FILE: `sources/desktop/gtk/gtk/gtkcssimagevalue.c`
- Purpose: wraps `GtkCssImage*` as a `GtkCssValue`.
- Important symbols/configuration: singleton for `none`, class ops for compute/resolve/equal/transition/dynamic/print.
- Dependencies: `GtkCssValue` framework, `GtkCssImage` polymorphic functions.
- Integration role: lets image values participate in generic CSS value pipeline (cascade, transitions, animation ticks).
- Risks: behavior depends on subtype correctness (`is_computed`, `contains_current_color`, dynamic image methods).
- Study notes: check compute short-circuit when computed image pointer is unchanged.

## FILE: `sources/desktop/gtk/gtk/gtkcssimagevalueprivate.h`
- Purpose: private constructor/accessor API for image CSS values.
- Important symbols/configuration: `_gtk_css_image_value_new()`, `_gtk_css_image_value_get_image()`.
- Dependencies: `GtkCssImage`, `GtkCssValue`.
- Integration role: used by parser/style-property machinery to box/unbox image values.
- Risks: caller must pass correct value class when unboxing.
- Study notes: small but central helper boundary.

## FILE: `sources/desktop/gtk/gtk/gtkcssinheritvalue.c`
- Purpose: singleton CSS keyword value for `inherit`.
- Important symbols/configuration: compute uses parent style value if present, otherwise computes `initial`.
- Dependencies: style context (`parent_style`), initial value implementation.
- Integration role: cascade semantics for inherited keyword.
- Risks: singleton must never be freed (free handler asserts unreachable).
- Study notes: very clean reference behavior example for keyword values.

## FILE: `sources/desktop/gtk/gtk/gtkcssinheritvalueprivate.h`
- Purpose: private API to get/create inherit singleton value.
- Important symbols/configuration: `_gtk_css_inherit_value_new/get`.
- Dependencies: `GtkCssValue`.
- Integration role: parser/property machinery uses these hooks for `inherit`.
- Risks: none beyond singleton misuse.
- Study notes: pair with `gtkcssinitialvalue*` for cascade keywords.

## FILE: `sources/desktop/gtk/gtk/gtkcssinitialvalue.c`
- Purpose: singleton CSS keyword value for `initial`, with property-specific compute overrides.
- Important symbols/configuration: special handling for `DPI` and `FONT_FAMILY`; fallback to style property initial value compute.
- Dependencies: `GtkSettings`, style provider, style property registry, number/string/array values.
- Integration role: resolves `initial` at compute time, including environment-dependent defaults.
- Risks: runtime settings influence computed results; singleton free is assert-unreachable.
- Study notes: good reference for property-id based branching in compute phase.

## FILE: `sources/desktop/gtk/gtk/gtkcssinitialvalueprivate.h`
- Purpose: private API for initial singleton and direct compute helper.
- Important symbols/configuration: `_gtk_css_initial_value_new/get/new_compute`.
- Dependencies: `GtkCssValue`, compute context.
- Integration role: enables both generic keyword use and explicit compute entrypoints.
- Risks: direct `new_compute` bypasses ref-singleton path by design.
- Study notes: used in inherit fallback and possibly other internal resolution paths.

## FILE: `sources/desktop/gtk/gtk/gtkcsskeyframes.c`
- Purpose: internal representation and parser for `@keyframes`, plus compute/print/sampling APIs.
- Important symbols/configuration: sorted keyframe progress array, sorted property id array, 2D `values` matrix, custom variable sets/ids, interpolation via `gtk_css_value_transition`.
- Dependencies: parser/token streams, style/shorthand/reference/custom-property pool/value systems.
- Integration role: animation engine input for property and CSS variable interpolation over progress.
- Risks: heavy manual realloc/memmove logic; NULL sparse cells and shorthand expansion add complexity; transition failures fall back to start value.
- Study notes: high-value functions are `_gtk_css_keyframes_parse()`, `_gtk_css_keyframes_compute()`, `_gtk_css_keyframes_get_value()/get_variable()`.

## FILE: `sources/desktop/gtk/gtk/gtkcsskeyframesprivate.h`
- Purpose: private API for keyframes object lifecycle and sampling.
- Important symbols/configuration: parse/ref/unref/print/compute/getters for property and variable tracks.
- Dependencies: CSS parser/value/style types.
- Integration role: contract between parser and animation runtime.
- Risks: callers must index property/variable arrays correctly.
- Study notes: API reveals intended use pattern: parse once, compute with style context, sample repeatedly.

## FILE: `sources/desktop/gtk/gtk/gtkcsslineheightvalue.c`
- Purpose: CSS value type for `line-height` supporting `normal`, number/percent/length.
- Important symbols/configuration: wrapper field `height`, default singleton for `normal`, compute converts percentages to `font-size`-scaled absolute.
- Dependencies: number value parsing/math, style core font size.
- Integration role: property-specific value semantics layered on generic CSS value system.
- Risks: `gtk_css_line_height_value_get()` behavior is non-obvious (`0.0` for wrapper class), so callers must know expected representation stage.
- Study notes: useful example of unit normalization during compute.

## FILE: `sources/desktop/gtk/gtk/gtkcsslineheightvalueprivate.h`
- Purpose: private parse/default/get API for line-height values.
- Important symbols/configuration: `get_default`, `parse`, `get`.
- Dependencies: parser/tokenizer, base CSS value types.
- Integration role: consumed by line-height style property parser/compute logic.
- Risks: misuse of `get()` on unresolved wrapper values can mislead.
- Study notes: pair with `.c` to understand `normal` sentinel strategy.

## FILE: `sources/desktop/gtk/gtk/gtkcsslookup.c`
- Purpose: mutable lookup table for “winning declarations” during cascade.
- Important symbols/configuration: bitmask `set_values`, fixed array `values[property_id]`, custom variable hash table.
- Dependencies: `GtkBitmask`, `GtkCssValue`, `GtkCssVariableValue`.
- Integration role: accumulation structure before final style computation.
- Risks: `_set()` assumes each property written once; lifetimes of `value`/`section` are external.
- Study notes: simple but performance-sensitive; bitmask avoids scanning full property table.

## FILE: `sources/desktop/gtk/gtk/gtkcsslookupprivate.h`
- Purpose: struct and API declarations for CSS lookup accumulator.
- Important symbols/configuration: `GtkCssLookupValue`, `GtkCssLookup` layout with fixed property array.
- Dependencies: static style property count constant, bitmask, variable values.
- Integration role: shared header for cascade engine internals.
- Risks: fixed-size array tied to `GTK_CSS_PROPERTY_N_PROPERTIES`; ABI-sensitive internally.
- Study notes: inspect alongside cascade code to see fill/read phases.

## FILE: `sources/desktop/gtk/gtk/gtkcssmediaquery.c`
- Purpose: parser/evaluator for discrete `@media` conditions.
- Important symbols/configuration: recursive descent over `not/and/or`, comma as OR between conditions, feature format `<name>:<value>`.
- Dependencies: `GtkCssParser`, runtime `GArray` of `GtkCssDiscreteMediaFeature`.
- Integration role: decides whether an `@media` block applies for the current feature set.
- Risks: supports only discrete ident-valued features; unknown feature warns then evaluates false; no range/comparison syntax.
- Study notes: compact implementation aligned with MQ5 structure for the subset it supports.

## FILE: `sources/desktop/gtk/gtk/gtkcssmediaqueryprivate.h`
- Purpose: private media query feature struct/API.
- Important symbols/configuration: `GtkCssDiscreteMediaFeature { name, value }`, `gtk_css_media_query_parse()`.
- Dependencies: `GtkCssParser`, `glib` arrays.
- Integration role: caller provides feature table; parser matches against it.
- Risks: exact identifier matching only.
- Study notes: this file defines the supported feature model explicitly.

## FILE: `sources/desktop/gtk/gtk/gtkcssnode.c`
- Purpose: core CSS node tree and style invalidation/validation engine for GTK styling.
- Important symbols/configuration: node tree links, visibility, declaration/state/class/id setters, invalidation flags, style cache usage, `STYLE_CHANGED` signal, validation walk with bloom filter.
- Dependencies: static/animated styles, style providers, node declaration/cache helpers, frame clock, profiler counters.
- Integration role: central runtime object behind style context; orchestrates selector matching impact, propagation, transitions, and per-frame updates.
- Risks: very complex invalidation/reposition logic; correctness depends on subtle invariants (`style_is_invalid` ordering, sibling/parent propagation); cache invalidation edge cases can cause stale styles if broken.
- Study notes: read in this order: invalidation primitives → reposition/tree ops → style ensure/update → validate traversal; track `pending_changes` flow carefully.

## FILE: `sources/desktop/gtk/gtk/gtkcssnodedeclaration.c`
- Purpose: compact refcounted value object for selector-relevant node identity (name/id/state/classes).
- Important symbols/configuration: copy-on-write mutators, sorted class storage with binary search, hash/equality/print, bloom-filter hash add/remove.
- Dependencies: quarks, counting bloom filter, pseudo-class name mapping.
- Integration role: immutable-ish declaration snapshots used in matching and style cache keys.
- Risks: manual memory resizing/copy-on-write logic is delicate; class order normalized by quark sort semantics.
- Study notes: this is the structural key for both fast matching and cache hashing.

## FILE: `sources/desktop/gtk/gtk/gtkcssnodedeclarationprivate.h`
- Purpose: private API for node declaration lifecycle/mutation/query/hash/printing.
- Important symbols/configuration: setter/getter/class ops, bloom hash helpers, hash/equal.
- Dependencies: `GtkStateFlags`, bloom filter, CSS type helpers.
- Integration role: consumed heavily by `gtkcssnode.c` and node style cache.
- Risks: mutable-via-pointer-to-pointer API requires disciplined ownership.
- Study notes: function surface mirrors exactly what selector/state changes can invalidate.

## FILE: `sources/desktop/gtk/gtk/gtkcssnodeprivate.h`
- Purpose: private class/struct/API definition for `GtkCssNode`.
- Important symbols/configuration: struct fields (`pending_changes`, `invalid`, `needs_propagation`, `style_is_invalid`) and class virtual methods (`update_style`, queue/dequeue/validate, provider/clock hooks).
- Dependencies: declaration/cache/style-change/list model/bloom filter internals.
- Integration role: contract for base implementation plus possible specialized subclasses.
- Risks: documented invariants around `style_is_invalid` are critical; violating them can break O(n) validation behavior.
- Study notes: treat comments on invariants as required reading before modifying node logic.

## FILE: `sources/desktop/gtk/gtk/gtkcssnodestylecache.c`
- Purpose: per-parent cache for child style reuse keyed by declaration + first/last-child flags.
- Important symbols/configuration: packed key macros (`PACK/UNPACK_*`), `may_be_stored_in_cache()` restrictions, hash/equal using declaration helpers.
- Dependencies: `GtkCssNodeDeclaration`, `GtkCssStaticStyle`, debug flag `NO_CSS_CACHE`.
- Integration role: performance layer reducing repeated style recomputation for similar siblings.
- Risks: only caches styles independent of sibling position/relationships; misuse would create incorrect style sharing.
- Study notes: understand why `ANY_SIBLING` and `NTH_*` changes disqualify caching.

## FILE: `sources/desktop/gtk/gtk/gtkcssnodestylecacheprivate.h`
- Purpose: private API for node style cache object.
- Important symbols/configuration: create/ref/unref/get-style/insert/lookup.
- Dependencies: node declaration and style types.
- Integration role: used by `gtkcssnode.c` during style creation and global parent-cache lookup.
- Risks: cache lifetime/refcounting must align with node/style lifecycle.
- Study notes: simple surface; policy lives mostly in `.c` (`may_be_stored_in_cache`).

