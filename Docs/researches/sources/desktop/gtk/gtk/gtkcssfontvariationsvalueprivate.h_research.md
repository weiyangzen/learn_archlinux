# Research: sources/desktop/gtk/gtk/gtkcssfontvariationsvalueprivate.h

Source group: `group-010516-a50cd7ef36eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkcsscustompropertypoolprivate.h`
- **Purpose:** Private API for a global pool that interns CSS custom property names (`--foo`) into integer IDs.
- **Important symbols/config:** `GtkCssCustomPropertyPool` GObject type; `add`, `lookup`, `get_name`, and per-ID `ref/unref`.
- **Dependencies:** `glib-object.h` only.
- **Integration role:** Shared registry used by parser/style layers to store custom-property names compactly and compare by ID.
- **Risks:** ID lifetime correctness depends on balanced `ref/unref`; misuse can leak or invalidate mappings.
- **Study notes:** Find implementation to confirm thread-safety and whether pool is process-global singleton.

### `sources/desktop/gtk/gtk/gtkcssdimensionvalue.c`
- **Purpose:** Parses numeric CSS dimensions/percentages into `GtkCssValue`.
- **Important symbols/config:** `gtk_css_dimension_value_parse`; unit table for `px/pt/em/.../deg/s/ms`; flags `GTK_CSS_PARSE_*` and `GTK_CSS_POSITIVE_ONLY`.
- **Dependencies:** CSS parser/token APIs and dimension value constructor.
- **Integration role:** Core numeric parser reused by many property parsers.
- **Risks:** Zero-without-unit coercion depends on parse flags; wrong flags at call sites can silently change semantics.
- **Study notes:** Audit callers to ensure `GTK_CSS_PARSE_NUMBER` vs typed units are intentional.

### `sources/desktop/gtk/gtk/gtkcssdimensionvalueprivate.h`
- **Purpose:** Private declaration of dimension parser entry point.
- **Important symbols/config:** `gtk_css_dimension_value_parse(parser, flags)`.
- **Dependencies:** `gtkcssnumbervalueprivate.h`.
- **Integration role:** Header bridge for modules needing dimension parsing.
- **Risks:** None in header itself; correctness lives in flag discipline.
- **Study notes:** Track this API usage in parser code paths for consistency.

### `sources/desktop/gtk/gtk/gtkcssdynamic.c`
- **Purpose:** Implements a non-finishing style animation that reevaluates dynamic CSS values at a timestamp.
- **Important symbols/config:** `GtkCssDynamic`; class vtable with `apply_values`, `advance`; always returns `FALSE` for finished/static.
- **Dependencies:** `GtkStyleAnimation`, animated style accessors, dynamic value evaluation.
- **Integration role:** Runtime mechanism for time-dependent CSS values.
- **Risks:** Always non-finished/static means external systems must control lifecycle to avoid perpetual animation work.
- **Study notes:** Check where dynamic animations are instantiated and replaced to bound update cost.

### `sources/desktop/gtk/gtk/gtkcssdynamicprivate.h`
- **Purpose:** Private constructor declaration for dynamic animation object.
- **Important symbols/config:** `gtk_css_dynamic_new(gint64 timestamp)`.
- **Dependencies:** `gtkstyleanimationprivate.h`, progress tracker private header.
- **Integration role:** Internal factory used by style animation system.
- **Risks:** Timestamp interpretation must match dynamic value functions.
- **Study notes:** Validate timestamp source (monotonic vs frame clock).

### `sources/desktop/gtk/gtk/gtkcsseasevalue.c`
- **Purpose:** Represents/parses/evaluates easing functions (cubic-bezier, steps) for CSS animations.
- **Important symbols/config:** `_gtk_css_ease_value_parse`, `_gtk_css_ease_value_transform`, preset keywords (`ease`, `linear`, etc.), `steps()`.
- **Dependencies:** CSS parser/token APIs, math (`fabs`, `floor`), generic `GtkCssValue` vtable.
- **Integration role:** Timing-function backend used by animation interpolation logic.
- **Risks:** Exact float equality used for keyword printing; transform uses iterative solve with fixed epsilon; ease-value transitions return `NULL` (non-interpolable as values themselves).
- **Study notes:** If easing interpolation is needed, implement `gtk_css_value_ease_transition`.

### `sources/desktop/gtk/gtk/gtkcsseasevalueprivate.h`
- **Purpose:** Private declarations for ease value creation/parsing/transform.
- **Important symbols/config:** `_gtk_css_ease_value_new_cubic_bezier`, `_gtk_css_ease_value_can_parse`, `_gtk_css_ease_value_parse`, `_gtk_css_ease_value_transform`.
- **Dependencies:** parser/tokenizer headers, `gtkcssvalueprivate.h`.
- **Integration role:** Exposes ease APIs to animation/property parsers.
- **Risks:** No ABI protection (private header), so internal refactors affect many modules.
- **Study notes:** Map callers in animation shorthand parsing.

### `sources/desktop/gtk/gtk/gtkcssenumvalue.c`
- **Purpose:** Central implementation for many keyword/enum/bitflag CSS values and selected computed conversions (notably font size/weight).
- **Important symbols/config:** Numerous `_value_new/_try_parse/_get` triplets; static singleton arrays; flag validators for ligature/numeric/east-asian/text-decoration combinations.
- **Dependencies:** CSS parser/value infra, Pango enums, GSK blend modes, GTK settings/provider/style internals, popcount helper.
- **Integration role:** Shared parser/value backend for many style properties.
- **Risks:** Mix of pointer-identity equality (singletons) and value equality (dynamic flag objects) can be fragile if construction patterns change; file is large and cross-domain (parsing + compute policy), raising maintenance risk.
- **Study notes:** Good target for modular split: base enum helpers vs font compute policy vs flag combinator logic.

### `sources/desktop/gtk/gtk/gtkcssenumvalueprivate.h`
- **Purpose:** Private declarations for all enum/flag CSS value helpers in `gtkcssenumvalue.c`.
- **Important symbols/config:** API surface for blend/border/font/text/animation direction/fill/icon/etc.
- **Dependencies:** GTK enums/types, parser/tokenizer, `gtkcssvalueprivate.h`.
- **Integration role:** Contract header for many property parsers/computers.
- **Risks:** Very broad header increases coupling and rebuild impact.
- **Study notes:** Consider grouping declarations by domain in future refactors.

### `sources/desktop/gtk/gtk/gtkcssfiltervalue.c`
- **Purpose:** Implements CSS `filter` value parsing, equality/transition/compute, and rendering push/pop on snapshots.
- **Important symbols/config:** `GtkCssFilterType` union model; matrix-capable filters vs blur/drop-shadow/SVG special paths; `gtk_css_filter_value_parse`; snapshot push/pop pair.
- **Dependencies:** CSS parser/value infra, shadow/number values, SVG loader/renderer, snapshot APIs, graphene math, blur helper.
- **Integration role:** End-to-end pipeline from textual `filter:` to render node operations.
- **Risks:** SVG URL parsing and file/data loading are complex error surfaces; filter compatibility rules can make transitions return `NULL`; matrix composition order must stay exact.
- **Study notes:** Verify caller always balances `push_snapshot`/`pop_snapshot`; test mixed SVG/blur/matrix filter chains.

### `sources/desktop/gtk/gtk/gtkcssfiltervalueprivate.h`
- **Purpose:** Private API for filter value creation/parsing and snapshot application.
- **Important symbols/config:** `new_none`, `parse`, `is_none`, `push_snapshot`, `pop_snapshot`.
- **Dependencies:** parser/tokenizer, graphene rect, snapshot and css value types.
- **Integration role:** Used by property compute/render stages.
- **Risks:** Push/pop API is stateful; misuse can corrupt snapshot stack.
- **Study notes:** Add invariants/tests around nested filter stacks.

### `sources/desktop/gtk/gtk/gtkcssfontfeaturesvalue.c`
- **Purpose:** Implements `font-feature-settings` value as OpenType tag→int map.
- **Important symbols/config:** hash table storage, `"normal"` singleton default, parser for `"tag" on|off|int`, serializer and transition behavior.
- **Dependencies:** parser/tokenizer, hash tables, css value infra.
- **Integration role:** Converts CSS feature settings into string form consumable by text stack.
- **Risks:** Transition is step-like for per-feature values (abrupt at midpoint for shared tags, abrupt add/remove for unmatched tags).
- **Study notes:** Deterministic print order is not guaranteed (hash iteration); okay for semantics, noisy for snapshots/tests.

### `sources/desktop/gtk/gtk/gtkcssfontfeaturesvalueprivate.h`
- **Purpose:** Private declarations for font-feature value APIs.
- **Important symbols/config:** `new_default`, `parse`, `get_features`.
- **Dependencies:** parser/tokenizer and css value base.
- **Integration role:** Hook used by font property parsing/computation.
- **Risks:** Returned feature string ownership must be handled correctly by callers.
- **Study notes:** Confirm downstream expects `NULL` for `"normal"`.

### `sources/desktop/gtk/gtk/gtkcssfontvariationsvalue.c`
- **Purpose:** Implements `font-variation-settings` value as OpenType axis→numeric CSS value map.
- **Important symbols/config:** default singleton `"normal"`, parser for `"axis" <number>`, transition via per-axis value interpolation.
- **Dependencies:** parser/tokenizer, number values, hash tables.
- **Integration role:** Provides variable-font axis settings through CSS.
- **Risks:** As with features, unmatched axes transition abruptly; hash iteration order affects serialized string stability.
- **Study notes:** `get_variations()` outputs `name=value` CSV for downstream font API bridging.

### `sources/desktop/gtk/gtk/gtkcssfontvariationsvalueprivate.h`
- **Purpose:** Private declarations for font-variation value APIs.
- **Important symbols/config:** `new_default`, `parse`, `get_variations`.
- **Dependencies:** parser/tokenizer and css value infra.
- **Integration role:** Internal interface for variable-font property handling.
- **Risks:** Caller ownership of returned string; ensure freed.
- **Study notes:** Validate axis tag constraints (4 printable ASCII) across all callers.

### `sources/desktop/gtk/gtk/gtkcssimage.c`
- **Purpose:** Abstract base class for all CSS image types.
- **Important symbols/config:** virtuals for parse/compute/equal/transition/snapshot/dynamic/resolve; parser dispatch table for image syntaxes.
- **Dependencies:** GObject type system, CSS parser/style compute context, snapshot/render node APIs.
- **Integration role:** Unifies gradients, URLs, icon-theme, fallback, cross-fade, etc. under one polymorphic interface.
- **Risks:** Default `equal` returns `FALSE`, so subclasses must implement for caching/transition efficiency; parser-type dispatch must stay in sync with supported subclasses.
- **Study notes:** `_gtk_css_image_get_concrete_size` implements CSS default sizing algorithm and is central for layout correctness.

### `sources/desktop/gtk/gtk/gtkcssimageconic.c`
- **Purpose:** Conic-gradient image implementation: parse, print, compute, transition, resolve, snapshot.
- **Important symbols/config:** `GtkCssImageConicColorStop` (`color`, optional `offset`, optional `transition_hint`), center/rotation, color interpolation controls.
- **Dependencies:** color/number/position value helpers, gradient/snapshot APIs, math.
- **Integration role:** Backend for `conic-gradient(...)` CSS images.
- **Risks:** Stop normalization/interpolation hint handling is subtle; transition only works when structural shape matches (same stop count and option presence).
- **Study notes:** Non-sRGB interpolation currently warns as unsupported; behavior still routes through gradient interpolation state.

### `sources/desktop/gtk/gtk/gtkcssimageconicprivate.h`
- **Purpose:** Private type/layout declaration for conic gradient image.
- **Important symbols/config:** struct fields for center, rotation, color-space/hue interpolation, stop array.
- **Dependencies:** base css image/value headers.
- **Integration role:** Shared layout for implementation and any tightly-coupled modules.
- **Risks:** Manual memory-managed arrays require strict dispose discipline.
- **Study notes:** Useful for understanding transition/equality constraints in `.c`.

### `sources/desktop/gtk/gtk/gtkcssimagecrossfade.c`
- **Purpose:** Implements `cross-fade(...)` CSS image with multiple image entries and optional per-entry percentages.
- **Important symbols/config:** `CrossFadeEntry` (`has_progress`, `progress`, `image`), progress rebalancing for unspecified weights, snapshot via nested cross-fade pushes.
- **Dependencies:** image parser/value infra, number parsing, color fallback image helper, snapshot APIs.
- **Integration role:** Used directly by CSS `cross-fade` and as generic fallback transition in base image class.
- **Risks:** Width/height computation is explicitly approximate (commented); nested snapshot cross-fades can be performance-sensitive with many layers.
- **Study notes:** Parsing accepts either image syntax or color token (converted to fallback image).

### `sources/desktop/gtk/gtk/gtkcssimagecrossfadeprivate.h`
- **Purpose:** Private type declaration and helper constructor for cross-fade image.
- **Important symbols/config:** `GtkCssImageCrossFade` (`GArray *images`, `total_progress`), `_gtk_css_image_cross_fade_new`.
- **Dependencies:** base css image API.
- **Integration role:** Internal helper used by generic image transitions and parser.
- **Risks:** Requires careful array clear func/object ref ownership.
- **Study notes:** Constructor is a key bridge from generic transition to concrete image node.

### `sources/desktop/gtk/gtk/gtkcssimagefallback.c`
- **Purpose:** Implements CSS `image(...)` fallback list plus optional color fallback.
- **Important symbols/config:** `images[]`, `n_images`, `used` chosen valid image index, optional `color`.
- **Dependencies:** image/value parsers, style provider/context, snapshot color append.
- **Integration role:** Robust fallback mechanism when earlier image candidates are invalid/unavailable.
- **Risks:** Equality depends on selected `used` branch, not full original list semantics; fallback resolution logic is nuanced.
- **Study notes:** If no valid image and no color, snapshot paints debug red.

### `sources/desktop/gtk/gtk/gtkcssimagefallbackprivate.h`
- **Purpose:** Private type declaration for fallback image and color-only constructor.
- **Important symbols/config:** `_gtk_css_image_fallback_new_for_color`.
- **Dependencies:** base image/value headers.
- **Integration role:** Supports parsing and color-to-image adaptation.
- **Risks:** `used` sentinel (`-1`) is central; corruption would mis-route rendering.
- **Study notes:** Helps interpret fallback compute/resolve paths in `.c`.

### `sources/desktop/gtk/gtk/gtkcssimageicontheme.c`
- **Purpose:** Implements `-gtk-icontheme("name")` CSS image source with symbolic recoloring.
- **Important symbols/config:** icon theme lookup/cache by size; palette-derived 4 symbolic colors; `serial` and `scale` state.
- **Dependencies:** icon theme/settings/style provider internals, symbolic paintable API, palette/color CSS values.
- **Integration role:** Bridges CSS images and icon theme assets for themed UI imagery.
- **Risks:** Caching keyed by size only in this snippet; other factors (theme serial/scale/name) are managed by object state but require careful invalidation across recompute.
- **Study notes:** Compute stage binds display/theme and resolves palette colors from style context.

### `sources/desktop/gtk/gtk/gtkcssimageiconthemeprivate.h`
- **Purpose:** Private type/layout declaration for icon-theme image.
- **Important symbols/config:** fields for `GtkIconTheme*`, symbolic colors, cached icon/size, name, scale, serial.
- **Dependencies:** base image + icon theme headers.
- **Integration role:** Shared object layout for snapshot/compute logic.
- **Risks:** Cache fields and color refs require strict dispose order.
- **Study notes:** `cached_symbolic` exists in struct but is not used in shown implementation.

### `sources/desktop/gtk/gtk/gtkcssimageinvalid.c`
- **Purpose:** Sentinel CSS image type representing invalid image data.
- **Important symbols/config:** no-op snapshot, constant-equal instances, print as `none /* invalid image */`, `is_invalid=TRUE`.
- **Dependencies:** base css image class only.
- **Integration role:** Safe placeholder to keep style/render pipeline running after parse/load failures.
- **Risks:** Silent no-op rendering can hide root-cause unless diagnostics are surfaced elsewhere.
- **Study notes:** Useful to search where this type is injected after URL/image load failures.

### `sources/desktop/gtk/gtk/gtkcssimageinvalidprivate.h`
- **Purpose:** Private declaration for invalid image type and constructor.
- **Important symbols/config:** struct includes `file` and `loaded_image` fields.
- **Dependencies:** base css image header.
- **Integration role:** Internal API for constructing invalid sentinel images.
- **Risks:** Header fields suggest legacy/unused state in current `.c`, which can confuse maintainers.
- **Study notes:** Compare with other branches/revisions to confirm whether those fields are vestigial.

### `sources/desktop/gtk/gtk/gtkcssimagelinear.c`
- **Purpose:** Linear/repeating-linear gradient image implementation.
- **Important symbols/config:** direction by `side` or `angle`, color-space/hue interpolation, stop list with optional transition hints/offsets, repeating range logic.
- **Dependencies:** color/number parser helpers, gradient/snapshot APIs, math.
- **Integration role:** Backend for `linear-gradient(...)` and `repeating-linear-gradient(...)`.
- **Risks:** Geometry/stop normalization is intricate; transition requires strict structural compatibility (same stop count/presence/flags), otherwise falls back to cross-fade.
- **Study notes:** Includes explicit “to side” parsing constraints and anti-conflict checks (e.g., left+right invalid).

### `sources/desktop/gtk/gtk/gtkcssimagelinearprivate.h`
- **Purpose:** Private type/layout declaration for linear gradient image.
- **Important symbols/config:** `GtkCssImageLinearColorStop`, fields `side`, `repeating`, `angle`, interpolation settings, stop array.
- **Dependencies:** base image/value headers.
- **Integration role:** Shared contract for linear gradient implementation internals.
- **Risks:** Manual stop-array memory ownership requires careful transitions/dispose handling.
- **Study notes:** Useful reference when tracing gradient transition and equality logic.

