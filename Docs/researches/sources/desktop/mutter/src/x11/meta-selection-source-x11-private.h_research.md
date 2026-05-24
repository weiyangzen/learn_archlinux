# Research: sources/desktop/mutter/src/x11/meta-selection-source-x11-private.h

Source group: `group-011722-39bf14f42f46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/x11/atomnames.h`
- **Purpose:** Central macro-driven registry of all X atoms Mutter uses, reused for enum/field/list generation by redefining `item(x)` at include sites.
- **Key symbols/config:** `item(...)` is required; `EWMH_ATOMS_ONLY` gates output to only `_NET_*` EWMH atoms. `WM_PROTOCOLS` is explicitly marked “MUST BE FIRST”.
- **Dependencies:** Consumed by code that interns atoms and by structures exposing `atom_*` fields.
- **Integration role:** Feeds both atom field declarations (`meta-x11-display-private.h`) and `_NET_SUPPORTED` publication (`meta-x11-display.c`).
- **Risks/study notes:** Comments call out historical “oddities” around some `_NET_*` atoms not being advertised; this is compatibility-sensitive.

## FILE: `sources/desktop/mutter/src/x11/events.c`
- **Purpose:** Main X11 event dispatcher and handler implementation for Mutter/Xwayland paths.
- **Key symbols/config:** Core entrypoint `meta_x11_display_handle_xevent()`; XI2 filtering via `get_input_event()` (virtual core IDs only); event-loop source setup via `meta_x11_display_init_events()/free_events()`.
- **Dependencies:** Xlib/XInput2/XSync/XDamage/XShape/XFixes/XKB, MetaDisplay/MetaWindow/MetaWorkspace, Xwayland manager, selection streams, startup notification.
- **Integration role:** Routes events through startup-notification, xwayland manager, selection subsystem, focus tracking, window lifecycle (map/unmap/reparent/configure), root EWMH client messages, sync alarms, shape updates, bell handling.
- **Risks:** Multiple documented protocol/workaround areas (`FIXME` focus tracking, timestamp gaps on destroy/unmap, selection MULTIPLE truncation assumption). Event ordering/serial logic is subtle and regression-prone.
- **Study notes:** Trace flow in order: `meta_x11_display_run_event_funcs` → startup/xwayland/selection fast paths → `handle_input_xevent` → `handle_other_xevent` → `process_selection_clear`.

## FILE: `sources/desktop/mutter/src/x11/events.h`
- **Purpose:** Public interface for X11 event source lifecycle.
- **Key symbols/config:** `meta_x11_display_init_events()`, `meta_x11_display_free_events()`.
- **Dependencies:** `MetaX11Display`.
- **Integration role:** Called by X11 display bring-up/teardown in `meta-x11-display.c`.
- **Risks/study notes:** Very thin API; behavior is entirely in `events.c`.

## FILE: `sources/desktop/mutter/src/x11/group-props.c`
- **Purpose:** Property reload framework for `MetaGroup` (group leader-based metadata).
- **Key symbols/config:** Hook table `MetaGroupPropHooks`; reload path `meta_group_reload_properties()`; currently `N_HOOKS=3` for `WM_CLIENT_MACHINE`, `_NET_WM_PID` (placeholder), `_NET_STARTUP_ID`.
- **Dependencies:** `meta_prop_get_values()/free_values()`, `MetaX11Display` atom fields, `MetaGroup` private state.
- **Integration role:** Used when group leader properties change (invoked from event/property handling path).
- **Risks:** Linear hook lookup; explicit `_NET_WM_PID` hook has no handlers (intentional placeholder). Hook count mismatch guarded by runtime `g_error()`.
- **Study notes:** Follow init/reload split: `init_*` prepares query type, `reload_*` mutates `MetaGroup`.

## FILE: `sources/desktop/mutter/src/x11/group-props.h`
- **Purpose:** Declarations for group property reload and hook-table lifecycle.
- **Key symbols/config:** `meta_group_reload_property/properties`, `meta_x11_display_init/free_group_prop_hooks`.
- **Dependencies:** `MetaGroup`, `MetaX11Display`, `Atom`.
- **Integration role:** Bridge between group subsystem and X11 display initialization.
- **Risks/study notes:** Header confirms group hooks are display-owned resources.

## FILE: `sources/desktop/mutter/src/x11/meta-selection-source-x11-private.h`
- **Purpose:** Private type/API for an X11-backed `MetaSelectionSource`.
- **Key symbols/config:** `MetaSelectionSourceX11` final type; async constructor `meta_selection_source_x11_new_async/new_finish`.
- **Dependencies:** Selection base class, X11 display internals, GIO async patterns.
- **Integration role:** Supplies clipboard/selection reads from X11 owners.
- **Risks/study notes:** Private header indicates callers are internal subsystems only.

## FILE: `sources/desktop/mutter/src/x11/meta-selection-source-x11.c`
- **Purpose:** Implements X11 selection source creation, MIME discovery, and async data reads.
- **Key symbols/config:** Queries `"TARGETS"` then converts atom list (`atoms_to_mimetypes`); read path remaps common text MIME requests to `STRING`/`UTF8_STRING` when available.
- **Dependencies:** X atom name lookup, `meta_x11_selection_input_stream_*`, GLib `GTask`, `GInputStream`.
- **Integration role:** Adapter between X11 selection protocol and generic `MetaSelectionSource` consumers.
- **Risks:** Fixed `MAX_MIMETYPE_SIZE` read cap; potential duplicate MIME entries (list prepend without dedup); relies on remote owner correctness.
- **Study notes:** Constructor is two-stage async: create source object, then resolve available targets before returning it.

## FILE: `sources/desktop/mutter/src/x11/meta-shadow-factory.c`
- **Purpose:** Generates and caches window shadow textures from shape regions, including blur and 9-slice paint logic.
- **Key symbols/config:** `MetaShadowFactory`, `MetaShadow`, `MetaShadowParams`, cache key `(shape,radius,top_fade)`; default class params table (`normal`, `dialog`, `menu`, etc.).
- **Dependencies:** Cogl textures/pipelines/framebuffer, `MtkRegion`, `MetaWindowShape`, GLib hash tables.
- **Integration role:** Compositor-side shadow rendering for X11 window visuals, with reuse across windows sharing invariant shape.
- **Risks:** CPU-heavy blur pipeline; memory spikes for large buffers; cache only for scalable cases; class params include `x_offset/y_offset` but this file primarily uses blur/top-fade and render opacity input.
- **Study notes:** Core algorithm is 3-pass box-blur approximation of Gaussian + buffer transpose optimization + optional top fade + 9-slice draw with clip-aware fast path.

## FILE: `sources/desktop/mutter/src/x11/meta-shadow-factory.h`
- **Purpose:** Public API for shadow factory and shadow objects.
- **Key symbols/config:** `MetaShadowParams`, `meta_shadow_factory_get_shadow()`, `meta_shadow_paint()`, `meta_shadow_get_bounds()`, boxed/refcounted `MetaShadow`.
- **Dependencies:** Clutter/Cogl, `MetaWindowShape`, region geometry types.
- **Integration role:** Contract for compositor code that needs shadow acquisition and painting.
- **Risks/study notes:** API exposes class-name/focused selection, so class naming consistency matters system-wide.

## FILE: `sources/desktop/mutter/src/x11/meta-startup-notification-x11.c`
- **Purpose:** X11 startup-notification integration (libstartup-notification) plus launcher startup ID generation.
- **Key symbols/config:** Built under `HAVE_STARTUP_NOTIFICATION`; wrapper type `MetaStartupSequenceX11`; monitor callback `meta_startup_notification_sn_event`; launch API `meta_x11_startup_notification_launch()`.
- **Dependencies:** libsn, GLib/GIO (`GAppInfo`, desktop app info), Mutter startup-notification core.
- **Integration role:** Tracks initiated/completed startup sequences and feeds them into Mutter’s startup feedback state; processes X events via `sn_display_process_event`.
- **Risks:** Conditional compilation can produce no-op behavior; includes runtime symbol workaround for libsn naming bug (`sn_launcher_context_set_application_id` vs typoed variant).
- **Study notes:** Maintains global display list to map libsn error traps back to `MetaDisplay`.

## FILE: `sources/desktop/mutter/src/x11/meta-startup-notification-x11.h`
- **Purpose:** Public declarations for X11 startup-notification lifecycle/event/launch APIs.
- **Key symbols/config:** `meta_x11_startup_notification_init/release/handle_xevent/launch`, `MetaStartupSequenceX11` type macro.
- **Dependencies:** GIO, X11 event type, startup-notification core types.
- **Integration role:** Used by display setup and event dispatcher.
- **Risks/study notes:** Behavior depends on build flag; callers should tolerate `FALSE`/`NULL` paths.

## FILE: `sources/desktop/mutter/src/x11/meta-sync-counter.c`
- **Purpose:** Implements `_NET_WM_SYNC_REQUEST_COUNTER` handling, sync alarms, request/timeout behavior, and `_NET_WM_FRAME_DRAWN/_TIMINGS` messaging.
- **Key symbols/config:** `MetaSyncCounter` lifecycle (`init/clear/set_counter`), alarm registration, `meta_sync_counter_send_request()`, `meta_sync_counter_update()`, frame queue helpers.
- **Dependencies:** XSync extension, compositor frame callbacks/counters, X11 client messages, window drag/resize logic.
- **Integration role:** Coordinates client-responsiveness-aware resize/update synchronization between WM/compositor and X11 clients.
- **Risks:** Timeout path disables sync for window after 1s; subtle serial/parity semantics in extended mode; frame queue correctness depends on compositor callback ordering.
- **Study notes:** Extended mode uses even counter values to queue frame accounting and can send timing offsets tied to high-res X server time conversion.

## FILE: `sources/desktop/mutter/src/x11/meta-sync-counter.h`
- **Purpose:** Defines `MetaSyncCounter` state and API surface.
- **Key symbols/config:** Counter IDs, serials, timeout/alarm IDs, frame list, flags (`extended_sync_request_counter`, `disabled`, `needs_frame_drawn`).
- **Dependencies:** X11/XSync, `MetaWindow`, `ClutterFrameInfo`.
- **Integration role:** Embedded per-window synchronization state used by X11 window/compositor code.
- **Risks/study notes:** Struct is mutable/shared across async paths (timeouts, event handling, frame completion), so lifecycle discipline is critical.

## FILE: `sources/desktop/mutter/src/x11/meta-window-shape.c`
- **Purpose:** Extracts a size-invariant “9-slice-like” window shape from regions for hashing/reuse.
- **Key symbols/config:** `meta_window_shape_new()`, `meta_window_shape_hash/equal`, border getters, `meta_window_shape_to_region(center_width, center_height)`.
- **Dependencies:** `MtkRegion` rectangle iteration and region union operations.
- **Integration role:** Key input for shadow caching/sharing in `meta-shadow-factory`.
- **Risks:** Shape normalization logic is intricate; correctness depends on iterator semantics and rectangle transforms.
- **Study notes:** Equality/hash are based on normalized rectangle geometry, not source-region identity.

## FILE: `sources/desktop/mutter/src/x11/meta-window-shape.h`
- **Purpose:** Public API for invariant window-shape objects.
- **Key symbols/config:** Boxed type registration, refcount APIs, hash/equal helpers, border query, region reconstruction.
- **Dependencies:** GLib object system and common region types.
- **Integration role:** Shared abstraction for render/compositor subsystems needing size-independent shape keys.
- **Risks/study notes:** Designed explicitly for hash-table keys; callers should avoid mutability assumptions.

## FILE: `sources/desktop/mutter/src/x11/meta-x11-display-private.h`
- **Purpose:** Private definition of `MetaX11Display` and internal X11 display APIs.
- **Key symbols/config:** Large state struct with atom fields generated from `atomnames.h`, focus/selection/extension/alarm/window maps, event filters, startup notification pointer, capability flags/macros (`META_X11_DISPLAY_HAS_*`).
- **Dependencies:** Core display internals, X11/XSync, startup-notification, selection, stack tracking.
- **Integration role:** Central shared state for all X11 modules (`events`, `window`, `selection`, `startup`, `sync`).
- **Risks:** High coupling and lifetime complexity; many subsystems read/write this struct directly.
- **Study notes:** Helpful map for where fields are “owned” (comments indicate manager modules for hooks/groups/etc.).

## FILE: `sources/desktop/mutter/src/x11/meta-x11-display.c`
- **Purpose:** Construction, initialization, runtime utilities, and teardown for the X11 display backend object.
- **Key symbols/config:** `meta_x11_display_new()` and disposal path; extension probing (`XSync`, `Shape`, `Composite`, `XFixes`, `XI2`); atom interning from `atomnames.h`; ownership of WM/compositor selections (`WM_Sn`, `_NET_WM_CM_Sn`); root hints publication.
- **Dependencies:** Xlib + multiple X extensions, Meta backend/context/workspace/prefs, event subsystem, startup-notification, selection, frame client process, DBus API.
- **Integration role:** Bootstraps all X11-facing behavior (event masks, no-focus window, guard window, workspace/workarea hints, focus synchronization, cursor theme sync, monitor/layout mapping).
- **Risks:** Startup failure modes around selection ownership/compositor conflicts; teardown ordering is delicate; many side effects on root properties and X server state.
- **Study notes:** Read alongside `events.c` and `meta-x11-display-private.h`: this file initializes the state machine that `events.c` later drives.

