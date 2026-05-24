# Research: sources/desktop/gtk/gtk/gtkcssshorthandpropertyprivate.h

Source group: `group-010519-ccb039d37538`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/gtkcssshadowvalue.c`
- **Purpose:** Implements `GtkCssValue` handling for CSS shadow-like values (`box-shadow`, `text-shadow`, filter drop-shadow), including parse/compute/resolve/transition/print and snapshot rendering helpers.
- **Important symbols/configuration:** `ShadowValue`, `_GtkCssValue` (`n_shadows`, `is_filter`), `MAX_SHADOWS=64`, `gtk_css_shadow_value_parse[_filter]()`, `gtk_css_shadow_value_snapshot_outset/inset()`, `gtk_css_shadow_value_get_extents()`, `gtk_css_shadow_value_push/pop_snapshot()`.
- **Dependencies:** GTK CSS value system (`gtk_css_value_*`, number/color parsers), snapshot/GSK APIs (`gtk_snapshot_add_*shadow`, `gtk_snapshot_push_shadows`), blur math (`gsk_cairo_blur_compute_pixels`), color internals (`GdkColor`, RGBA helpers).
- **Integration role:** Core value type used by style properties like `box-shadow`, `text-shadow`, `icon-shadow`, and shadow-like filter paths; feeds both layout extents and render graph generation.
- **Risks:** Heavy stack allocations via `g_alloca/g_newa` scale with `n_shadows`; filter/non-filter radius semantics (`is_filter` toggles std-dev vs blur radius) are subtle and easy to misuse; transition fails when `inset` mismatches; no bounds check in getters (caller must ensure valid index).
- **Study notes:** Track the three phases separately: parse-time defaults (`currentColor`, zero radius/spread), compute/resolve (`currentColor` resolution), render-time conversion (`radius *= 2` for filter paths).

## FILE: `sources/desktop/gtk/gtk/gtkcssshadowvalueprivate.h`
- **Purpose:** Private API surface for shadow value creation, parsing, rendering, and querying.
- **Important symbols/configuration:** Constructors (`_new_none`, `_new_filter`), parsers (`_parse`, `_parse_filter`), drawing APIs (`snapshot_outset/inset`, push/pop), introspection (`is_clear`, `is_none`, `get_n_shadows`, `get_offset/color/radius`).
- **Dependencies:** `GtkCssParser`, `GtkSnapshot`, `GskRoundedRect`, `GdkColor`, internal CSS value types.
- **Integration role:** Contract consumed by style parsing/computation/rendering layers that need shadow behavior without exposing internals publicly.
- **Risks:** Private header coupling; call sites must respect ownership and color lifecycle conventions.

## FILE: `sources/desktop/gtk/gtk/gtkcssshorthandproperty.c`
- **Purpose:** Base class for shorthand CSS properties; handles common keyword parsing and packing parsed longhand values into array values.
- **Important symbols/configuration:** `GtkCssShorthandProperty` GObject, construct-only `subproperties`, `gtk_css_shorthand_property_parse_value()`, accessors for subproperty count/id/index.
- **Dependencies:** GObject property system, style property registry (`_gtk_style_property_lookup`), value wrappers (`initial/inherit/unset`, array value).
- **Integration role:** Shared parsing front-end used by shorthand implementations in `gtkcssshorthandpropertyimpl.c`.
- **Risks:** Relies on parse callback to fill valid slots; missing slots are force-filled with `initial`, which may hide parser omissions.

## FILE: `sources/desktop/gtk/gtk/gtkcssshorthandpropertyimpl.c`
- **Purpose:** Concrete parsing implementations and registration for all shorthand properties (`margin`, `border`, `background`, `font`, `transition`, etc.).
- **Important symbols/configuration:** Many `parse_*` functions, `value_is_done_parsing()`, `gtk_css_shorthand_property_register()`, `_gtk_css_shorthand_property_init_properties()`, dynamic `"all"` subproperty expansion.
- **Dependencies:** Nearly all CSS value/parser modules (number, color, image, repeat, border, ease, string/ident), style-property initial-value lookup for defaults.
- **Integration role:** Central shorthand grammar layer that maps compact CSS syntax into ordered longhand arrays consumed by lookup/compute.
- **Risks:** Ambiguous token-order grammars (font/background/animation/transition) are order-sensitive and fragile; manual “pretend we didn’t notice junk” behavior defers some errors and can complicate debugging.
- **Study notes:** Read by shorthand family: simple 1–4 replication (`margin/padding`) vs multi-layer (`background/transition/animation`) vs combinatorial flags (`font-variant`).

## FILE: `sources/desktop/gtk/gtk/gtkcssshorthandpropertyprivate.h`
- **Purpose:** Private type declaration for shorthand style properties and parse callback ABI.
- **Important symbols/configuration:** `GtkCssShorthandProperty` struct (`subproperties`, `id`, `parse`), parse function typedef, init/accessor declarations.
- **Dependencies:** `GtkStyleProperty`, `GtkCssStyleProperty`, parser/tokenizer internals.
- **Integration role:** Shared internal header bridging shorthand class implementation and consumers.
- **Risks:** Internal ABI must stay synchronized with parser implementation and property registration order.

## FILE: `sources/desktop/gtk/gtk/gtkcssstaticstyle.c`
- **Purpose:** Builds immutable computed styles (`GtkCssStaticStyle`) from lookup results; computes per-property values, caches sections/original values, resolves used values, and sets up initial-value groups.
- **Important symbols/configuration:** `DEFINE_VALUES` macro family, group masks (`core/background/...`), `verify_style_groups()`, `verify_used_map()`, `gtk_css_static_style_new_compute()`, `gtk_css_lookup_resolve()`, `gtk_css_static_style_compute_value()`.
- **Dependencies:** CSS lookup/provider pipeline, style-property registry and initial values, shorthand cache in compute context, bitmask utilities, CSS variable set resolution.
- **Integration role:** Main cascade/compute engine stage between selector matching (`GtkCssLookup`) and runtime style consumption (`GtkCssStyle`).
- **Risks:** Very order-dependent property switch mapping and static assertions; mistakes can silently misroute values. Variable/original-value retention increases memory if many properties store source references.
- **Study notes:** Key split is “computed” vs “used”: static style computes declared/inherited/initial first, then `gtk_css_style_resolve_used_values()` handles `currentColor`-dependent resolution.

## FILE: `sources/desktop/gtk/gtk/gtkcssstaticstyleprivate.h`
- **Purpose:** Private declaration of `GtkCssStaticStyle`, including source-section/original-value storage and style-change metadata.
- **Important symbols/configuration:** struct fields `sections`, `original_values`, `change`; constructors/getters for default and computed static styles.
- **Dependencies:** `GtkCssStyle` base and `GtkCountingBloomFilter`.
- **Integration role:** Internal type boundary for computed static style instances used across style lookup/rendering pipeline.
- **Risks:** Consumers must treat `sections/original_values` as optional sparse arrays.

## FILE: `sources/desktop/gtk/gtk/gtkcssstringvalue.c`
- **Purpose:** Implements CSS value types for quoted strings and identifiers.
- **Important symbols/configuration:** Two value classes (`GTK_CSS_VALUE_STRING`, `GTK_CSS_VALUE_IDENT`), constructors/parse/getters, custom print serializers (`gtk_css_print_string`, identifier escaping).
- **Dependencies:** Base CSS value machinery, tokenizer/parser ident/string consumers, serializer helper.
- **Integration role:** Used by many properties (font families, animation names, generic idents) as atomic, computed, non-animatable values.
- **Risks:** `transition` always returns `NULL` (no interpolation). Ident printer manually escapes selected chars; behavior must stay aligned with tokenizer/parser expectations.
- **Study notes:** `NULL` string prints as CSS `none` for string class, which is a semantic special case to remember.

## FILE: `sources/desktop/gtk/gtk/gtkcssstringvalueprivate.h`
- **Purpose:** Private API declarations for string/ident value creation, parsing, and access.
- **Important symbols/configuration:** `_gtk_css_ident_value_*`, `_gtk_css_string_value_*` function families.
- **Dependencies:** CSS parser/tokenizer private headers and `GtkCssValue`.
- **Integration role:** Shared declarations for parsers and style-property implementations needing string/ident values.
- **Risks:** Type expectations are strict (`_get` asserts value class).

## FILE: `sources/desktop/gtk/gtk/gtkcssstyle.c`
- **Purpose:** Abstract base style object implementation: value accessors, serialization, Pango conversion helpers, used-value resolution, and refcounted grouped value-storage helpers.
- **Important symbols/configuration:** `gtk_css_style_get_[used/computed]_value()`, `gtk_css_style_print()/to_string()`, font/attribute builders, `gtk_css_values_new/ref/unref/copy`, `gtk_css_style_resolve_used_values()`.
- **Dependencies:** Pango, CSS value modules (color/number/array/shadow/font features/variations), custom property pool/variable set internals.
- **Integration role:** Runtime API surface for render/layout/text systems to consume computed/used CSS state.
- **Risks:** Large switch-based property routing must match enums exactly; any missing/incorrect mapping is high-impact. Used-value resolution depends on `currentColor` containment correctness.
- **Study notes:** `used` values are only materialized for properties that can depend on `currentColor`; everything else uses computed values directly.

## FILE: `sources/desktop/gtk/gtk/gtkcssstylechange.c`
- **Purpose:** Computes and exposes property/affect deltas between two `GtkCssStyle` instances.
- **Important symbols/configuration:** `GtkCssStyleChange`, `compute_change()`, bitmask/affects aggregation, query helpers (`has_change`, `affects`, `changes_property`), diff printer.
- **Dependencies:** Group-level `*_compute_changes_and_affects()` functions from static-style macro generation, bitmask utilities, style-property registry for printing.
- **Integration role:** Change detection layer driving invalidation/repaint/reflow decisions.
- **Risks:** Logic is highly conditional on shared value-struct pointers plus `currentColor` propagation; subtle condition bugs can miss invalidations.
- **Study notes:** Notable anomaly: there is no explicit `text_decoration` group diff call; a condition in the `font_variant` block checks `text_decoration_color`, suggesting potential copy/paste defect worth auditing.

## FILE: `sources/desktop/gtk/gtk/gtkcssstylechangeprivate.h`
- **Purpose:** Private struct/API definition for style-change tracking object.
- **Important symbols/configuration:** Struct fields `old_style`, `new_style`, `affects`, `changes`; init/finish/getters/query/print declarations.
- **Dependencies:** `GtkCssStyle`, `GtkBitmask`, `GtkCssAffects`.
- **Integration role:** Internal contract between style recomputation and invalidation consumers.
- **Risks:** Lifetime discipline required (`init` refs styles, `finish` must always run).

## FILE: `sources/desktop/gtk/gtk/gtkcssstyleprivate.h`
- **Purpose:** Core private schema for style storage: grouped value structs, base `GtkCssStyle` layout, and internal APIs for value access, used-value resolution, and change computation.
- **Important symbols/configuration:** `GtkCssValuesType` enum, all grouped structs (`Core/Background/.../Used`), `GtkCssStyle` fields, per-group change function prototypes, value-container refcount API.
- **Dependencies:** GObject, bitmask, CSS value and variable-set internals.
- **Integration role:** Central internal ABI tying parser/compute/change/render layers together via stable property-group memory layout.
- **Risks:** Any enum/layout/order drift breaks assumptions in switch tables and macro-generated code across files.
- **Study notes:** `GtkCssUsedValues` is intentionally smaller and only stores properties that need post-compute resolution.

## FILE: `sources/desktop/gtk/gtk/gtkcssstyleproperty.c`
- **Purpose:** Implements non-shorthand style property class: registration, metadata (`inherit`, `animated`, `affects`, `initial`), and generic keyword parsing (`initial/inherit/unset`) before delegating to property-specific parser.
- **Important symbols/configuration:** Global property registry (`style_properties` array), lookup helpers by id/count, metadata getters (`_is_inherit`, `_is_animated`, `_get_affects`, `_get_initial_value`).
- **Dependencies:** GObject property system, style-property bootstrap (`_gtk_style_property_init_properties()`), generic value wrappers.
- **Integration role:** Canonical property registry and metadata provider used throughout cascade, parsing, computation, and invalidation.
- **Risks:** `get_property` handler sets `PROP_ID` via `g_value_set_boolean` though spec is `uint`; likely bug/typo with introspection impact.
- **Study notes:** Property IDs are append-order based at construction time, so initialization order is semantically significant across the style engine.

