# Research: sources/desktop/mutter/src/core/meta-workspace-manager-private.h

Source group: `group-011645-752006088a08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/core/meta-workspace-manager-private.h`
- **Purpose:** Private definition/API for workspace lifecycle, layout, switching, and desktop-show state.
- **Important symbols/config:** `_MetaWorkspaceManager` fields (`workspaces`, `active_workspace`, layout fields, `workspace_layout_overridden`), `MetaWorkspaceLayout`, and internal ops like `meta_workspace_manager_update_num_workspaces()`.
- **Dependencies:** GLib/GObject, `MetaDisplay`, `MetaWorkspace`, `MetaWindow`, motion/layout enums.
- **Integration role:** Core contract used by workspace manager implementation and other core display/workspace code.
- **Risks:** Layout override flag can suppress external layout updates; callers must free `MetaWorkspaceLayout.grid` via `meta_workspace_manager_free_workspace_layout()`.
- **Study notes:** Treat this as the authoritative private state map for workspace behavior.

### `sources/desktop/mutter/src/core/meta-workspace-manager.c`
- **Purpose:** Implements workspace manager object, signals/properties, workspace count/layout management, and desktop show/unshow behavior.
- **Important symbols/config:** Signals (`workspace-added/removed/switched`, `workspaces-reordered`, `active-workspace-changed`, `showing-desktop-changed`), properties (`layout-columns`, `layout-rows`, `n-workspaces`), layout calculator, prefs listener.
- **Dependencies:** `meta_prefs_*`, `MetaWorkspace` ops (activate/remove/relocate/index), display workarea recalculation, window queue/focus logic.
- **Integration role:** Bridge between user/system prefs, EWMH-style layout semantics, and live workspace/window behavior.
- **Risks:** Reordering/removal must keep indices/signals coherent; active workspace edge cases on shrink/remove are sensitive; layout override intentionally blocks subsequent external updates.
- **Study notes:** Trace flows: prefs change -> `update_num_workspaces`; workspace switch/remove -> signals + index recalculation; layout math handles ragged grids with `-1` cells.

### `sources/desktop/mutter/src/core/mutter.c`
- **Purpose:** Main executable entrypoint for Mutter runtime lifecycle.
- **Important symbols/config:** CLI options (`--version`, `--mutter-plugin`, optional command), `MetaContext` configure/setup/start/run phases, SIGPIPE/SIGXFSZ ignore, SIGTERM termination.
- **Dependencies:** `MetaContext`, backend/monitor manager, GLib spawn/child-watch APIs.
- **Integration role:** Bootstraps compositor/session, optionally launches a child command once logical monitors are ready, and terminates on child exit status.
- **Risks:** Child command startup is delayed until monitor topology exists; nonzero child exit force-terminates context with error.
- **Study notes:** Understand startup sequence: configure -> setup -> start -> notify_ready -> optional child spawn -> main loop.

### `sources/desktop/mutter/src/core/place.c`
- **Purpose:** Window placement engine (initial geometry decisions for normal/dialog/splash windows).
- **Important symbols/config:** Cascade constants (`CASCADE_FUZZ`, `CASCADE_INTERVAL`), algorithms (`find_first_fit`, `find_next_cascade`, `find_most_freespace`), anchor/gravity placement, focus-obscuring avoidance, automaximize threshold path.
- **Dependencies:** `MetaWindow` geometry/workarea APIs, monitor/backend selection, prefs (`center-new-windows`, `disable-workarounds`, `auto-maximize`), optional X11 same-application check.
- **Integration role:** Converts placement policy + hints + current visible windows into final `new_x/new_y`.
- **Risks:** Complex branching around USER/PROGRAM position hints and workaround mode; overlap avoidance for modal dialogs depends on focus state and app identity; brute-force fit is heuristic, not optimal packing.
- **Study notes:** Read `meta_window_place()` top-down; most behavior toggles come from window type + prefs + focus/transient context.

### `sources/desktop/mutter/src/core/place.h`
- **Purpose:** Public core declarations for placement rule processing and full placement.
- **Important symbols/config:** `meta_window_process_placement()`, `meta_window_place()`.
- **Dependencies:** `window-private.h` types (`MetaWindow`, `MetaPlacementRule`, `MetaPlaceFlag`).
- **Integration role:** Narrow API boundary for callers needing geometry placement computation.
- **Risks:** Callers must provide consistent width/height and initial coordinates/flags.
- **Study notes:** Use this header to map where placement is invoked from window-manage flows.

### `sources/desktop/mutter/src/core/prefs-private.h`
- **Purpose:** Private initialization hook for preference subsystem.
- **Important symbols/config:** `meta_prefs_init()`.
- **Dependencies:** Implemented in `prefs.c`.
- **Integration role:** Startup-time init entrypoint wiring GSettings listeners and initial cache values.
- **Risks:** Must run before preference getters are relied on.
- **Study notes:** Minimal header; real behavior is in `prefs.c`.

### `sources/desktop/mutter/src/core/prefs.c`
- **Purpose:** Central preference backend: GSettings schema binding, cached values, keybinding registry, listener notification.
- **Important symbols/config:** Schema/key tables (`SCHEMA_*`, `KEY_*`), typed preference arrays (`preferences_bool/int/string/...`), change queue (`queue_changed` + idle dispatch), keybinding map (`key_bindings`), special parsers (`button_layout_handler`, overlay/locate key handlers).
- **Dependencies:** GLib/GIO GSettings, Clutter RTL direction, accelerator parsing, keybinding internals, plugin manager headers.
- **Integration role:** Single source of truth for runtime WM prefs consumed by workspace, placement, input, visuals, etc.
- **Risks:** Global mutable state and async idle notifications can create ordering/reentrancy sensitivity; malformed settings handled defensively but may silently keep old state; button layout parsing/inversion is intricate.
- **Study notes:** Focus on three paths: init snapshot, per-key update dispatch by GVariant type, and listener emission dedup via `changes` list.

### `sources/desktop/mutter/src/core/stack-tracker.c`
- **Purpose:** Tracks real/predicted root-window stacking (X11 + Wayland IDs) for compositor synchronization.
- **Important symbols/config:** `verified_stack`, `unverified_predictions`, `predicted_stack`; stack ops (`ADD/REMOVE/RAISE_ABOVE/LOWER_BELOW`); apply flags (`NO_RESTACK_X_WINDOWS`, `IGNORE_NOOP_X_RESTACK`); sync-later mechanism.
- **Dependencies:** `MetaStack` changed signal, compositor laters/sync API, display lookup helpers, X11 events/XConfigureWindow when Xwayland enabled.
- **Integration role:** Reconciles desired managed order with asynchronous X server events, then publishes compositable `MetaWindow` stack order.
- **Risks:** Correctness depends on serial handling and op queue pruning; mixed X11/Wayland restack semantics are subtle; stale prediction invalidation must happen on event reconciliation.
- **Study notes:** Core model is “verified + queued ops => predicted”; read `stack_tracker_event_received()` and `meta_stack_tracker_sync_stack()` together.

### `sources/desktop/mutter/src/core/stack-tracker.h`
- **Purpose:** Interface for stack tracker lifecycle, prediction recording, restacking, and X event feeding.
- **Important symbols/config:** `meta_stack_tracker_restack_managed()`, `meta_stack_tracker_restack_at_bottom()`, `meta_stack_tracker_get_stack()`, event handlers under `HAVE_XWAYLAND`.
- **Dependencies:** Xlib types conditionally, display/window/core util headers.
- **Integration role:** Contract between stack management/X event handling and compositor sync.
- **Risks:** `get_stack()` returns internal array pointer semantics; consumers must treat as transient.
- **Study notes:** Header mirrors the two responsibilities: record/apply operations and expose current computed order.

### `sources/desktop/mutter/src/core/stack.c`
- **Purpose:** Maintains managed-window stacking model (layers + per-window stack positions + transient constraints).
- **Important symbols/config:** GObject `MetaStack`, signals (`changed`, `window-added`, `window-removed`), flags (`need_resort`, `need_relayer`, `need_constrain`), constraint graph machinery (`Constraint`, `create_constraints`, `apply_constraints`).
- **Dependencies:** Workspace manager (tile-match updates), window layer calculations, transient/group relations, optional X11 group APIs.
- **Integration role:** Authoritative internal ordering for managed windows; drives tracker restacks via “changed” signal.
- **Risks:** Constraint graph/cycles and stack-position mutation are fragile areas; freeze/thaw misuse can hide updates; every move can trigger expensive resort/constraint passes.
- **Study notes:** Distinguish concepts: `stack_position` is global ordering token, `layer` overrides display stacking priority, and `ensure_sorted()` is canonicalization pipeline.

### `sources/desktop/mutter/src/core/stack.h`
- **Purpose:** Public API/docs for managed stack operations and `MetaStack` structure.
- **Important symbols/config:** Add/remove/raise/lower/freeze/thaw/list/get-above-below/top, `meta_window_set_stack_position()`, update hooks.
- **Dependencies:** `MetaDisplay`, `MetaWindow`, `MetaWorkspace`.
- **Integration role:** Defines window-manager-side stack semantics consumed throughout core.
- **Risks:** API permits position-based movement without exposing total count directly; misuse can violate preconditions.
- **Study notes:** Header comments explain core invariant: sort by `layer`, then `stack_position`.

### `sources/desktop/mutter/src/core/startup-notification-private.h`
- **Purpose:** Private startup-notification interfaces for sequence tracking.
- **Important symbols/config:** `MetaStartupSequenceClass.complete` virtual signal hook; add/remove/lookup sequence APIs; pending-sequence query.
- **Dependencies:** `MetaDisplay`, public startup-notification types.
- **Integration role:** Internal management surface used to track app launch feedback state.
- **Risks:** Lifecycle correctness depends on pairing add/remove and object refs.
- **Study notes:** Use with `startup-notification.c` to follow timeout/completion flow.

### `sources/desktop/mutter/src/core/startup-notification.c`
- **Purpose:** Implements startup sequence objects and manager with timeout-driven cleanup/completion.
- **Important symbols/config:** `STARTUP_TIMEOUT_MS` (15s), `MetaStartupNotification.startup_sequences`, periodic timeout source, sequence properties (`id`, `timestamp`, `application-id`, `wmclass`, `workspace`, etc.), signals (`changed`, `complete`, `timeout`).
- **Dependencies:** GLib object/signals/timers, display integration, launch context type.
- **Integration role:** Provides compositor/session-visible launch state tracking (pending app startups, timeout fallback).
- **Risks:** Timeout uses polling every second and monotonic time math; incorrect timestamps or missing remove can leak pending state; emits change signals on add/remove/complete transitions.
- **Study notes:** Key control points are `add_sequence()`, `startup_sequence_timeout()`, and `remove_sequence()` reference/signal management.

### `sources/desktop/mutter/src/core/util-private.h`
- **Purpose:** Private utility declarations/macros shared across core.
- **Important symbols/config:** `META_EXPORT_TEST`, debug init/toggle, random ID generation, `meta_timeval_to_microseconds()`, `META_CONTAINER_OF`, `meta_encode_hex()`.
- **Dependencies:** GLib i18n/common/meta util headers, `sys/time.h`.
- **Integration role:** Low-level helpers for diagnostics, testing visibility, and common data ops.
- **Risks:** `META_CONTAINER_OF` assumes correct member/type pairing.
- **Study notes:** Small but widely included; defines conventions used in many core files.

### `sources/desktop/mutter/src/core/util.c`
- **Purpose:** Core utility implementations for debug topics/logging, fatal/bug exits, async byte reads, misc helpers.
- **Important symbols/config:** Debug topic tables (`MUTTER_DEBUG`, `MUTTER_DEBUG_PAINT` parsing), verbose topic bitmask, `meta_bug/meta_fatal/meta_exit`, async read pipeline (`meta_read_bytes*`), paint debug flags, `meta_encode_hex`.
- **Dependencies:** GLib/GIO threading and streams, optional `prctl`, Clutter/Cogl/meta runtime.
- **Integration role:** Shared infrastructure for diagnostics and utility behavior across compositor/window-manager subsystems.
- **Risks:** `meta_bug()` aborts process; environment-driven debug behavior changes logging and dumpability; async read duplicates FD and expects robust caller-side lifecycle/error handling.
- **Study notes:** Start with `meta_init_debug_utils()` to see runtime debug controls, then `meta_topic` consumers across modules.

