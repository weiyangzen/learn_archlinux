# Research: sources/desktop/mutter/src/wayland/meta-wayland-window-configuration.h

Source group: `group-011718-1b8b22083df5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/wayland/meta-wayland-text-input.c`
- Purpose: Implements `zwp_text_input_v3` server-side handling and bridges Wayland text input state/events to `ClutterInputFocus`/input-method APIs.
- Important symbols/config: `MetaWaylandTextInput`, pending-state bitmask (`META_WAYLAND_PENDING_STATE_*`), per-resource serial tracking (`resource_serials`), committed vs pending surrounding text, deferred `.done` via idle (`done_idle_id`), protocol version `META_ZWP_TEXT_INPUT_V3_VERSION`.
- Dependencies: Wayland server resources/lists, Clutter input focus/method, seat/compositor/context helpers, surface coordinate conversion.
- Integration role: Seat-scoped text input object; focus switching moves client resources between passive/focused lists and emits enter/leave; commit applies batched client state to IM focus, including hint/purpose translation and cursor rectangle.
- Risks/study notes: Heavy UTF-8 byte/char conversion path is correctness-critical; deferred done can starve under high-priority idles (explicit FIXME); focus/resource lifecycle complexity (surface destroy listeners + list migration) is a key regression area.

## `sources/desktop/mutter/src/wayland/meta-wayland-text-input.h`
- Purpose: Public Wayland text-input API surface for Mutter internals.
- Important symbols/config: Constructors/destructor, init global, focus setter, event update/handle hooks.
- Dependencies: Wayland server types, compositor/seat/surface forward types.
- Integration role: Entry points used by seat/compositor input pipelines.
- Risks/study notes: Declares `G_DECLARE_FINAL_TYPE` while `.c` uses manual allocation/free pattern; verify type-system expectations/callers in full tree.

## `sources/desktop/mutter/src/wayland/meta-wayland-toplevel-drag.c`
- Purpose: Implements `xdg_toplevel_drag_v1` to convert DnD gesture context into compositor-managed window dragging.
- Important symbols/config: `MetaWaylandToplevelDrag`, `xdg_toplevel_drag_manager_v1`, `start_window_drag()`, drag event handler interface passthrough to `MetaWindowDrag`, protocol version `META_XDG_TOPLEVEL_DRAG_VERSION`.
- Dependencies: Data-device/data-source/drag-grab stack, window/compositor drag subsystem, Wayland xdg-surface roles.
- Integration role: Associates one toplevel-drag object with a data source; attach binds dragged surface and offsets, then starts move op (immediate if mapped, deferred on `shown`).
- Risks/study notes: Correct cleanup is central (window/data-source signals, event handler detach, actor reactivity reset); grab/source mismatch path intentionally inert; offset math mixes toplevel-geometry-relative and absolute coords.

## `sources/desktop/mutter/src/wayland/meta-wayland-toplevel-drag.h`
- Purpose: Declares toplevel-drag state struct and lifecycle helpers.
- Important symbols/config: Struct fields for `data_source`, `dragged_surface`, offsets, `window_drag`, handler IDs.
- Dependencies: Window drag, Wayland input/data-source, `MtkRectangle`.
- Integration role: Shared state contract between protocol handling and compositor drag positioning.
- Risks/study notes: Public struct exposure means field-order/semantics are ABI-sensitive inside tree.

## `sources/desktop/mutter/src/wayland/meta-wayland-touch.c`
- Purpose: Wayland touch device implementation translating Clutter touch sequences to `wl_touch` events.
- Important symbols/config: `MetaWaylandTouchSurface` (per-surface touch routing/resources), `MetaWaylandTouchInfo` (per-sequence state/serial/coords), frame coalescing (`queued_frame_id`), popup/grab serial helpers.
- Dependencies: Clutter events/sprites/focus, Wayland touch protocol, surface actor lookup, seat/input-device serial generation.
- Integration role: `update()` captures per-sequence tracking and coordinates; `handle_event()` emits down/motion/up/cancel and sends/queues frame events.
- Risks/study notes: Multi-touch lifecycle cleanup is subtle (surface destroy removes matching touches); begin-delivery guard drops malformed update/end streams; recursive subsurface match for grab lookup may be hot on deep trees.

## `sources/desktop/mutter/src/wayland/meta-wayland-touch.h`
- Purpose: Declares touch device type and API used by seat/input code.
- Important symbols/config: `MetaWaylandTouch` fields (`resource_list`, `latest_touch_down_serial`, hashtables), enable/disable/update/handle/cancel/create-resource APIs.
- Dependencies: Wayland, GLib, Clutter sequence/sprite types via transitive headers.
- Integration role: Contract for touch event ingestion and protocol emission.
- Risks/study notes: Caller must respect enable/disable lifetime before querying touch maps.

## `sources/desktop/mutter/src/wayland/meta-wayland-transaction.c`
- Purpose: Implements atomic Wayland surface transaction queueing, dependency tracking, and ordered application.
- Important symbols/config: `MetaWaylandTransaction`, per-surface `MetaWaylandTransactionEntry`, committed-sequence ordering, candidate chain, buffer readiness sources (`dma-buf`/`drm syncobj`), timed presentation gating.
- Dependencies: Surface state apply/merge APIs, compositor committed transaction queue, GLib hash/list/queue, frame clock scheduling, buffer sync primitives.
- Integration role: Commit path captures dependencies, links per-surface transaction chains, and applies only when unblocked; preserves ancestor/descendant order and synchronizes subsurface actor state.
- Risks/study notes: Dependency logic is intricate (FIFO barrier, obscured actor exceptions, timed commits); correctness depends on maintaining `first_committed/last_committed` links; potential starvation/order bugs if candidate chain handling regresses.

## `sources/desktop/mutter/src/wayland/meta-wayland-transaction.h`
- Purpose: Public internal API for building/committing/managing Wayland transactions.
- Important symbols/config: Entry creation, placement/subsurface ops, merge helpers, timed/surface unblocking, lifecycle init/finalize.
- Dependencies: Wayland surface/subsurface forward types.
- Integration role: Used by surface commit plumbing and protocol extensions that enqueue state.
- Risks/study notes: API callers must pair pending-state merge and commit sequencing carefully to avoid dropped/duplicated state.

## `sources/desktop/mutter/src/wayland/meta-wayland-types.h`
- Purpose: Central forward-declaration header for Wayland-side Mutter types.
- Important symbols/config: Opaque typedefs for compositor, input devices, surfaces, transactions, protocol managers (including `MetaWaylandToplevelDrag`).
- Dependencies: None beyond C type system.
- Integration role: Reduces include coupling and compile-time dependencies across Wayland modules.
- Risks/study notes: Must stay synchronized with actual struct names to avoid type drift.

## `sources/desktop/mutter/src/wayland/meta-wayland-versions.h`
- Purpose: Single source of protocol version constants exported/bound by compositor globals.
- Important symbols/config: `META_*_VERSION` defines (e.g., `META_ZWP_TEXT_INPUT_V3_VERSION`, `META_XDG_TOPLEVEL_DRAG_VERSION`, `META_XDG_SESSION_MANAGER_V1_VERSION`).
- Dependencies: Consumed across protocol implementation files.
- Integration role: Prevents scattered hard-coded versions and documents supported protocol levels.
- Risks/study notes: Version bumps require coordinated protocol/behavior updates; accidental mismatches break client negotiation.

## `sources/desktop/mutter/src/wayland/meta-wayland-viewporter.c`
- Purpose: Implements `wp_viewporter` and per-surface `wp_viewport` state updates.
- Important symbols/config: `wp_viewport_set_source/destination`, sentinel unset values (`-1`), pending-state flags `has_new_viewport_*`, global version `META_WP_VIEWPORTER_VERSION`.
- Dependencies: Wayland protocol resources, surface pending-state accessors, surface destroy signal wiring.
- Integration role: Writes viewport src/dst edits into pending surface state for later transaction application.
- Risks/study notes: Strict value validation posts protocol errors; destructor mutates pending state to unset viewport, so destroy timing interacts with commit ordering.

## `sources/desktop/mutter/src/wayland/meta-wayland-viewporter.h`
- Purpose: Declares viewporter global initialization entry point.
- Important symbols/config: `meta_wayland_init_viewporter()`.
- Dependencies: Wayland compositor type.
- Integration role: Compositor startup registers `wp_viewporter` global.
- Risks/study notes: Minimal; failure path is fatal in implementation (`g_error`).

## `sources/desktop/mutter/src/wayland/meta-wayland-window-configuration.c`
- Purpose: Builds/ref-counts immutable-ish Wayland window configuration snapshots used for configure/resize flows.
- Important symbols/config: Global serial counter, constructors (`new`, `new_relative`, `new_from_other`), equivalence check, stored geometry/scale/gravity/flags/config/suspend state.
- Dependencies: `MetaWindow`, `MetaWindowConfig`, Wayland window helpers for resize detection.
- Integration role: Encapsulates geometry/state decisions sent to Wayland clients and used for deduplication/equivalence.
- Risks/study notes: `global_serial_counter` is process-global and non-atomic; wraparound/MT assumptions should be validated against compositor threading model.

## `sources/desktop/mutter/src/wayland/meta-wayland-window-configuration.h`
- Purpose: Declares `MetaWaylandWindowConfiguration` struct and lifecycle/comparison APIs.
- Important symbols/config: Struct fields for absolute/relative position, size, drag association, scale/gravity/flags, bounds, config object.
- Dependencies: Core window/private config types, window drag.
- Integration role: Shared schema for Wayland window configure pipeline.
- Risks/study notes: Direct struct exposure couples callers to field semantics.

## `sources/desktop/mutter/src/wayland/meta-wayland-x11-interop.c`
- Purpose: Implements gated `mutter_x11_interop` protocol allowing eligible Wayland clients to set an X11 transient parent.
- Important symbols/config: `mutter_x11_interop_set_x11_parent`, global filter callback requiring `META_WAYLAND_CLIENT_CAPS_X11_INTEROP`, version `META_MUTTER_X11_INTEROP_VERSION`.
- Dependencies: Wayland client capability/filter manager, X11 display lookup, window transient relationship APIs.
- Integration role: Bridge for mixed X11/Wayland app relationships (dialogs/transients) in hybrid sessions.
- Risks/study notes: Silent early returns on missing X11/window/surface reduce failure visibility; security relies on capability assignment correctness.

## `sources/desktop/mutter/src/wayland/meta-wayland-x11-interop.h`
- Purpose: Declares x11-interop protocol initialization.
- Important symbols/config: `meta_wayland_x11_interop_init()`.
- Dependencies: Wayland compositor type.
- Integration role: Startup hook for registering global + access filter.
- Risks/study notes: None beyond init ordering.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-dialog.c`
- Purpose: Implements `xdg_wm_dialog_v1` / `xdg_dialog_v1` to mark xdg toplevels modal/non-modal.
- Important symbols/config: `MetaWaylandXdgDialog` per-toplevel state via qdata quark, modal toggles calling `meta_window_set_type()`, resource list on manager object, version `META_XDG_DIALOG_VERSION`.
- Dependencies: XDG shell surface roles, core window type APIs, Wayland globals/resources.
- Integration role: Optional client hint protocol controlling compositor window modality classification.
- Risks/study notes: Modal unset maps back to `META_WINDOW_NORMAL` directly (may ignore prior non-modal specialized types); one-dialog-per-toplevel enforcement via protocol error.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-dialog.h`
- Purpose: Declares xdg dialog protocol initialization.
- Important symbols/config: `meta_wayland_init_xdg_wm_dialog()`.
- Dependencies: Wayland compositor header.
- Integration role: Compositor-level bootstrap for xdg-dialog support.
- Risks/study notes: None significant.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-foreign-private.h`
- Purpose: Private API for xdg-foreign export/import object management.
- Important symbols/config: `MetaWaylandXdgExported/Imported`, validation helper, export/import create/destroy, parent-of setter callback type.
- Dependencies: Wayland resources, public xdg-foreign types.
- Integration role: Separates protocol glue from core exported/imported object lifecycle functions.
- Risks/study notes: Private contract must match `.c` ownership semantics (destroy callbacks and wl_resource user_data behavior).

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-foreign.c`
- Purpose: Implements `zxdg_exporter_v2`/`zxdg_importer_v2` for cross-client toplevel parenting via opaque handles.
- Important symbols/config: Random handle generation (`META_XDG_FOREIGN_HANDLE_LENGTH`), `exported_surfaces` map, imported list per exported surface, surface/window role validation.
- Dependencies: Wayland protocol resources, XDG shell role checks, transient-for window relationship APIs, random ID utility.
- Integration role: Enables one client to export a toplevel handle and another to import and set transient parent on its own toplevel.
- Risks/study notes: Export lifetime tied to surface unmap; imports receive destroyed event on export teardown; handle uniqueness loop relies on hash-table occupancy/random quality.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-foreign.h`
- Purpose: Public init/finalize interface for xdg-foreign subsystem.
- Important symbols/config: `meta_wayland_xdg_foreign_init/finalize`.
- Dependencies: Wayland compositor type.
- Integration role: Compositor startup/shutdown integration point.
- Risks/study notes: Init allocates state and two globals; partial-init failure handling should be reviewed in caller path.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-session-manager.c`
- Purpose: Implements experimental session-management protocol manager (`xx_session_manager_v1`) and ties it to persistent `MetaSessionManager`.
- Important symbols/config: Manager struct with active sessions/session-states maps, delayed save timer (`TIMEOUT_DELAY_SECONDS`), protocol enable toggle via debug-control property.
- Dependencies: `MetaWaylandXdgSession`, `MetaWaylandXdgSessionState`, core session manager, xdg shell toplevel restore/save callbacks.
- Integration role: Creates/replaces/restores client sessions, mediates save/remove/delete events, and conditionally exposes protocol global based on debug setting.
- Risks/study notes: Session replacement and dual-hash bookkeeping are easy to desync; deferred save batching can lose immediacy on abrupt shutdown; protocol availability is runtime-toggle-dependent.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-session-manager.h`
- Purpose: Declares init/finalize for session-management subsystem.
- Important symbols/config: `meta_wayland_xdg_session_management_init/finalize`.
- Dependencies: Wayland compositor type.
- Integration role: Lifecycle hook from compositor initialization/finalization.
- Risks/study notes: Must pair init/finalize to avoid lingering debug-control signal handlers.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-session-state.c`
- Purpose: Defines serializable per-session toplevel window state (`MetaSessionState` subclass) for restore/save/remove.
- Important symbols/config: `WindowState` enum, GVDB schema keys (`version`, `toplevels`, `state`, rects, minimized, workspace), format version constant `STATE_FORMAT_VERSION`.
- Dependencies: Session-state framework, window/config/workspace APIs, monitor manager for target-monitor selection.
- Integration role: Persists and restores window geometry/state (floating/tiled/max/fullscreen/minimized/workspace) for xdg-session protocol.
- Risks/study notes: Parse path has a likely bug: boolean type check uses `state` variable instead of `is_minimized`, potentially dropping minimized restore; monitor selection by saved rect may misplace windows on changed layouts.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-session-state.h`
- Purpose: Declares `MetaWaylandXdgSessionState` final GObject type.
- Important symbols/config: `META_TYPE_WAYLAND_XDG_SESSION_STATE`, forward typedef for toplevel state.
- Dependencies: `MetaSessionState` base type.
- Integration role: Type anchor used by session manager for typed session retrieval.
- Risks/study notes: None notable.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-session.c`
- Purpose: Implements per-client `xx_session_v1` object and per-toplevel session entries (`xx_toplevel_session_v1`), emitting GObject signals for manager orchestration.
- Important symbols/config: Signals (`destroyed`, `restore-toplevel`, `save-toplevel`, `remove-toplevel`, `delete`), toplevel name map, restore/add/remove protocol requests, restored event emission back to client.
- Dependencies: XDG shell toplevel/surface APIs, session-state name identity, window unmanaging signal.
- Integration role: Runtime bridge between protocol messages and session manager persistence/restore logic.
- Risks/study notes: Name uniqueness enforced per session; restore rejects already-initial-committed surfaces; lifetime coupling via `wl_resource` + refcounted toplevel session objects is delicate.

## `sources/desktop/mutter/src/wayland/meta-wayland-xdg-session.h`
- Purpose: Public API for creating and interacting with `MetaWaylandXdgSession`.
- Important symbols/config: Constructor, id getter, protocol event emitters (`created/replaced/restored`), client ownership check.
- Dependencies: Wayland client core types, session-state type.
- Integration role: Consumed by session-manager implementation as orchestration facade.
- Risks/study notes: Emitter functions assume valid live `session->resource`; caller lifecycle discipline required.

