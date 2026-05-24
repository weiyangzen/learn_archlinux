# Research: sources/desktop/gtk/gtk/gtkcssanimatedstyleprivate.h

Source group: `group-010515-c9e86351b41c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkcssanimatedstyle.c`
- **Purpose:** Implements `GtkCssAnimatedStyle`, a `GtkCssStyle` wrapper that overlays transitions, keyframe animations, and dynamic CSS values on top of a base style.
- **Important symbols/config:** `DEFINE_VALUES` recompute helpers; `DEFINE_UNSHARE` copy-on-write for style value groups; `gtk_css_animated_style_set_animated_value()` giant property switch; creation paths `gtk_css_animated_style_new()` / `_new_advance()`.
- **Dependencies:** `GtkStyleAnimation` polymorphic API, transition/animation implementations, CSS value compute/resolve machinery, style provider keyframes, custom-property pool/variable sets.
- **Integration role:** Central runtime compositor for style animation frames; called when style changes or time advances, then applies animated values and resolves used values.
- **Risks:** Very large per-property switch is high-maintenance; transition list indexing is subtle (mix of `i` vs mapped transition index); heavy reliance on shared-then-unshared value structs can hide mutation bugs.
- **Study notes:** Trace lifecycle: build animation list → clone base value groups → apply animations → resolve used values; also inspect custom-variable recompute path (`set_animated_custom_value` + `recompute`).

## `sources/desktop/gtk/gtk/gtkcssanimatedstyleprivate.h`
- **Purpose:** Private type/API contract for `GtkCssAnimatedStyle`.
- **Important symbols/config:** Struct fields `style`, `parent_style`, `provider`, `current_time`, `animations`, `n_animations`; constructors and getter APIs; animated value setters.
- **Dependencies:** `GtkCssStyle` inheritance and `GtkStyleProvider`.
- **Integration role:** Header consumed by animation engines (`gtkcssanimation.c`, transition code) to apply runtime style overrides.
- **Risks:** Stores raw `gpointer *animations` (typed by convention), so misuse is possible if class checks are skipped.
- **Study notes:** Keep this header aligned with constructor semantics in `.c` to avoid ABI/internal mismatch.

## `sources/desktop/gtk/gtk/gtkcssanimation.c`
- **Purpose:** Implements CSS keyframe animation object (`GtkCssAnimation`) as a `GtkStyleAnimation` backend.
- **Important symbols/config:** `gtk_css_animation_is_executing()`, `gtk_css_animation_get_progress()`, `gtk_css_animation_apply_values()`, `_gtk_css_animation_new()`, `_advance_with_play_state()`.
- **Dependencies:** `GtkProgressTracker`, easing values, computed keyframes API, animated-style mutators.
- **Integration role:** Per-frame evaluator that resolves keyframes at eased progress and writes both custom properties and normal properties into `GtkCssAnimatedStyle`.
- **Risks:** `is_finished()` always returns `FALSE`, so cleanup relies on higher-level progress/static checks; repeated recompute when animating custom properties can be expensive.
- **Study notes:** Compare paused vs running behavior through tracker calls (`skip_frame` vs `advance_frame`) and fill-mode gating.

## `sources/desktop/gtk/gtk/gtkcssanimationprivate.h`
- **Purpose:** Private struct/function declarations for `GtkCssAnimation`.
- **Important symbols/config:** Stored fields (name, keyframes, ease, direction/play/fill, tracker); constructors and type-test helper.
- **Dependencies:** `gtkstyleanimationprivate.h`, keyframes and progress tracker internals.
- **Integration role:** Shared internal contract for animation creation/advancement from style code.
- **Risks:** No GObject; manual ref-count/object discipline is required everywhere.
- **Study notes:** Understand class-table pattern (`GtkStyleAnimationClass`) used instead of GType instance for these animation objects.

## `sources/desktop/gtk/gtk/gtkcssarrayvalue.c`
- **Purpose:** Implements array/list CSS values (comma-separated) including compute/resolve/transition/dynamic behavior.
- **Important symbols/config:** `_gtk_css_array_value_new_from_array()`, `_get_nth()` modulo access, transition strategies (`repeat` via LCM, `extend` with defaults), parser with 128-item cap.
- **Dependencies:** Core `GtkCssValue` virtual API, number/style-property helpers, image value fallback for background-image.
- **Integration role:** Backbone for multi-value properties (transitions, animations, layered backgrounds).
- **Risks:** Transition support is property-specific and incomplete by design (warnings/default `NULL`); modulo indexing can mask length mismatches.
- **Study notes:** Follow transition behavior per property to understand which multi-value properties interpolate versus fail.

## `sources/desktop/gtk/gtk/gtkcssarrayvalueprivate.h`
- **Purpose:** Private API for creating/parsing/indexing array CSS values.
- **Important symbols/config:** `_new`, `_new_from_array`, `_parse`, `_get_nth`, `_get_n_values`.
- **Dependencies:** CSS tokenizer/parser and generic value types.
- **Integration role:** Used widely by transition/animation/color parsing code for list-valued properties.
- **Risks:** Caller must respect ownership/refs when passing arrays.
- **Study notes:** `_get_nth` semantics (scalar passthrough + modulo for arrays) are key to interpreting repeated CSS lists.

## `sources/desktop/gtk/gtk/gtkcssbgsizevalue.c`
- **Purpose:** Implements `background-size` value type (`auto`, `cover`, `contain`, explicit x/y).
- **Important symbols/config:** Singletons (`auto`, `cover`, `contain`), parser, transition rules, `_compute_size()` for concrete image dimensions.
- **Dependencies:** CSS number parsing, `GtkCssImage` aspect/concrete-size helpers.
- **Integration role:** Used by background painting pipeline to convert style tokens into actual render sizes.
- **Risks:** Transition returns `NULL` when forms mismatch; invalid/non-positive explicit sizes collapse to zero output dimensions.
- **Study notes:** Cover/contain branch preserves aspect ratio; explicit `auto` handling is delegated through zero placeholders.

## `sources/desktop/gtk/gtk/gtkcssbgsizevalueprivate.h`
- **Purpose:** Private declarations for background-size value create/parse/compute-size helpers.
- **Important symbols/config:** `_gtk_css_bg_size_value_compute_size()` API surface.
- **Dependencies:** Parser/tokenizer, image/value internals.
- **Integration role:** Consumed by background rendering/layout code.
- **Risks:** Correct caller-provided area dimensions are required for percent resolution.
- **Study notes:** Pair with `.c` to map parse forms to runtime sizing behavior.

## `sources/desktop/gtk/gtk/gtkcssbordervalue.c`
- **Purpose:** Implements 1–4 sided border-like shorthand value container (with optional `fill` flag).
- **Important symbols/config:** Parse expansion logic (`top/right/bottom/left` replication), side getters, print compaction logic.
- **Dependencies:** Number value parser and generic value operations.
- **Integration role:** Shared representation for border-image slice/width and similar 4-side numeric shorthand properties.
- **Risks:** `transition` unimplemented (`NULL`) so animations on this compound type are unsupported directly.
- **Study notes:** Parse accepts `auto`/`fill` conditionally via flags, making behavior property-dependent.

## `sources/desktop/gtk/gtk/gtkcssbordervalueprivate.h`
- **Purpose:** Private API for border value creation, parsing, and per-side access.
- **Important symbols/config:** `_parse(... flags, allow_auto, allow_fill)` controls grammar.
- **Dependencies:** parser/tokenizer, number/value internals.
- **Integration role:** Called by property parsers for border-related shorthands.
- **Risks:** Mis-set flags can silently alter accepted syntax.
- **Study notes:** Side getters are used downstream when decomposing for layout/render.

## `sources/desktop/gtk/gtk/gtkcssboxesimplprivate.h`
- **Purpose:** Inline implementation of lazy CSS box model geometry (`content/padding/border/margin/outline`) and rounded-rect corner math.
- **Important symbols/config:** init helpers, `*_compute_*_rect/box`, grow/shrink helpers, border-radius clamp/shrink logic.
- **Dependencies:** `GtkCssStyle` value groups (size/border/outline), `graphene`/`GskRoundedRect`, widget private size.
- **Integration role:** Critical geometry utility used during rendering/hit testing/layout-adjacent painting paths.
- **Risks:** Inline math-heavy code is performance-critical and subtle; underflow FIXME in shrink path indicates potential negative-size edge cases.
- **Study notes:** Lazy flags (`has_rect`, `has_box`) are central for performance; understand conversion flow between rect-only and rounded-box forms.

## `sources/desktop/gtk/gtk/gtkcssboxesprivate.h`
- **Purpose:** Public-private wrapper defining `GtkCssBoxes` struct and inline API, then including impl header.
- **Important symbols/config:** Extended box enums (`MARGIN_BOX`, `OUTLINE_BOX`), lazy storage arrays, function declarations.
- **Dependencies:** CSS types, GSK rounded rect types, widget/style consumers.
- **Integration role:** Shared utility layer to avoid duplicated box-model math across GTK rendering code.
- **Risks:** Header-inline coupling means ABI/source changes propagate widely.
- **Study notes:** Read this first, then `gtkcssboxesimplprivate.h` for implementation details.

## `sources/desktop/gtk/gtk/gtkcsscalcvalue.c`
- **Purpose:** Parser for `calc()` expressions and related math functions (`clamp`, `round`, generic 2-arg/N-arg math forms).
- **Important symbols/config:** Recursive descent pieces (`parse_value`, `parse_product`, `parse_sum`), argument callback structs, dimension consistency checks.
- **Dependencies:** CSS parser/token stream and number/math value constructors.
- **Integration role:** Front door for complex numeric CSS expressions before compute-time resolution.
- **Risks:** Unit/type consistency is enforced late in some paths; recursive parsing plus permissive flags can make error cases tricky.
- **Study notes:** Operator precedence is explicit (`*`/`/` in product, `+`/`-` in sum); negative handling intentionally defers positivity rules to compute-time.

## `sources/desktop/gtk/gtk/gtkcsscalcvalueprivate.h`
- **Purpose:** Private declarations for calc/math parsing entry points.
- **Important symbols/config:** APIs for `calc`, `clamp`, `round`, `arg2`, `argn`.
- **Dependencies:** number parser context/flags.
- **Integration role:** Used by property parsers needing numeric expression support.
- **Risks:** Callers must pass correct parse flags and math-type enum IDs.
- **Study notes:** Map each API to corresponding function syntax and arity constraints in `.c`.

## `sources/desktop/gtk/gtk/gtkcsscolor.c`
- **Purpose:** Core color-space engine: initialization with missing components, conversion across CSS Color 4 spaces, interpolation semantics, serialization, and GDK bridging.
- **Important symbols/config:** `gtk_css_color_convert()`, `gtk_css_color_interpolate()`, hue interpolation modes, missing-component propagation (`collect_analogous_missing`), premultiply/unpremultiply handling.
- **Dependencies:** color utility transforms (`gtkcolorutilsprivate.h`), parser/token helpers for interpolation method, GDK color state APIs.
- **Integration role:** Shared low-level color math used by color values, mixing, rendering handoff, and serialization.
- **Risks:** Some spec TODOs remain (white-point adaptation, gamut mapping); conversion chains for wide-gamut/HDR are complex and easy to regress.
- **Study notes:** Interpolation path is spec-oriented: convert→fill missing analogs→hue adjust→premultiply blend→normalize/unpremultiply.

## `sources/desktop/gtk/gtk/gtkcsscolorprivate.h`
- **Purpose:** Defines `GtkCssColor` struct and private API for conversion/interpolation/printing and parser helpers.
- **Important symbols/config:** `color_space`, `values[4]`, `missing` bitmask; inline equality/missing/component access.
- **Dependencies:** CSS parser internals, GDK/GSK private color types.
- **Integration role:** Core type contract used by `gtkcsscolorvalue.c` and rendering adapters.
- **Risks:** Header copyright year `2040` looks anomalous (likely typo); bitmask semantics must remain consistent with conversion code.
- **Study notes:** Missing-component model is as important as numeric values for correct interpolation/serialization behavior.

## `sources/desktop/gtk/gtk/gtkcsscolorvalue.c`
- **Purpose:** Implements full CSS color value object lifecycle: parse, compute/resolve, transitions, legacy/deprecated functions, `currentcolor`, named colors, relative colors, and `color-mix`.
- **Important symbols/config:** `ColorType` union model; `gtk_css_color_value_resolve` recursion/cycle detection; parse framework for legacy vs modern function syntax; singleton values (transparent/white/currentcolor).
- **Dependencies:** `gtkcsscolor.c` conversion/interpolation APIs, style provider named-color lookup, number parser, GDK RGBA/HSLA helpers.
- **Integration role:** Primary value-class implementation for all color properties in GTK CSS pipeline.
- **Risks:** Large parser with many branches is bug-prone; deprecated syntax still supported increases complexity; fallback behavior on resolve failure can hide authoring errors.
- **Study notes:** Distinguish compute-time resolution (keeps `currentcolor`) vs use-time resolution (replaces it); inspect `normalize_color_mix_percentages()` for spec-like percentage semantics.

## `sources/desktop/gtk/gtk/gtkcsscolorvalueprivate.h`
- **Purpose:** Private API for color value construction/parsing/introspection.
- **Important symbols/config:** constructors for common/special colors, `can_parse`/`parse`, RGBA/color getters, coordinate extraction helper.
- **Dependencies:** parser/tokenizer, generic CSS value, color core type.
- **Integration role:** Imported by property parsers and style code needing color value operations.
- **Risks:** Getter functions assume resolved `COLOR_TYPE_COLOR` in some paths.
- **Study notes:** `get_coord()` can convert color spaces and apply legacy sRGB scaling, useful for relative color expressions.

## `sources/desktop/gtk/gtk/gtkcsscornervalue.c`
- **Purpose:** Implements corner radius value (`x y`) with compute/transition/print and optimized small singletons.
- **Important symbols/config:** `_gtk_css_corner_value_new`, parser, `_get_x/_get_y`, `gtk_css_corner_value_is_zero`, singleton init for 0..7px equal corners.
- **Dependencies:** number and dimension value helpers.
- **Integration role:** Used by border-radius and rounded-box computations (`gtkcssboxesimplprivate.h`).
- **Risks:** Singleton optimization depends on pointer identity of dimension values; transition fails if subcomponent transitions fail.
- **Study notes:** `is_zero` gracefully handles both corner-class and raw dimension-class values.

## `sources/desktop/gtk/gtk/gtkcsscornervalueprivate.h`
- **Purpose:** Private declarations for corner value parse/create/query helpers.
- **Important symbols/config:** API to fetch x/y resolved amounts and zero-check helper.
- **Dependencies:** tokenizer/parser/value internals.
- **Integration role:** Consumed by border-radius parsing and geometry code.
- **Risks:** Callers must pass correct percent base when querying x/y.
- **Study notes:** Pair this with box computation code to see end-to-end radius handling.

## `sources/desktop/gtk/gtk/gtkcsscustompropertypool.c`
- **Purpose:** Global pool mapping custom CSS property names to integer IDs with manual ref-counted name entries.
- **Important symbols/config:** singleton `gtk_css_custom_property_pool_get()`, add/lookup/ref/unref/get_name APIs, `GArray` storage + `GHashTable` mapping.
- **Dependencies:** GLib object/containers.
- **Integration role:** Provides stable ID indirection for custom properties (`--foo`) used by style variable sets and animations.
- **Risks:** Global singleton is not thread-safe by itself; IDs are never recycled (explicit TODO), so long-lived churn can grow memory/ID space.
- **Study notes:** IDs are 1-based (`len`), and unref removes mapping/name but keeps array slot (tombstone-like behavior).

