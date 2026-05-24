# Research: sources/desktop/gtk/gtk/gtkshortcutcontrollerprivate.h

Source group: `group-010552-ae2a5cb721d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkshortcutaction.h`
- **Purpose:** Public API for `GtkShortcutAction`, the action half of a shortcut (what to execute once a trigger matches).
- **Important symbols/config:** `GtkShortcutFunc`, `GtkShortcutActionFlags` (`GTK_SHORTCUT_ACTION_EXCLUSIVE`), parse/print APIs, `gtk_shortcut_action_activate()`, and concrete action types (`Nothing`, `Callback`, `Mnemonic`, `Activate`, `Signal`, `Named`).
- **Dependencies:** `GtkWidget`, `GVariant`, `GObject`; tied to widget action/signal infrastructure.
- **Integration role:** Consumed by `GtkShortcut`/`GtkShortcutController`; string parsing enables Builder/UI-file and debug-friendly configuration.
- **Risks/study notes:** “Internal type” declarations suggest constrained subclassing surface; future flags may alter activation arbitration semantics.

### `sources/desktop/gtk/gtk/gtkshortcutactionprivate.h`
- **Purpose:** Private extension for parsing actions in Builder context with proper error reporting.
- **Important symbols/config:** `gtk_shortcut_action_parse_builder(GtkBuilder*, const char*, GError**)`.
- **Dependencies:** `GtkBuilder`, private parsing flow in shortcut construction.
- **Integration role:** Bridges textual action spec in UI files to runtime `GtkShortcutAction`.
- **Risks/study notes:** Parsing behavior/error domains are private; external code should not rely on this entry point.

### `sources/desktop/gtk/gtk/gtkshortcutcontroller.c`
- **Purpose:** Core implementation of keyboard shortcut dispatch (`GtkShortcutController`), including local/managed/global scope behavior.
- **Important symbols/config:** Properties `scope`, `mnemonic-modifiers`, `model`, `n-items`; `last_activated` for mnemonic round-robin; `gtk_shortcut_controller_run_controllers()` event matching/activation loop.
- **Dependencies:** `GtkEventController`, `GListModel`, `GtkShortcutTrigger/Action`, `GtkShortcutManager`, `GtkFlattenListModel`, `GtkActionMuxer`, `GDK` key events.
- **Integration role:** Event-controller layer that filters events, resolves matching shortcuts, validates widget visibility/sensitivity/native mapping, and activates actions; also syncs named-action keyvals into muxer primary accelerators.
- **Risks/study notes:** External-model mode disables add/remove API; subtle lifecycle/rooting with scope changes; accelerator update removal path has disabled block (`#if 0`) worth auditing for stale accel edge cases.

### `sources/desktop/gtk/gtk/gtkshortcutcontroller.h`
- **Purpose:** Public API for creating/configuring/manipulating shortcut controllers.
- **Important symbols/config:** constructors (`new`, `new_for_model`), scope/mnemonic modifier setters/getters, add/remove shortcut methods.
- **Dependencies:** `GtkEventController`, `GListModel`, `GtkShortcutScope`.
- **Integration role:** Main entry used by widgets/apps to attach shortcut handling behavior.
- **Risks/study notes:** `new_for_model` shifts ownership/control semantics to external model producer.

### `sources/desktop/gtk/gtk/gtkshortcutcontrollerprivate.h`
- **Purpose:** Private hooks for lifecycle/accel synchronization.
- **Important symbols/config:** `gtk_shortcut_controller_root/unroot/update_accels`.
- **Dependencies:** `GtkShortcutManager` integration internals.
- **Integration role:** Called by widget/root lifecycle and shortcut-manager plumbing.
- **Risks/study notes:** Not ABI/API-stable for consumers.

### `sources/desktop/gtk/gtk/gtkshortcutmanager.c`
- **Purpose:** Default `GtkShortcutManager` interface implementation to manage non-local shortcut scopes.
- **Important symbols/config:** `gtk_shortcut_manager_create_controllers()` creates capture+bubble controller stacks backed by `GtkFlattenListModel`; propagation-phase rebinding support.
- **Dependencies:** `GtkFlattenListModel`, `GtkShortcutController`, widget object data slots.
- **Integration role:** Central aggregator where managed/global controllers are inserted/removed and phase-routed.
- **Risks/study notes:** Relies on object data keys (`gtk-shortcut-manager-*`); phase changes dynamically rewire model membership.

### `sources/desktop/gtk/gtk/gtkshortcutmanager.h`
- **Purpose:** Public interface definition for shortcut-scope managers.
- **Important symbols/config:** `GtkShortcutManagerInterface` with `add_controller` / `remove_controller`.
- **Dependencies:** `GtkWidget`, `GtkShortcutController`.
- **Integration role:** Implemented by roots/native-like widgets (e.g., window/popover patterns) to host managed/global shortcut controllers.
- **Risks/study notes:** Default impl “works fine,” but custom implementations must preserve phase semantics.

### `sources/desktop/gtk/gtk/gtkshortcutmanagerprivate.h`
- **Purpose:** Private declaration to bootstrap manager-owned controllers on a widget.
- **Important symbols/config:** `gtk_shortcut_manager_create_controllers(GtkWidget*)`.
- **Dependencies:** Manager internals.
- **Integration role:** Called during widget setup for manager-capable widgets.
- **Risks/study notes:** Internal-only contract.

### `sources/desktop/gtk/gtk/gtkshortcuttrigger.c`
- **Purpose:** Implements immutable trigger hierarchy (`never`, `keyval`, `mnemonic`, `alternative`) plus parsing, equality, ordering, printing.
- **Important symbols/config:** virtual methods (`trigger/hash/compare/print/print_label`), parser grammar (`never`, accel strings, `_x`, `a|b`), singleton `GtkNeverTrigger`, normalized keyvals (`Tab`, lowercase).
- **Dependencies:** `GDK` key event APIs, accelerator helpers, `GObject`.
- **Integration role:** Matching engine used by `GtkShortcutController` to classify key events (`NONE/PARTIAL/EXACT`) and to expose UI/debug strings.
- **Risks/study notes:** `alternative` constructed with null parts degrades to `never` pair (critical logged); compare ordering is type-driven and intentionally non-semantic across trigger kinds.

### `sources/desktop/gtk/gtk/gtkshortcuttrigger.h`
- **Purpose:** Public API and type declarations for shortcut triggers.
- **Important symbols/config:** parse/print/label/hash/equal/compare/trigger APIs; constructors/getters for concrete trigger types.
- **Dependencies:** `GdkDisplay`, `GdkEvent`, `Gtk` core types.
- **Integration role:** Application-facing trigger definition and serialization surface.
- **Risks/study notes:** String/label output explicitly not stable for protocol persistence.

### `sources/desktop/gtk/gtk/gtkshowwin32.c`
- **Purpose:** Windows-specific async helpers for opening URIs/files and revealing containing folders.
- **Important symbols/config:** `gtk_show_uri_win32*` and `gtk_open_containing_folder_win32*`; background `GTask` threads; optional “Open With” (`always_ask`).
- **Dependencies:** Win32 Shell/COM APIs (`ShellExecuteExW`, `SHOpenWithDialog`, `SHOpenFolderAndSelectItems`, `CoInitializeEx`), `GIO`, `GDK_WIN32` HWND extraction.
- **Integration role:** Backend utility for platform-native open/reveal behavior with GTK async patterns and UTF-8→UTF-16 conversion.
- **Risks/study notes:** Error mapping mixes Win32/HRESULT pathways; cancellation is accepted by API but thread workers do not actively poll `GCancellable`.

### `sources/desktop/gtk/gtk/gtkshowwin32.h`
- **Purpose:** Header for Win32 async open/reveal helpers.
- **Important symbols/config:** start/finish pairs for URI show and containing-folder open.
- **Dependencies:** `gio/gio.h`; opaque `GtkWindow`.
- **Integration role:** Internal platform API boundary.
- **Risks/study notes:** Callers must use corresponding `*_finish()` for result/error propagation.

### `sources/desktop/gtk/gtk/gtksidebarrow.c`
- **Purpose:** Implementation of `GtkSidebarRow` (`GtkListBoxRow`) used by Places/sidebar UI rows.
- **Important symbols/config:** many row state properties (icons, label, tooltip, ejectable, uri, drive/volume/mount, cloud account, placeholder), template-bound children, reveal/hide animation helpers.
- **Dependencies:** GTK template system (`gtksidebarrow.ui`), `GtkPlacesSidebar` private enums/types, optional `cloudproviders`.
- **Integration role:** Encapsulates row presentation/state mutation, busy/eject affordances, placeholder row conversion, and cloud status reflection.
- **Risks/study notes:** `placeholder` branch aggressively clears state and detaches child widget; cloud-provider signal wiring is conditional and must be kept balanced in finalize/setter paths.

### `sources/desktop/gtk/gtk/gtksidebarrowprivate.h`
- **Purpose:** Private API/type macros for sidebar row.
- **Important symbols/config:** clone/reveal/hide/get_eject_button/set_start_icon/set_end_icon/set_busy.
- **Dependencies:** `GtkListBoxRow`, `GIcon`.
- **Integration role:** Used internally by sidebar implementation.
- **Risks/study notes:** Private header indicates no stability guarantees.

### `sources/desktop/gtk/gtk/gtksignallistitemfactory.c`
- **Purpose:** `GtkSignalListItemFactory` implementation that exposes list-item lifecycle via signals.
- **Important symbols/config:** lifecycle signals `setup`, `bind`, `unbind`, `teardown`; class overrides for `GtkListItemFactory` setup/update/teardown paths.
- **Dependencies:** `GtkListItemFactory`, `GtkListItem`, `GObject` signal system.
- **Integration role:** Declarative/convenient factory path for list widgets where app code hooks signals instead of subclassing.
- **Risks/study notes:** Correct unbind/teardown hygiene is critical to avoid stale signal handlers/data leaks across listitem reuse.

### `sources/desktop/gtk/gtk/gtksignallistitemfactory.h`
- **Purpose:** Public type/API declaration for signal-based list item factory.
- **Important symbols/config:** `gtk_signal_list_item_factory_new()`.
- **Dependencies:** `GtkListItemFactory`.
- **Integration role:** Factory creation entry for list view ecosystems.
- **Risks/study notes:** Users must connect handlers before use; no automatic behavior beyond lifecycle signal emission.

### `sources/desktop/gtk/gtk/gtksingleselection.c`
- **Purpose:** `GtkSingleSelection` model: wraps a list model with exactly-one-or-none selection semantics.
- **Important symbols/config:** properties `model`, `selected`, `selected-item`, `autoselect`, `can-unselect`; interfaces `GListModel`, `GtkSelectionModel`, `GtkSectionModel`.
- **Dependencies:** `GListModel` change notifications, `GtkBitset`, optional section forwarding.
- **Integration role:** Standard selection adapter for list/grid widgets requiring persistent single-item tracking across model mutations.
- **Risks/study notes:** Complex `items-changed` logic preserves selection identity when items move/reinsert; `autoselect` and `can-unselect` interactions can be surprising (autoselect effectively blocks empty selection).

### `sources/desktop/gtk/gtk/gtksingleselection.h`
- **Purpose:** Public API for `GtkSingleSelection`.
- **Important symbols/config:** constructor and getters/setters for model, selected index/item, autoselect, can-unselect.
- **Dependencies:** GTK/GIO list model ecosystem.
- **Integration role:** Application-facing single-selection configuration surface.
- **Risks/study notes:** `set_selected()` behavior on invalid/out-of-range index depends on `autoselect`/`can-unselect`.

### `sources/desktop/gtk/gtk/gtksizegroup-private.h`
- **Purpose:** Internal helper declaration for size-group peer closure resolution.
- **Important symbols/config:** `_gtk_size_group_get_widget_peers(...)`.
- **Dependencies:** `GtkOrientation`, `GHashTable`.
- **Integration role:** Used by size request computation to gather transitive group peers.
- **Risks/study notes:** Internal graph traversal semantics affect performance/correctness in large peer graphs.

### `sources/desktop/gtk/gtk/gtksizegroup.c`
- **Purpose:** Implements `GtkSizeGroup` for shared requisition sizing across widget sets.
- **Important symbols/config:** private widget list + mode; add/remove widget; mode switching with resize queueing; buildable custom `<widgets><widget name=...>` parser.
- **Dependencies:** widget private sizegroup links, builder parser internals, hash-table closure traversal.
- **Integration role:** Cross-widget layout coordination mechanism that influences measured requested sizes, not final allocation.
- **Risks/study notes:** Can interact poorly with height-for-width widgets; transitive closure over groups may be expensive; lifecycle relies on reciprocal widget/group bookkeeping.

### `sources/desktop/gtk/gtk/gtksizegroup.h`
- **Purpose:** Public API for size groups.
- **Important symbols/config:** constructor, mode setters/getters, add/remove/get widgets.
- **Dependencies:** `GtkWidget`, `GtkSizeGroupMode`.
- **Integration role:** App-level equalized request sizing utility.
- **Risks/study notes:** API simplicity hides nuanced behavior around allocation and contextual measurements.

### `sources/desktop/gtk/gtk/gtksizerequest.c`
- **Purpose:** Core widget measurement pipeline (`gtk_widget_measure`, request mode, preferred size, and natural-space distribution helper).
- **Important symbols/config:** CSS box model adjustments, request cache usage, recursion consistency checks, sizegroup-aware peer measurement, baseline validation/adjustment, `gtk_distribute_natural_allocation`.
- **Dependencies:** `GtkLayoutManager`, widget class vfuncs, CSS internals, sizegroup internals, request cache internals.
- **Integration role:** Fundamental geometry engine for all GTK layout negotiation.
- **Risks/study notes:** High complexity and many invariants (min<=natural, valid baselines, non-decreasing adjustments); warnings indicate misbehaving widget implementations and are key debugging signals.

### `sources/desktop/gtk/gtk/gtksizerequest.h`
- **Purpose:** Public declarations for size-allocation helper struct and redistribution function.
- **Important symbols/config:** `GtkRequestedSize`, `gtk_distribute_natural_allocation()`.
- **Dependencies:** generic widget/layout code.
- **Integration role:** Utility API commonly used by container/layout implementations.
- **Risks/study notes:** Correct inputs (minimum/natural consistency, nonnegative extra space) are assumed.

### `sources/desktop/gtk/gtk/gtksizerequestcache.c`
- **Purpose:** Implements measurement result cache for width-for-height/height-for-width queries.
- **Important symbols/config:** init/free/clear, `commit`, `lookup`; separate X/Y cache entries and for-size ranges; bounded cache size (`GTK_SIZE_REQUEST_CACHED_SIZES`).
- **Dependencies:** `SizeRequestCache` structs from private header.
- **Integration role:** Performance-critical component reducing repeated expensive measure computations.
- **Risks/study notes:** Cache range merging is value-based; debug checks guard contradictory geometric reports; bounded circular replacement may evict useful entries under highly variable sizing.

### `sources/desktop/gtk/gtk/gtksizerequestcacheprivate.h`
- **Purpose:** Private cache data model and function prototypes.
- **Important symbols/config:** cache entry structs (`CachedSizeX/Y`, `SizeRequestX/Y`), size cap constant (64), bitfield flags.
- **Dependencies:** `GtkOrientation`, internal measure code.
- **Integration role:** Shared internal contract between measure engine and cache implementation.
- **Risks/study notes:** Internal layout optimized for compactness/perf; not stable for external use.

### `sources/desktop/gtk/gtk/gtkslicelistmodel.c`
- **Purpose:** `GtkSliceListModel` implementation exposing a `[offset, offset+size)` window of another `GListModel`.
- **Important symbols/config:** properties `model`, `offset`, `size`, `n-items`; section forwarding/clamping; change translation in `items-changed` callback.
- **Dependencies:** `GListModel`, optional `GtkSectionModel`.
- **Integration role:** Paging/viewport-style model adapter for list UIs.
- **Risks/study notes:** Change remapping logic is subtle around edits before/inside slice; frequent `get_n_items` on parent may be a minor cost hotspot.

### `sources/desktop/gtk/gtk/gtkslicelistmodel.h`
- **Purpose:** Public API for slice model.
- **Important symbols/config:** constructor and model/offset/size getters/setters.
- **Dependencies:** `GListModel`.
- **Integration role:** App-facing paging primitive.
- **Risks/study notes:** Offset/size changes can emit broad `items-changed`; consumers should handle full-range refresh events efficiently.

