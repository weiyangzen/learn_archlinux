# Research: sources/desktop/gtk/gtk/svg/gtksvgtextdecorationprivate.h

Source group: `group-010616-70e41c79dc3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/svg/gtksvgserialize.c`
- **Purpose:** Core SVG serializer for `GtkSvg`; emits DOM-like SVG, optional animation snapshots (`AT_CURRENT_TIME`), and optional internal GPA/state metadata for testing/debugging.
- **Important symbols/config:** `gtk_svg_serialize_full()`, `gtk_svg_serialize()`, `gtk_svg_write_to_file()`, `GtkSvgSerializeFlags`, `BASE_INDENT`/`ATTR_INDENT`, `serialize_shape*`, `serialize_animation*`, `serialize_filter_*`, `serialize_color_stop`.
- **Dependencies:** Deeply tied to element/property/value/animation/filter subsystems (`gtksvgelement*`, `gtksvgproperty*`, `gtksvganimation*`, `gtksvgfilter*`, `gtksvgpaint*`, `gtksvgtimespec*`), plus `GString`, `GBytes`, `GskPath`, CSS node state.
- **Integration role:** Final export layer after parsing/style/compute; can serialize canonical DOM or computed runtime state, including embedded metadata/fonts and GPA extensions.
- **Risks:** Not lossless by design (normalization/default elision/reordering); GPA compat heuristics may diverge from original authoring intent; large inline font base64 can bloat output; stateful snapshot mode mutates/depends on current computed state.
- **Study notes:** Animation placement is normalized as children of owning shape; `EXCLUDE_ANIMATION` is required for still-frame outputs; `INCLUDE_STATE` adds non-standard `gpa:*` attributes.

## `sources/desktop/gtk/gtk/svg/gtksvgserializeprivate.h`
- **Purpose:** Private API contract for serialization entrypoint and behavior flags.
- **Important symbols/config:** `GtkSvgSerializeFlags` (`AT_CURRENT_TIME`, `EXCLUDE_ANIMATION`, `INCLUDE_STATE`, `EXPAND_GPA_ATTRS`, `NO_COMPAT`), `gtk_svg_serialize_full(...)`.
- **Dependencies:** `GtkSvg`, `SvgAnimation`, internal utils/types.
- **Integration role:** Shared control surface used by serializer callers/tests.
- **Risks:** Flag interactions are subtle (e.g., snapshot + animation inclusion can conflict visually).
- **Study notes:** Default mode intentionally includes GPA attrs + compat tweaks.

## `sources/desktop/gtk/gtk/svg/gtksvgstring.c`
- **Purpose:** `SvgValue` implementation for scalar string values.
- **Important symbols/config:** `SvgString`, `SVG_STRING_CLASS`, `svg_string_new`, `svg_string_new_take`, `svg_string_get`.
- **Dependencies:** `gtksvgvalueprivate.h`, GLib escaping (`g_markup_escape_text`).
- **Integration role:** Used by string-like SVG properties with print/equality/refcount semantics.
- **Risks:** Interpolation/accumulation are discrete (step behavior), not smooth.
- **Study notes:** Empty string uses immortal static singleton to reduce allocations.

## `sources/desktop/gtk/gtk/svg/gtksvgstringlist.c`
- **Purpose:** `SvgValue` for list-of-strings with configurable separator.
- **Important symbols/config:** `SvgStringList`, flexible-array allocation via `svg_string_list_size`, constructors/getters.
- **Dependencies:** Base `SvgValue`, GLib `GStrv`.
- **Integration role:** Represents multi-token properties (class-like/lists) with printable escaped output.
- **Risks:** Discrete interpolation only; ownership-sensitive `_new_take` expects caller-allocated `GStrv`.
- **Study notes:** Empty list also uses immortal singleton; equality checks both list content and separator.

## `sources/desktop/gtk/gtk/svg/gtksvgstringlistprivate.h`
- **Purpose:** Private declarations for string-list value helpers.
- **Important symbols/config:** `svg_string_list_new/_take`, `svg_string_list_get_length/get`.
- **Dependencies:** `SvgValue`.
- **Integration role:** Consumption API for parsers/property handlers.
- **Risks:** Callers must respect type/position preconditions.
- **Study notes:** Minimal accessor-style header.

## `sources/desktop/gtk/gtk/svg/gtksvgstringprivate.h`
- **Purpose:** Private declarations for scalar string value helpers.
- **Important symbols/config:** `svg_string_new/_take/get`.
- **Dependencies:** `SvgValue`.
- **Integration role:** Used where properties map to escaped textual payloads.
- **Risks:** `_new_take` transfers ownership; misuse can double-free.
- **Study notes:** Thin factory/getter interface.

## `sources/desktop/gtk/gtk/svg/gtksvgstringutils.c`
- **Purpose:** Shared string formatting/escaping/indent/base64 helpers for SVG emission.
- **Important symbols/config:** `string_append_double/point/base64/escaped/strv`, `string_indent`.
- **Dependencies:** GLib string/base64 APIs, Graphene points.
- **Integration role:** Common serialization utility layer used heavily by `gtksvgserialize.c` and value printers.
- **Risks:** Large base64 appends can grow memory sharply; indentation inserts newlines conditionally, affecting exact textual diffs.
- **Study notes:** Base64 sizing logic explicitly guards overflow and follows GLib encode-step contract.

## `sources/desktop/gtk/gtk/svg/gtksvgstringutilsprivate.h`
- **Purpose:** Private declarations for serialization string utilities.
- **Important symbols/config:** Function prototypes for number/point/base64/escape/indent.
- **Dependencies:** `glib.h`, `graphene.h`.
- **Integration role:** Shared helper API boundary.
- **Risks:** None beyond misuse by callers.
- **Study notes:** Keeps formatting logic centralized across modules.

## `sources/desktop/gtk/gtk/svg/gtksvgtextdecoration.c`
- **Purpose:** `SvgValue` implementation/parser for text-decoration bitflags.
- **Important symbols/config:** `TextDecoration` mapping table, `svg_text_decoration_parse`, resolve hook that merges parent decoration.
- **Dependencies:** CSS parser internals, element/value internals.
- **Integration role:** Handles inheritance/printing of text decoration in computed style pipeline.
- **Risks:** Parsing accepts repeated tokens without dedup impact; discrete interpolation only; relies on parent context correctness.
- **Study notes:** `resolve` OR-merges with parent when parent is non-none, matching additive decoration behavior.

## `sources/desktop/gtk/gtk/svg/gtksvgtextdecorationprivate.h`
- **Purpose:** Private API for text-decoration value construction/parsing/access.
- **Important symbols/config:** `svg_text_decoration_new/parse/get`.
- **Dependencies:** CSS parser, SVG enum/type headers.
- **Integration role:** Hook point for property parser tables.
- **Risks:** None intrinsic.
- **Study notes:** Small focused interface.

## `sources/desktop/gtk/gtk/svg/gtksvgtimespec.c`
- **Purpose:** Time-spec and timeline engine for SVG/GPA animation scheduling and dependency propagation.
- **Important symbols/config:** `TimeSpec` lifecycle/equality/parse/update/print; `Timeline` interning and event/state/load/pause propagation; `find_first_time`.
- **Dependencies:** Parser/utils, animation subsystem (`svg_animation_update_for_spec`), GPA state helpers.
- **Integration role:** Core temporal graph: converts declarative begin/end specs into resolved times and triggers animation interval updates.
- **Risks:** Complex dependency updates can be fragile; deprecated `gpa:states()` still parsed with warning; negative offsets/state transitions and `INDEFINITE` handling are edge-heavy.
- **Study notes:** Time specs are interned/deduplicated in timeline; updates ripple through attached animations via back-references.

## `sources/desktop/gtk/gtk/svg/gtksvgtimespecprivate.h`
- **Purpose:** Private type and API declarations for time specs/timeline.
- **Important symbols/config:** `TimeSpecType`, `EventType`, `TimeSpecSide`, `struct _TimeSpec`, `struct _Timeline`, parse/update/query functions.
- **Dependencies:** SVG internal types, GPA header, CSS parser.
- **Integration role:** Shared contract for parser/animation/scheduler modules.
- **Risks:** Exposes mutable structs; caller discipline required.
- **Study notes:** Encodes both unresolved spec metadata and resolved absolute `time`.

## `sources/desktop/gtk/gtk/svg/gtksvgtransform.c`
- **Purpose:** `SvgValue` implementation for 2D/3D transform lists: parse, print, compare, interpolate, accumulate, and convert to `GskTransform`.
- **Important symbols/config:** `PrimitiveTransform`, `SvgTransform`, many `svg_transform_new_*` ctors, `svg_transform_parse[_css]`, `svg_transform_interpolate`, `svg_transform_accumulate`, `svg_transform_get_gsk`.
- **Dependencies:** CSS parser tokens, units/numbers/util math, Graphene matrices, GSK transform ops.
- **Integration role:** Backbone for transform property handling and transform animations.
- **Risks:** Mixed-type interpolation collapses remainder into matrix (can lose semantic structure); some distance paths warn/fallback to `1`; `scale/translate` parse defaults treat missing second arg via `if (values[1])` which conflates explicit `0`.
- **Study notes:** Supports extended transform grammar (3D, perspective, matrix3d), beyond classic SVG subset.

## `sources/desktop/gtk/gtk/svg/gtksvgtransformprivate.h`
- **Purpose:** Private declarations for transform constructors/parsers/accessors and parser helper callbacks.
- **Important symbols/config:** ctor API, `primitive_transform_parse`, `svg_primitive_transform_print`, `svg_transform_get_type/get_primitive/get_length`.
- **Dependencies:** CSS parser, unit/type/enums, GSK.
- **Integration role:** Used by property parsing, animation serialization, and compute pipeline.
- **Risks:** Caller must enforce expected primitive constraints for `svg_primitive_transform_print`.
- **Study notes:** `ParserNumber` + callback parsers are shared building blocks for function argument parsing.

## `sources/desktop/gtk/gtk/svg/gtksvgtypesprivate.h`
- **Purpose:** Central internal type forward declarations plus major enums/constants for SVG engine.
- **Important symbols/config:** `SvgElementType`, `SvgProperty` ranges (`FIRST_*`, `LAST_*`, counts), `SvgFilterType`, `INDEFINITE`, `REPEAT_FOREVER`.
- **Dependencies:** Core-wide include anchor.
- **Integration role:** Shared vocabulary across parser, renderer, serializer, animation, filters.
- **Risks:** Enum ordering/range macros are ABI-sensitive internally; many loops depend on contiguous ranges.
- **Study notes:** Property enum includes shape, stop, and filter domains in one linear space.

## `sources/desktop/gtk/gtk/svg/gtksvgunit.c`
- **Purpose:** Unit metadata table and lookup helpers.
- **Important symbols/config:** `units_data[]`, `svg_units_get_length`, `svg_unit_name`, `svg_unit_dimension`.
- **Dependencies:** `gtksvgunitprivate.h`, GLib.
- **Integration role:** Used by numeric/time/angle parsers and serializers.
- **Risks:** Table-index coupling to enum order must remain exact.
- **Study notes:** Distinguishes number/length/time/angle dimensions; `%` is treated as number dimension.

## `sources/desktop/gtk/gtk/svg/gtksvgunitprivate.h`
- **Purpose:** Internal unit and dimension enums plus lookup prototypes.
- **Important symbols/config:** `SvgUnit`, `SvgDimension`.
- **Dependencies:** None heavy; foundational header.
- **Integration role:** Shared by parsers/value types needing dimensional semantics.
- **Risks:** Enum changes ripple widely.
- **Study notes:** Includes viewport-relative and font-relative length units.

## `sources/desktop/gtk/gtk/svg/gtksvgutils.c`
- **Purpose:** Generic parsing/math/helpers for SVG subsystem.
- **Important symbols/config:** `parse_strv`, `parser_new_for_string`, numeric/duration/enum parsers, list parser, `skip_whitespace_and_optional_comma`, `path_in_stroke`, time formatting helpers.
- **Dependencies:** GTK CSS parser, number parser, GSK path/stroke.
- **Integration role:** Utility substrate reused by transform/timespec/property parsers and debug logging.
- **Risks:** `path_in_stroke` marked “FIXME: not quite right”; permissive/strict parser boundaries can affect compatibility.
- **Study notes:** `parser_parse_list` uses semicolon-block handling to validate item lists robustly.

## `sources/desktop/gtk/gtk/svg/gtksvgutilsprivate.h`
- **Purpose:** Private utility declarations + inline math/color helpers and debug macros.
- **Important symbols/config:** state bit macros (`BIT`, `ALL_STATES`), interpolation/accumulation helpers, `dbg_print`, parser/format/path utility prototypes.
- **Dependencies:** Graphene, GDK color internals, GSK path/stroke, CSS parser.
- **Integration role:** Cross-cutting header used in computation, animation, parsing, rendering.
- **Risks:** Inline helpers assume valid color-state compatibility; debug macro relies on env var string matching.
- **Study notes:** Contains performance-friendly inline primitives (`lerp`, `_sincos`, `lcm/gcd`).

## `sources/desktop/gtk/gtk/svg/gtksvgvalue.c`
- **Purpose:** Base polymorphic value system (allocation, refcounting, equality, interpolate/accumulate/resolve dispatch).
- **Important symbols/config:** `SvgValueClass` vtable usage, immortal refcount (`0`), boxed type registration, default behaviors.
- **Dependencies:** GLib/GObject and internal value header.
- **Integration role:** Fundamental runtime type for all parsed/computed SVG property values.
- **Risks:** Class mismatch falls back with warnings/guards; immortals require strict static-storage discipline.
- **Study notes:** Interpolation semantics are delegated per value class; common fast paths for `t==0/1` and pointer equality.

## `sources/desktop/gtk/gtk/svg/gtksvgvalueprivate.h`
- **Purpose:** Core internal definitions for `SvgValue`, `SvgValueClass`, and `SvgComputeContext`.
- **Important symbols/config:** compute context fields (`viewport`, `current_time`, `colors`, `interpolation`), vtable callbacks (`free/equal/interpolate/accumulate/print/distance/resolve`).
- **Dependencies:** `gtksvgprivate.h`, GLib object.
- **Integration role:** Internal “object model” contract implemented by all value types.
- **Risks:** Mis-implemented class methods can break ref/lifetime or animation math globally.
- **Study notes:** `parent` in compute context can differ from DOM parent (`<use>` handling).

## `sources/desktop/gtk/gtk/svg/gtksvgviewbox.c`
- **Purpose:** `SvgValue` for `viewBox` rectangle, including unset sentinel behavior.
- **Important symbols/config:** `SvgViewBox`, `svg_view_box_new[_unset]`, parse/get/print/equal/interpolate.
- **Dependencies:** Graphene rect operations, value/string utils.
- **Integration role:** Encodes viewBox property in parser/computed style/serialization flow.
- **Risks:** `svg_view_box_accumulate` returns `NULL` (unsupported); callers must not rely on additive animation for viewBox without guards.
- **Study notes:** Interpolation is geometric unless either side is unset, then discrete switch at `t=0.5`.

## `sources/desktop/gtk/gtk/svg/gtksvgviewboxprivate.h`
- **Purpose:** Private API for viewBox value object.
- **Important symbols/config:** parse/new/get declarations.
- **Dependencies:** CSS parser, value/enums, Graphene.
- **Integration role:** Used by property parser/compute code.
- **Risks:** Getter expects correct value class.
- **Study notes:** Minimal accessor interface.

## `sources/desktop/gtk/gtk/svg/meson.build`
- **Purpose:** Build manifest for GTK SVG static sublibrary.
- **Important symbols/config:** `gtk_svg_public_sources`, deps (`glib/gobject/gio/cairo/pango/gsk/libm`), `gnome.mkenums`, `static_library('gtk_svg', unity=on, unity_size=1000)`, `libgtk_svg_dep`.
- **Dependencies:** Meson, GNOME enum generator, GTK/GDK/GSK include dirs.
- **Integration role:** Registers all analyzed modules in one compilation unit set and exposes dependency object for internal consumers.
- **Risks:** Unity builds can hide/include-order issues and make incremental debugging harder; source list maintenance is manual.
- **Study notes:** Library is static/internal-facing here; public installed header surface is narrow (`gtksvg.h`).

