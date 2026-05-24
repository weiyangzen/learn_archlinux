# Research: sources/desktop/gtk/gtk/svg/gtksvgcontentfitprivate.h

Source group: `group-010611-6dc3815d4ed8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/svg/gtksvg.c`
- **Purpose:** Core `GtkSvg` implementation: parsing/lifecycle glue, animation scheduling, value computation, event handling, rendering-facing state, and GObject/GdkPaintable/GtkSymbolicPaintable integration.
- **Important symbols/config:** `GtkSvg` properties (`resource`, `features`, `playing`, `weight`, `state`, `overflow`, `stylesheet`), error signal `GtkSvg::error`, run modes (`STOPPED/DISCRETE/CONTINUOUS`), feature flags (`GTK_SVG_*`), and timing fields (`load_time`, `current_time`, `next_update`).
- **Dependencies:** Very broad internal stack (`gtksvg*private.h` value/property/filter/parser/timeline modules), GTK CSS parser/data URL, GDK frame clock + textures, GSK path/render nodes, Pango font map, GLib object/signal/time utilities.
- **Integration role:** Central coordinator between parsed SVG model (`SvgElement` tree + `SvgAnimation` objects), style/media updates, animation timeline, frame-clock/timeout scheduling, and snapshot rendering pipeline.
- **Risks:** High complexity and statefulness (clock + timeout + pause/resume + state transitions); subtle ordering rules for animation priority; many non-fatal error paths can hide degraded output; font temp-file management relies on cleanup array lifecycle.
- **Study notes:** Focus on flows: `gtk_svg_set_playing`/`gtk_svg_advance`/`update_animation_state`, `compute_current_values_for_shape`, and event-driven timeline updates (`hover/focus/activate`). There is a suspicious condition in motion offset normalization (`if (offset < 9) offset += 1`) worth double-checking.

## `sources/desktop/gtk/gtk/svg/gtksvg.h`
- **Purpose:** Public API contract for `GtkSvg`.
- **Important symbols/config:** Constructors/loaders, serialization/write API, animation control (`set_frame_clock`, `play`, `pause`), state/weight/overflow/stylesheet/settings, `GtkSvgFeatures`, `GtkSvgError`, `GtkSvgLocation`.
- **Dependencies:** Public GTK/GDK/GSK headers and generated enum types.
- **Integration role:** Defines the stable interface exposed to applications and UI files (notably `resource` property usage).
- **Risks:** Feature toggles only matter before load (easy misuse); error model is non-fatal so callers must explicitly listen to `::error`.
- **Study notes:** Versioned availability (`GDK_AVAILABLE_IN_4_22/4_24`) indicates API evolution points.

## `sources/desktop/gtk/gtk/svg/gtksvganimation.c`
- **Purpose:** Internal animation engine: object lifecycle, timing semantics, progress computation, state transitions, run-mode hints, cloning, and shadow-reference remapping.
- **Important symbols/config:** `SvgAnimation` init defaults by type, `begin/end` `TimeSpec` arrays, `current/previous` activations, `calc_mode`, additive/accumulate/restart/fill behavior, motion-path support.
- **Dependencies:** `TimeSpec`/`Timeline`, `SvgValue`, `SvgElement`, GSK path/measure, and value types requiring reference remap (`clip`, `mask`, `paint`, `href`, filter functions).
- **Integration role:** Provides state and timing primitives consumed by `gtksvg.c` during frame updates and value computation.
- **Risks:** Timing logic is nuanced (indefinite durations, repeat math, restart behavior, dependency propagation); clone/remap correctness is critical for `<use>` shadow trees.
- **Study notes:** Read `svg_animation_update_state`, `svg_animation_get_progress`, and `svg_animation_resolve_shadow_references` together to understand runtime + cloning behavior.

## `sources/desktop/gtk/gtk/svg/gtksvganimationprivate.h`
- **Purpose:** Private data model/API for animation subsystem.
- **Important symbols/config:** Core enums (`AnimationType`, `CalcMode`, `AnimationStatus`, additive/accumulate/fill/restart), `Frame`, `Activation`, and full `_SvgAnimation` struct.
- **Dependencies:** Private SVG type system and GSK path primitives.
- **Integration role:** Contract between parser/timeline/value-evaluation modules and animation runtime.
- **Risks:** Bitfields + many mutable fields make invariants easy to break if new code bypasses helper APIs.
- **Study notes:** Field comments around `shape/attr/idx` are key for understanding how animations target gradient stops/filter primitives.

## `sources/desktop/gtk/gtk/svg/gtksvgclip.c`
- **Purpose:** Implements `clip-path` as an `SvgValue` variant (`none`, `path(...)`, `url(...)`), including parse/print/equality/interpolation.
- **Important symbols/config:** `SvgClip`, `ClipKind`, `FILL_RULE_OMITTED`, parser callback `parse_clip_path_arg`, getters/setters for URL target shape.
- **Dependencies:** CSS parser internals, path-data parser/converter, `SvgValue` virtual class, `SvgElement` references.
- **Integration role:** Used by style/property resolution and animation interpolation (especially URL reference remap for shadow trees).
- **Risks:** `accumulate` unimplemented (`NULL`); URL equality is pointer-based via resolved `shape`; path parsing error handling depends on CSS parser diagnostics.
- **Study notes:** Interpolation behavior is mixed: morphs path data when possible, otherwise discrete switch at `t=0.5`.

## `sources/desktop/gtk/gtk/svg/gtksvgclipprivate.h`
- **Purpose:** Private API surface for clip values.
- **Important symbols/config:** Constructors, parser, kind/path/id accessors, and URL shape binding.
- **Dependencies:** CSS parser, private SVG core headers, GSK path/fill rule enums.
- **Integration role:** Shared interface for parser, renderer, and animation remapping code.
- **Risks:** URL-backed clips require later `svg_clip_set_shape` resolution; unresolved refs can degrade behavior.
- **Study notes:** Keep distinction clear: stored URL string/id vs resolved `SvgElement*`.

## `sources/desktop/gtk/gtk/svg/gtksvgcolor.c`
- **Purpose:** Implements SVG color value semantics (`currentColor`, symbolic system colors, plain RGBA) with parse/resolve/print/interpolate/accumulate.
- **Important symbols/config:** `SvgColor`, `ColorKind`, static canonical values (symbolics/current/black/transparent), symbolic names (`SymbolicForeground`, etc.), feature-gated resolution of symbolic colors.
- **Dependencies:** GDK color internals (`GdkColor` conversions/interpolation state), CSS RGBA parser, `SvgComputeContext`, `SvgElement`.
- **Integration role:** Core color property behavior across rendering and animation interpolation, including linear-vs-sRGB interpolation context.
- **Risks:** Symbolic colors resolve to transparent when extensions are disabled; `currentColor` fallback behavior depends on parent/current property availability.
- **Study notes:** `svg_color_resolve` is the semantic center; compare with how `gtksvg.c` toggles interpolation color state per animation.

## `sources/desktop/gtk/gtk/svg/gtksvgcolorprivate.h`
- **Purpose:** Private declarations for color value constructors/parsers/accessors.
- **Important symbols/config:** `ColorKind` enum and APIs for symbolic/current/plain color creation and introspection.
- **Dependencies:** CSS parser, `SvgValue`, GDK private color type, GTK symbolic color enum.
- **Integration role:** Enables parser/property/renderer modules to handle color uniformly as `SvgValue`.
- **Risks:** Relies on private GDK color APIs; external consumers should not depend on this header.
- **Study notes:** `symbolic_system_color()` helper ties symbolic enum values to parser-visible identifiers.

## `sources/desktop/gtk/gtk/svg/gtksvgcolorstop.c`
- **Purpose:** Manages gradient stop objects (specified/base/current property triplets, CSS metadata, inline style storage, cloning/equality).
- **Important symbols/config:** `_SvgColorStop` fields, property index mapping (`FIRST_STOP_PROPERTY..LAST_STOP_PROPERTY`), CSS node setup (`stop`), importance bitset.
- **Dependencies:** `SvgValue` lifecycle, property initial-value API, GTK CSS node internals, string parsing helpers.
- **Integration role:** Bridge between gradient element model and style/animation system (stop-level properties can be animated and inherited).
- **Risks:** Clone shares `inline_styles` via `g_array_ref` (intentional but shared mutable state risk if modified later); proper ref/unref discipline is critical across three value layers.
- **Study notes:** Read alongside `gtksvg.c` `shape_*_value` helpers where stop `idx` is offset by +1.

## `sources/desktop/gtk/gtk/svg/gtksvgcolorstopprivate.h`
- **Purpose:** Private API for creating/mutating/querying `SvgColorStop`.
- **Important symbols/config:** Full setter/getter set for specified/base/current values, metadata (`id/style/classes/origin`), equality, cloning, inline styles access.
- **Dependencies:** GTK CSS node private API and core private SVG types.
- **Integration role:** Used by parser, style application, animation evaluator, and serialization/equality logic.
- **Risks:** API exposes many mutable entry points; call-order mistakes can desync attrs/bitfields vs actual values.
- **Study notes:** `svg_color_stop_get_index/get_property` are canonical mapping utilities and should be reused instead of ad hoc arithmetic.

## `sources/desktop/gtk/gtk/svg/gtksvgcolorutilsprivate.h`
- **Purpose:** Inline utility for applying a color matrix + offset in a chosen color state.
- **Important symbols/config:** `color_apply_color_matrix(...)` converts to target state, transforms RGBA vec4, writes new `GdkColor`.
- **Dependencies:** `GdkColor`, Graphene matrix/vector math.
- **Integration role:** Shared low-level helper likely used by filter/color-effect paths.
- **Risks:** No clamping logic shown here; correctness depends on `gdk_color_init` handling out-of-range transformed values.
- **Study notes:** Simple but performance-sensitive utility; inline avoids call overhead in hot paths.

## `sources/desktop/gtk/gtk/svg/gtksvgcontentfit.c`
- **Purpose:** Value type for SVG preserve-aspect-ratio/content-fit semantics (`none` or `x*Y*` + `meet/slice`).
- **Important symbols/config:** `SvgContentFit`, enums `Align`/`MeetOrSlice`, parse/print/equality/interpolate accessors.
- **Dependencies:** CSS parser and `SvgValue` framework.
- **Integration role:** Consumed by viewport/viewBox mapping logic (e.g., `apply_view` and sizing/render transforms in core code).
- **Risks:** Interpolation/accumulation are effectively discrete (`accumulate` unimplemented); parse returns `NULL` for invalid combos without rich diagnostics here.
- **Study notes:** Default object (`xMidYMid meet`) is canonicalized to a static instance, reducing allocations.

## `sources/desktop/gtk/gtk/svg/gtksvgcontentfitprivate.h`
- **Purpose:** Private declaration header for content-fit value handling.
- **Important symbols/config:** Constructors, parser, and getters for `none`, align axes, and meet/slice mode.
- **Dependencies:** CSS parser and private SVG enums/types.
- **Integration role:** Shared interface used by parser/property resolution/render sizing code.
- **Risks:** Minimal; correctness largely depends on callers respecting enum invariants.
- **Study notes:** Good entry point to trace preserveAspectRatio handling end-to-end.

## `sources/desktop/gtk/gtk/svg/gtksvgdasharray.c`
- **Purpose:** Implements `stroke-dasharray` value type with unit-aware parsing, printing, interpolation, and resolution to device units.
- **Important symbols/config:** `SvgDashArray` with `DashArrayKind` (`none` vs values), per-dash `value+unit`, LCM-based interpolation of arrays with different lengths.
- **Dependencies:** CSS parser, numeric/unit parsers, geometry helpers (`normalized_diagonal`, viewport/absolute/unit conversion), font-size lookup for `em/ex`.
- **Integration role:** Used by stroke rendering and dasharray animations; resolves percentages/relative units against viewport and current font context.
- **Risks:** `accumulate` unimplemented; interpolation requires matching units per position after repetition, else falls back discretely; negative/edge numeric handling depends on parser flags.
- **Study notes:** `svg_dash_array_resolve` is key for unit semantics; animation behavior depends on prior normalization to numeric units.

## `sources/desktop/gtk/gtk/svg/gtksvgdasharrayprivate.h`
- **Purpose:** Private API for dasharray values.
- **Important symbols/config:** Constructors/parser plus accessors (`kind`, `length`, per-entry unit/value).
- **Dependencies:** CSS parser, private SVG value/unit core.
- **Integration role:** Contract between parser, renderer, and animation evaluator for dash patterns.
- **Risks:** Consumers must respect bounds (`pos < length`) and unit interpretation (`get()` with percentage base parameter).
- **Study notes:** API keeps parsing and resolved-value usage separate; callers should resolve before rendering math.

