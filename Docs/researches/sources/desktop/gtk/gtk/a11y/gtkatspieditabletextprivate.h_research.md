# Research: sources/desktop/gtk/gtk/a11y/gtkatspieditabletextprivate.h

Source group: `group-010565-3e89181e922a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/a11y/gtkaccesskitcontext.c`
- **Purpose:** Implements `GtkAccessKitContext` (`GtkATContext` backend) that translates GTK accessibility tree/state/text into AccessKit nodes and handles AccessKit actions.
- **Important symbols/config:** `GtkAccessKitContext` fields (`root`, `id`, text-layout caches), lifecycle hooks (`realize/unrealize`), update hooks (`state_change`, `bounds_change`, `update_text_contents`), role mapping (`gtk_accessible_role_to_accesskit_role`, `accesskit_role_for_context`), text node builders (`add_text_layout*`, `usv_offset_to_text_position`), action dispatcher (`gtk_accesskit_context_do_action`).
- **Dependencies:** GTK internals (`GtkAccessible`, `GtkTextView`/`GtkTextBuffer`/`GtkTextLine` internals), Pango layout APIs, AccessKit C API (`accesskit_node`, `accesskit_tree_update`), root coordinator (`GtkAccessKitRoot`).
- **Integration role:** Per-accessible node serializer for incremental/full tree updates; caches per-line/per-run text layout for selectable text and maps between GTK offsets and AccessKit text positions in both directions.
- **Risks:** Large amount of offset math and UTF-8/Pango cursor-position handling is error-prone; many `g_assert` assumptions can hard-fail on inconsistent layout state; TODO gaps (`announce`, “other text widgets”, other actions) mean partial feature coverage.
- **Study notes:** Follow flow `GtkATContext` signal → `queue_update` → `GtkAccessKitRoot` update pass; separately trace text-view path (`text_view_lines`, `text_view_lines_by_id`) and selection action round-trip.

## `sources/desktop/gtk/gtk/a11y/gtkaccesskitcontextprivate.h`
- **Purpose:** Private API surface for AccessKit context type and helpers used by root/backend glue.
- **Important symbols/config:** `GTK_TYPE_ACCESSKIT_CONTEXT`, factory `gtk_accesskit_create_context`, tree/update/action entry points.
- **Dependencies:** `gtkatcontextprivate.h`, AccessKit headers.
- **Integration role:** Contract between `gtkaccesskitcontext.c` and `gtkaccesskitroot.c`.
- **Risks:** Private header exposes low-level functions; callers must ensure context realization/state invariants.

## `sources/desktop/gtk/gtk/a11y/gtkaccesskitroot.c`
- **Purpose:** Owns per-window/root AccessKit adapter state, context registry, ID allocation, and full/incremental update scheduling.
- **Important symbols/config:** `GtkAccessKitRoot` fields (`contexts`, `update_queue`, adapter variants by platform), update builders (`build_full_update`, `build_incremental_update`), queue ops (`add_to_update_queue`, `remove_from_update_queue`), adapter callbacks (`request_initial_tree*`, `do_action`, `deactivate_accessibility`).
- **Dependencies:** GDK platform backends (`WIN32`, `MACOS`, `WAYLAND/X11`), AccessKit platform adapter APIs, `GtkAccessKitContext`.
- **Integration role:** Central coordinator bridging GTK render/update lifecycle with AccessKit adapter pull/update model.
- **Risks:** Cross-thread/main-thread handoff complexity (idle callbacks, initial-tree timing flags) can race if assumptions break; incremental update logic assumes queued IDs still resolve in `contexts`.
- **Study notes:** Understand startup state machine: `requested_initial_tree` vs `did_initial_update`; then inspect how forced queue ordering supports text-selection correctness.

## `sources/desktop/gtk/gtk/a11y/gtkaccesskitrootprivate.h`
- **Purpose:** Private declarations for root object and operations used by context backend.
- **Important symbols/config:** constructor, ID generation, context add/remove, queue/update APIs, focus-state update API.
- **Dependencies:** `gtkroot.h`, `gtkaccesskitcontextprivate.h`, AccessKit.
- **Integration role:** Encapsulates root-level operations consumed by every `GtkAccessKitContext`.
- **Risks:** ID allocation is monotonic 32-bit (`guint32`); very long sessions theoretically risk wraparound.

## `sources/desktop/gtk/gtk/a11y/gtkatspi.h`
- **Purpose:** Public umbrella include for GTK AT-SPI pieces.
- **Important symbols/config:** include guard pattern with `__GTKATSPI_H_INSIDE__`; currently exposes `gtkatspisocket.h`.
- **Dependencies:** top-level `<gtk/gtk.h>`.
- **Integration role:** User-facing entry point for AT-SPI-related GTK API headers.
- **Risks:** Minimal; mostly include plumbing.

## `sources/desktop/gtk/gtk/a11y/gtkatspiaction.c`
- **Purpose:** Implements AT-SPI Action interface (`org.a11y.atspi.Action`) for multiple widget types plus generic action-muxer fallback.
- **Important symbols/config:** `Action` struct (name/localized_name/description/keybinding/callbacks), generic dispatchers (`action_handle_method`, `action_handle_get_property`), per-widget action tables/vtables (button/switch/entry/password/search/color swatch/expander/widget).
- **Dependencies:** GDBus, Gtk widget/action internals (`GtkActionMuxer`, entry icon APIs, password peek, search clear), i18n (`g_dpgettext2`).
- **Integration role:** Selected via `gtk_atspi_get_action_vtable()` in context registration; provides runtime action enumeration and invocation semantics.
- **Risks:** Action indexing depends on filtering enabled actions, so indices are dynamic; generic widget path exposes action names as localized metadata placeholders (“XXX need more fields”).
- **Study notes:** Compare specialized action tables vs muxer-backed generic path to see where semantics diverge.

## `sources/desktop/gtk/gtk/a11y/gtkatspiactionprivate.h`
- **Purpose:** Private selector declaration for AT-SPI action vtable.
- **Important symbols/config:** `gtk_atspi_get_action_vtable(GtkAccessible*)`.
- **Dependencies:** `gio/gio.h`, `gtkaccessible.h`.
- **Integration role:** Called from ATSPI context interface registration.
- **Risks:** None beyond caller type assumptions.

## `sources/desktop/gtk/gtk/a11y/gtkatspicache.c`
- **Purpose:** Implements AT-SPI Cache object (`org.a11y.atspi.Cache`) and Add/Remove signals for accessible object cache snapshots.
- **Important symbols/config:** `GtkAtSpiCache` maps (`contexts_by_path`, `contexts_to_path`), `ITEM_SIGNATURE`, `collect_object/root/cached_objects`, reentrancy guard `in_get_items`, signal emitters (`AddAccessible`, `RemoveAccessible`).
- **Dependencies:** GDBus, ATSPI interface descriptors (`atspi-cache.h`, `atspi-accessible.h`, `atspi-application.h`), `GtkAtSpiContext/Root`.
- **Integration role:** Central cache service consumed by assistive tech to bulk-fetch and track object metadata.
- **Risks:** Correctness depends on path uniqueness/stability; hidden-state filtering suppresses cache signals for hidden objects (intentional but can surprise consumers); snapshot avoids mutation/reentrancy during `GetItems`.
- **Study notes:** Verify serialization contract matches ATSPI cache signature; trace add/remove call sites in root/context lifecycle.

## `sources/desktop/gtk/gtk/a11y/gtkatspicacheprivate.h`
- **Purpose:** Private constructor and mutator API for `GtkAtSpiCache`.
- **Important symbols/config:** `gtk_at_spi_cache_new`, `add_context`, `remove_context`.
- **Dependencies:** GIO and `gtkatspiprivate.h`.
- **Integration role:** Used by ATSPI root management.
- **Risks:** None significant; lifecycle ownership of `root` is implicit.

## `sources/desktop/gtk/gtk/a11y/gtkatspicomponent.c`
- **Purpose:** Implements AT-SPI Component interface (geometry/hit-testing/layer/alpha and unsupported mutators).
- **Important symbols/config:** recursive hit-test `accessible_at_point`, socket-parent handling, method dispatcher for `Contains`, `GetAccessibleAtPoint`, `GetExtents`, `GetPosition`, `GetSize`, `GetLayer`, etc.
- **Dependencies:** ATSPI component interface, coordinate translation helpers (`gtk_at_spi_translate_coordinates_*`), `GtkPopover`, ATSPI socket.
- **Integration role:** Provides spatial semantics for contexts that expose component interface.
- **Risks:** `find_first_accessible_non_socket()` unrefs `parent` before type check/use, which is suspicious and worth close review; recursive hit-testing assumes bounds semantics and coordinate translation correctness.
- **Study notes:** Validate lifetime/ref handling patterns in loops and parent traversal against GTK ownership conventions.

## `sources/desktop/gtk/gtk/a11y/gtkatspicomponentprivate.h`
- **Purpose:** Private accessor for component vtable.
- **Important symbols/config:** `gtk_atspi_get_component_vtable`.
- **Dependencies:** GIO + `gtkaccessible.h`.
- **Integration role:** Queried during ATSPI context registration.
- **Risks:** Minimal.

## `sources/desktop/gtk/gtk/a11y/gtkatspicontext.c`
- **Purpose:** Core AT-SPI backend implementation of `GtkATContext`: DBus object creation, interface registration, method/property handlers, event emission, state/relation mapping, and bus discovery.
- **Important symbols/config:** `GtkAtSpiContext` fields (`root`, `context_path`, `connection`, `interfaces`, registration IDs), massive handlers (`handle_accessible_method/get_property`), state builders (`collect_states`), relation builders (`collect_relations`), lifecycle (`realize/unrealize`), event emitters (`StateChanged`, `PropertyChange`, `BoundsChanged`, text/selection/window events), bus discovery (`AT_SPI_BUS_ADDRESS`, Wayland/X11 DBus/X11 property fallbacks).
- **Dependencies:** Many ATSPI interface descriptors, GTK accessibility internals, GDK backend-specific APIs, DBus.
- **Integration role:** Primary bridge from GTK accessibility model to AT-SPI protocol object tree and event stream.
- **Risks:** Large surface area and many protocol branches increase regression risk; multiple loops use unref-and-continue patterns that deserve careful ownership auditing; event emission gated by listeners may hide issues during testing without active AT clients.
- **Study notes:** Read in layers: (1) realization/registration, (2) Accessible interface methods, (3) change notification hooks, (4) bus address acquisition per backend.

## `sources/desktop/gtk/gtk/a11y/gtkatspicontextprivate.h`
- **Purpose:** Private API for ATSPI context operations used across ATSPI modules.
- **Important symbols/config:** context factory, object-ref conversion, getters for root/path/interfaces/states/parent/index/child count.
- **Dependencies:** `gtkatcontextprivate.h`, `gtkatspiprivate.h`.
- **Integration role:** Utility contract enabling cache, root, and sub-interface modules to serialize/access context metadata.
- **Risks:** Consumers must handle null/defunct states (`context_path` can be null → null ref).

## `sources/desktop/gtk/gtk/a11y/gtkatspieditabletext.c`
- **Purpose:** Implements AT-SPI EditableText for `GtkEditable` and `GtkTextView` objects, including async clipboard-based paste.
- **Important symbols/config:** per-target dispatchers (`editable_handle_method`, `text_view_handle_method`), `PasteData`, async callbacks (`text_received`, `text_view_received`), method coverage (`SetTextContents`, `InsertText`, `CopyText`, `CutText`, `DeleteText`, `PasteText`).
- **Dependencies:** GDBus, GDK clipboard async API, editable/textview APIs.
- **Integration role:** Registered conditionally by `gtk_atspi_get_editable_text_vtable`; complements read-only text interface with mutation operations.
- **Risks:** Async paste uses widget pointer in callback without explicit lifetime pinning; correctness depends on widget surviving callback window.
- **Study notes:** Compare editable vs textview behavior: same API semantics, different buffer/offset mechanics.

## `sources/desktop/gtk/gtk/a11y/gtkatspieditabletextprivate.h`
- **Purpose:** Private declaration for editable-text vtable selector.
- **Important symbols/config:** `gtk_atspi_get_editable_text_vtable`.
- **Dependencies:** GIO + `gtkaccessible.h`.
- **Integration role:** Used from ATSPI context registration.
- **Risks:** Minimal.

## `sources/desktop/gtk/gtk/a11y/gtkatspihyperlink.c`
- **Purpose:** Implements AT-SPI Hyperlink interface for `GtkAccessibleHyperlink`.
- **Important symbols/config:** methods `GetObject`, `GetURI`, `IsValid`; properties `NAnchors`, `StartIndex`, `EndIndex` derived from hyperlink extents.
- **Dependencies:** `GtkAccessibleHyperlink` internals, AT-SPI context refs.
- **Integration role:** Allows hyperlink objects in AT-SPI text streams to resolve targets/URI and index bounds.
- **Risks:** `GetObject` assumes single anchor (`index == 0`) only; out-of-range handling is explicit.
- **Study notes:** Pair with hypertext module to understand link object discovery flow.

## `sources/desktop/gtk/gtk/a11y/gtkatspihyperlinkprivate.h`
- **Purpose:** Private declaration for hyperlink vtable selector.
- **Important symbols/config:** `gtk_atspi_get_hyperlink_vtable`.
- **Dependencies:** GIO + `gtkaccessible.h`.
- **Integration role:** Registered by ATSPI context when object supports hyperlink interface.
- **Risks:** Header comment title says hypertext, but file is hyperlink; cosmetic inconsistency only.

## `sources/desktop/gtk/gtk/a11y/gtkatspihypertext.c`
- **Purpose:** Implements AT-SPI Hypertext interface for containers exposing embedded links.
- **Important symbols/config:** methods `GetNLinks`, `GetLink`, `GetLinkIndex`; uses `gtk_accessible_hypertext_*` APIs and converts link object to ATSPI ref via child context.
- **Dependencies:** `GtkAccessibleHypertext`, ATSPI context conversion.
- **Integration role:** Entry point for AT clients to enumerate and navigate hyperlink objects within text.
- **Risks:** `GetLink` does not show explicit null/out-of-range checks around returned link before context lookup; behavior depends on underlying API guarantees.
- **Study notes:** Validate bounds/error behavior in `gtk_accessible_hypertext_get_link` to ensure robust DBus error handling.

## `sources/desktop/gtk/gtk/a11y/gtkatspihypertextprivate.h`
- **Purpose:** Private declaration for hypertext vtable selector.
- **Important symbols/config:** `gtk_atspi_get_hypertext_vtable`.
- **Dependencies:** GIO + `gtkaccessible.h`.
- **Integration role:** Optional interface registration in ATSPI context.
- **Risks:** Minimal; thin declaration layer.

