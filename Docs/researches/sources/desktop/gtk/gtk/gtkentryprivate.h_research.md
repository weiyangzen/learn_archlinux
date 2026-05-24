# Research: sources/desktop/gtk/gtk/gtkentryprivate.h

Source group: `group-010523-23982c799493`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/gtkentry.c`
- Purpose: Core `GtkEntry` implementation; wraps an internal `GtkText` widget and layers entry-specific behavior (single-line UX, icons, progress, completion, menus, accessibility, buildable parsing).
- Important symbols/configuration: `GtkEntryPrivate`, `EntryIconInfo`, `MAX_ICONS=2`, property table (`PROP_*` incl. deprecated completion and new `menu-entry-icon-*-text`), signals `activate`/`icon-press`/`icon-release`, actions `misc.menu_entry_icon_primary|secondary`.
- Dependencies: Heavy use of GTK internals (`gtktextprivate.h`, editable delegate, gestures/controllers, drag-and-drop, accessibility private APIs, joined menu, progress bar, emoji chooser/completion).
- Integration role: Acts as public text-entry widget while delegating most text semantics to `GtkText`; bridges properties/signals between GObject API, editable interface, accessibility state, context menus, and icon interactions.
- Risks: Complex state fan-out (delegate properties + entry-local props) can desync if notify forwarding changes; icon/menu behavior depends on sensitivity/activatable flags and RTL reordering; deprecated `GtkEntryCompletion` paths still active; nullable `extra-menu` path calls `g_object_ref(model)` (critical warning risk if `NULL` is passed despite nullable API contract).
- Study notes: Key pattern is “delegate then augment”; trace behavior through `set/get_property`, `update_extra_menu()`, and icon construction/gestures; RTL and accessibility updates are first-class concerns.

## FILE: `sources/desktop/gtk/gtk/gtkentry.h`
- Purpose: Public API surface for `GtkEntry`.
- Important symbols/configuration: `GtkEntryIconPosition`, `GtkEntryClass::activate`, constructors, buffer/visibility/overwrite/max-length/progress/icon APIs, accessibility helpers (`extra-menu`, menu icon text), deprecation markers for completion.
- Dependencies: `GtkEditable`, `GtkEntryBuffer`, `GtkImage`, `GtkIMContext`, deprecated `GtkEntryCompletion`.
- Integration role: Stable ABI contract consumed by GTK apps/language bindings; maps to implementation in `gtkentry.c`.
- Risks: Large API with mixed legacy/new features; deprecated completion APIs remain exposed and can prolong migration debt.
- Study notes: Availability macros (`GDK_AVAILABLE_IN_*`) communicate version gating and are important for cross-version consumers.

## FILE: `sources/desktop/gtk/gtk/gtkentrybuffer.c`
- Purpose: Implements `GtkEntryBuffer`, the text storage object behind entries; supports sharing one buffer across multiple widgets.
- Important symbols/configuration: private storage fields (`normal_text_*`), `MIN_SIZE`, `max_length`, signals `inserted-text`/`deleted-text`, virtual methods (`get_text/get_length/insert_text/delete_text`), secure-ish wipe helper `trash_area()`.
- Dependencies: GLib/GObject UTF-8 utilities and signal machinery; GTK marshallers.
- Integration role: Central text model for `GtkEntry`; enforces char-count semantics, max-length clamping, emits mutation signals used by view widgets.
- Risks: UTF-8 char/byte conversions must stay consistent; subclassers overriding virtuals/signals can break invariants; sensitive data wiping is best-effort (copies still occur during realloc/memmove lifecycle).
- Study notes: Deletion is signal-driven (`delete_text` emits, default handler mutates on `deleted-text`); insertion clamps to max and byte capacity (`GTK_ENTRY_BUFFER_MAX_SIZE`).

## FILE: `sources/desktop/gtk/gtk/gtkentrybuffer.h`
- Purpose: Public type/class declaration for `GtkEntryBuffer`, including subclassing hooks.
- Important symbols/configuration: `GTK_ENTRY_BUFFER_MAX_SIZE`, class virtuals/signals, mutation APIs (`insert/delete/set_text`), explicit emit helpers for subclass implementations.
- Dependencies: `glib-object.h`, `gdk/gdk.h`.
- Integration role: Defines extension contract for custom buffers (e.g., secure storage, undo-aware buffers) while preserving `GtkEntry` interoperability.
- Risks: Subclasses must honor UTF-8 character indexing and emit expected signals; violations can corrupt cursor logic or UI sync in consumers.
- Study notes: Header clearly separates read APIs vs mutation + subclass emit hooks; good map for implementing custom buffer backends.

## FILE: `sources/desktop/gtk/gtk/gtkentryprivate.h`
- Purpose: Internal/private declarations for `GtkEntry` internals and deprecated `GtkEntryCompletion`.
- Important symbols/configuration: full private `GtkEntryCompletion` struct layout, internal helper prototypes (`_gtk_entry_completion_*`), entry internals (`gtk_entry_get_key_controller`, `gtk_entry_get_text_widget`, `gtk_entry_activate_icon`).
- Dependencies: deprecated tree model/view headers, event controllers, `gtktextprivate.h`.
- Integration role: Bridges `gtkentry.c` with completion internals and private text-controller access not exposed publicly.
- Risks: Tight coupling to deprecated completion internals increases maintenance burden; private struct shape changes are high-risk across internal modules.
- Study notes: Useful for understanding why `gtkentry.c` still carries completion resize/popdown hooks despite public deprecation.

## FILE: `sources/desktop/gtk/gtk/gtkenumlist.c`
- Purpose: Implements `GtkEnumList` (`GListModel` over enum values) and item type `GtkEnumListItem`.
- Important symbols/configuration: construct-only `enum-type` property; list-model properties `item-type`/`n-items`; `GtkEnumListItem` properties `value/name/nick`; `gtk_enum_list_find()` lookup.
- Dependencies: GObject type system (`GEnumClass`), `GListModel` (GIO), general GTK object usage.
- Integration role: Adapts compile-time enum metadata to runtime list models for widgets like `GtkDropDown` and expression-based bindings.
- Risks: Per-instance caching of all enum values adds object overhead for large enums; `find()` is linear; enum class lifetime/ref handling should be reviewed for leaks in long-lived/high-churn use.
- Study notes: Clean example of “type metadata to model” pattern in GTK; good reference for lightweight model adapters.

## FILE: `sources/desktop/gtk/gtk/gtkenumlist.h`
- Purpose: Public API declarations for `GtkEnumList` and `GtkEnumListItem`.
- Important symbols/configuration: final type declarations, getters (`value/name/nick`), constructor `gtk_enum_list_new()`, enum-type getter, `find()`.
- Dependencies: GTK base types/enums, GObject macros.
- Integration role: Minimal, binding-friendly API for enum-backed list models introduced in 4.24.
- Risks: Consumers may assume `find()` always succeeds; must handle `GTK_INVALID_LIST_POSITION`.
- Study notes: Version gating (`GDK_AVAILABLE_IN_4_24`) is central for downstream compatibility checks.

## FILE: `sources/desktop/gtk/gtk/gtkenums.h`
- Purpose: Central public enum catalog for GTK (layout, input, accessibility, printing, constraints, etc.).
- Important symbols/configuration: many core enums (`GtkAlign`, `GtkInputPurpose`, `GtkInputHints`, `GtkAccessibleRole/Property/Relation`, etc.), availability/deprecation annotations, inline `gtk_ordering_from_cmpfunc()`.
- Dependencies: GLib object system and GDK version macro framework.
- Integration role: Foundational ABI surface used by properties, signals, builders, introspection, and utility models (including `GtkEnumList`).
- Risks: Enums are extended over time; downstream exhaustive `switch` statements can break behavior if unknown values aren’t handled defensively.
- Study notes: Treat this as a compatibility contract file; availability macros encode API timeline and migration pressure (new roles/hints/deprecations).

