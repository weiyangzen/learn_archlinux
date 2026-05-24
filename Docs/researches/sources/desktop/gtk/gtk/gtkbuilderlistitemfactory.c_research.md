# Research: sources/desktop/gtk/gtk/gtkbuilderlistitemfactory.c

Source group: `group-010510-a199fa2f90c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkbuilder.c`
- Purpose: Core `GtkBuilder` runtime implementation: object lifetime, XML/resource/string loading entrypoints, object construction, property/value conversion, deferred references, signal hookup, and binding creation.
- Important symbols/configuration: `GtkBuilderPrivate` (`objects`, `delayed_properties`, `signals`, `bindings`, `filename`, `resource_prefix`, `template_type`, `scope`, `current_object`); GObject props `translation-domain`, `current-object`, `scope`; `_gtk_builder_construct()`, `_gtk_builder_apply_properties()`, `_gtk_builder_finish()`, `gtk_builder_value_from_string[_type]()`, `gtk_builder_create_closure()`.
- Dependencies: GLib/GObject (`GValue`, `GParamSpec`, `GError`, `GHashTable`), GIO (`GFile`, resources), GDK/Pango/GSK parsers for typed property conversion, `GtkBuildable`, `GtkBuilderScope`, internal parser helpers from `gtkbuilderprivate.h`.
- Integration role: Execution backend used by parser (`_gtk_builder_parser_parse_buffer`) and public API (`gtk_builder_add_from_*`, `gtk_builder_new_from_*`); central object pool for cross-reference resolution and callback binding.
- Risks: Untrusted UI input is explicitly unsafe; delayed property resolution can fail late; signal closure lookup depends on scope/module symbols; path/resource resolution differs by load source; type mismatch/object-id collisions produce runtime parse failures.
- Study notes: Parsing pipeline is “parse -> construct/apply -> delayed props -> expression/binding creation -> signal connection”; construct-only handling is split intentionally; template recursion guard (`template_type`) prevents infinite self-instantiation.

## `sources/desktop/gtk/gtk/gtkbuilder.h`
- Purpose: Public API contract for `GtkBuilder`, including constructors, source-loading APIs, object lookup, scope/current object control, value parsing helpers, and error domain/types.
- Important symbols/configuration: `GtkBuilderError` enum (invalid tag/value/id/function/etc.), `GTK_BUILDER_ERROR`, constructors and `add_*`/`add_objects_*` variants, `gtk_builder_set_scope()`, `gtk_builder_create_closure()`, template extension API.
- Dependencies: Public GTK headers (`gtkbuilderscope.h`, `gtkwidget.h`), GObject typing macros, availability annotations.
- Integration role: Stable ABI surface consumed by applications/language bindings; maps directly to behavior implemented in `gtkbuilder.c`.
- Risks: API encourages fail-fast for malformed UI; several methods return borrowed refs (`get_object`, translation domain getters), so misuse can cause lifetime bugs in callers.
- Study notes: Error taxonomy here is key for understanding parser/runtime failure modes across the rest of the builder stack.

## `sources/desktop/gtk/gtk/gtkbuilderlistitemfactory.c`
- Purpose: `GtkListItemFactory` implementation that instantiates list item UIs from builder templates (bytes/resource), including optional scope-based callback/type resolution.
- Important symbols/configuration: `GtkBuilderListItemFactory` fields (`scope`, `bytes`, `data`, `resource`); properties `bytes`, `resource`, `scope` (construct-only); `gtk_builder_list_item_factory_setup()` drives per-item template extension via `gtk_builder_extend_with_template()`.
- Dependencies: `GtkBuilder`, list item factory internals, precompile helpers (`_gtk_buildable_parser_is_precompiled`, `_gtk_buildable_parser_precompile`), resource loader.
- Integration role: Bridges model-view list widgets and builder XML templates; injects current list item as `current-object` for expression/signal context.
- Risks: Template compile/load errors are treated as critical programming errors; data can only be set once; large/complex templates may impact setup-time performance.
- Study notes: Precompilation fallback behavior is important: failure to precompile logs warning and continues with raw XML bytes.

## `sources/desktop/gtk/gtk/gtkbuilderlistitemfactory.h`
- Purpose: Public header for the list-item factory variant built on `GtkBuilder`.
- Important symbols/configuration: Type macros, constructors `new_from_bytes`/`new_from_resource`, getters for `bytes`, `resource`, `scope`.
- Dependencies: `gtklistitemfactory.h`, `GtkBuilderScope`.
- Integration role: Application-facing entrypoint to use declarative builder templates for list item creation.
- Risks: API exposes borrowed data pointers; caller must ensure scope/callback availability matches template needs.
- Study notes: Minimal surface area; behavior details are almost entirely in `.c`.

## `sources/desktop/gtk/gtk/gtkbuilderparser.c`
- Purpose: Stateful XML parser orchestrating GtkBuilder document parsing, object graph staging, expression AST capture, custom tag subparsers, finalization order, and requested-object filtering.
- Important symbols/configuration: `ParserData`, `GtkBuildableParseContext`, parser callbacks (`start_element`, `end_element`, `text`), tag parsers (`parse_object`, `parse_property`, `parse_signal`, `parse_binding`, expression parsers), `expression_info_construct()`, `_gtk_builder_parser_parse_buffer()`.
- Dependencies: GMarkup, `GtkBuildable` custom parser hooks (`custom_tag_start/end`, `custom_finished`, `parser_finished`), builder internals for construct/apply/finish, menu parser hooks, version checks (`gtk_check_version`).
- Integration role: Primary frontend parser feeding `gtkbuilder.c` runtime; coordinates parse-time metadata with post-parse actions (lookup failure propagation, delayed binding/signal hookup).
- Risks: Complex stack/state transitions (subparser nesting, requested-object depth tracking) are bug-prone; duplicate IDs and invalid nesting hard-fail parsing; partial parse failures may leave allocated transient state until cleanup.
- Study notes: Key design is two-phase: collect/validate during parse, then resolve cross-links and invoke finalizers; expression tree building defers actual `GtkExpression` construction until needed.

## `sources/desktop/gtk/gtk/gtkbuilderprecompile.c`
- Purpose: Converts builder XML into compact binary “GBU\0” precompiled form and replays it as parser callbacks for faster load paths.
- Important symbols/configuration: record model (`RecordDataElement`, `RecordDataText`, deduplicated `RecordDataString`), varint codec (`marshal_uint32`/`demarshal_uint32`), format marker `GBU\0`, replay engine (`_gtk_buildable_parser_replay_precompiled`).
- Dependencies: GMarkup (record phase), GLib containers/strings/chunks, `GtkBuildableParseContext` callback plumbing.
- Integration role: Optional acceleration layer used transparently by parser context (`gtk_buildable_parse_context_parse`); leveraged by list-item factory precompile path.
- Risks: Custom binary format must stay in strict sync with replay logic; malformed precompiled blobs can assert/parse-fail; whitespace preservation heuristics are tag-name-based and may miss edge cases for custom content.
- Study notes: String table frequency sorting plus shared offsets is the key space optimization; text nodes optionally store explicit length when source wasn’t NUL-terminated.

## `sources/desktop/gtk/gtk/gtkbuilderprivate.h`
- Purpose: Internal shared contract for GtkBuilder/parser implementation data structures and private helper APIs.
- Important symbols/configuration: Tag enums (`TAG_*`), parse-time structs (`ObjectInfo`, `ChildInfo`, `PropertyInfo`, `ExpressionInfo`, `SignalInfo`, binding structs, `ParserData`, `SubParser`), internal function declarations for parse/construct/value conversion/error helpers.
- Dependencies: Internal GTK headers (`gtkbuildable.h`, `gtkexpression.h`) and public builder header.
- Integration role: Glue layer tying `gtkbuilder.c`, `gtkbuilderparser.c`, `gtkbuilderprecompile.c`, menu parser, and scope integration into one coherent internal subsystem.
- Risks: Tight coupling across C files; struct layout/API changes can silently break multiple modules; many ownership boundaries are implicit and require careful discipline.
- Study notes: This header is the best map of parse pipeline state objects and ownership responsibilities.

## `sources/desktop/gtk/gtk/gtkbuilderscope.c`
- Purpose: Implements `GtkBuilderScope` interface and default C-language scope (`GtkBuilderCScope`) for type and callback resolution used by builder signals, closures, and `type-func`.
- Important symbols/configuration: Interface vfuncs `get_type_from_name`, `get_type_from_function`, `create_closure`; `GtkBuilderCScopePrivate` (`module`, `callbacks`); `type_name_mangle()` lazy `_get_type` symbol lookup; callback symbol registry APIs.
- Dependencies: GObject interfaces, GModule dynamic symbol lookup, builder APIs for current object and closure flags.
- Integration role: Pluggable name-resolution backend for `GtkBuilder`; default scope underpins callback wiring and type discovery when parsing UI files.
- Risks: Platform dependence on GModule for implicit symbol lookup; symbol visibility/export requirements can cause runtime callback resolution failures; mangle heuristics may not find atypical type symbols.
- Study notes: Explicit callback registration (`add_callback_symbol`) is the robust path; fallback global symbol scanning is convenience with portability/debug tradeoffs.

