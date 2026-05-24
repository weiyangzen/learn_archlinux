# Research: sources/desktop/mutter/src/wayland/meta-wayland-xdg-toplevel-tag.h

Source group: `group-011719-8f8a3908f928`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/wayland/meta-wayland-xdg-shell.c`
- **Purpose:** Full server-side implementation of `xdg_wm_base`, `xdg_surface`, `xdg_toplevel`, `xdg_popup`, and `xdg_positioner` for Mutter’s Wayland compositor.
- **Important symbols/configuration:** `MetaWaylandXdgSurface` base class; concrete `MetaWaylandXdgToplevel` and `MetaWaylandXdgPopup`; `MetaWaylandXdgSurfaceConstructor` (two-step role construction); `MetaWaylandXdgPositioner`; protocol interfaces (`meta_wayland_xdg_*_interface`); `META_XDG_WM_BASE_VERSION`.
- **Dependencies:** Core window management (`MetaWindow`, `meta_window_wayland_*`), surface/transaction subsystems (`MetaWaylandSurfaceState`, `MetaWaylandTransaction`), popup/grab machinery (`MetaWaylandPopupGrab`), monitor/output scale handling, generated `xdg-shell-server-protocol.h`.
- **Integration role:** Converts protocol requests into Mutter window operations (move/resize/maximize/fullscreen/minimize), sends configure/state/capabilities, enforces popup-parent and grab rules, and coordinates geometry/serial flow with `MetaWindowWayland`.
- **Risks:** High state-machine complexity (configure/ack/commit ordering), frequent hard protocol errors (`wl_resource_post_error`) that terminate buggy clients, and subtle scale/geometry conversions (logical vs buffer space) can cause regressions.
- **Study notes:** Focus on lifecycle checkpoints: constructor -> role assignment -> first configure -> ack/commit -> reset; and popup flow: setup/grab/placement/reposition/dismiss with topmost-popup validation.

### `sources/desktop/mutter/src/wayland/meta-wayland-xdg-shell.h`
- **Purpose:** Public type/API declarations for xdg-shell integration in Mutter.
- **Important symbols/configuration:** `MetaWaylandXdgSurfaceClass` virtual hooks (`shell_client_destroyed`, `reset`), final types `MetaWaylandXdgToplevel`/`MetaWaylandXdgPopup`, helpers like `meta_wayland_xdg_surface_get_window_geometry()`.
- **Dependencies:** Inherits from `MetaWaylandShellSurface`.
- **Integration role:** Defines extensibility points used by `meta-wayland-xdg-shell.c` and other Wayland window code.
- **Risks:** ABI/API changes here ripple across role/shell-surface implementations.
- **Study notes:** Useful as the contract map before reading the large `.c` implementation.

### `sources/desktop/mutter/src/wayland/meta-wayland-xdg-toplevel-tag.c`
- **Purpose:** Implements `xdg_toplevel_tag_manager_v1` protocol handling.
- **Important symbols/configuration:** `xdg_toplevel_tag_manager_set_toplevel_tag()` calls `meta_window_set_tag(window, tag)`; global bound at `META_XDG_TOPLEVEL_TAG_V1_VERSION`.
- **Dependencies:** `MetaWaylandXdgToplevel` from xdg-shell, generated `xdg-toplevel-tag-v1-server-protocol.h`.
- **Integration role:** Lightweight extension protocol attaching metadata tags to toplevel windows.
- **Risks:** Minimal validation (e.g., relies on valid toplevel resource/user data); tag-description request is intentionally ignored.
- **Study notes:** Small surface area; mostly protocol plumbing.

### `sources/desktop/mutter/src/wayland/meta-wayland-xdg-toplevel-tag.h`
- **Purpose:** Header exposing xdg-toplevel-tag global init entrypoint.
- **Important symbols/configuration:** `meta_wayland_xdg_toplevel_tag_init(MetaWaylandCompositor*)`.
- **Dependencies:** `meta-wayland-types.h`.
- **Integration role:** Lets compositor bootstrap include the extension.
- **Risks:** None notable beyond init ordering.
- **Study notes:** Straightforward declaration-only file.

### `sources/desktop/mutter/src/wayland/meta-wayland.c`
- **Purpose:** Core Wayland compositor runtime for Mutter (display/event loop setup, protocol globals registration, frame callback scheduling, focus sync, shutdown, environment export).
- **Important symbols/configuration:** `MetaWaylandCompositor`; event `GSource` types (`WaylandEventSource`, `FrameCallbackSource`); init chain in `meta_wayland_compositor_new()`; feature gating via `HAVE_XWAYLAND`, `HAVE_NATIVE_BACKEND`, `HAVE_TIMERFD`.
- **Dependencies:** Nearly all Wayland protocol modules, Clutter stage lifecycle, backend/renderer/EGL, transaction/presentation-time systems, optional Xwayland integration.
- **Integration role:** System orchestrator that wires protocol modules (including xdg-shell/tag), drives client dispatch, coordinates frame callbacks/timed transactions/barrier surfaces, and exposes compositor-level APIs used by window/surface code.
- **Risks:** Init/finalize ordering bugs, compile-time feature matrix complexity, and timing-sensitive behavior in frame callbacks and timed transaction unblocking.
- **Study notes:** Read `meta_wayland_compositor_new()` for dependency graph and `on_before_update`/`on_after_update` for frame/timing behavior.

### `sources/desktop/mutter/src/wayland/meta-wayland.h`
- **Purpose:** Public compositor API for Wayland subsystem access and utility helpers.
- **Important symbols/configuration:** Creation/shutdown/event APIs, frame/presentation/timed-transaction lists, focus/cursor/current-window helpers, serial comparison helper `meta_wayland_compositor_serial_is_later()`.
- **Dependencies:** Core context/types, Wayland types, Clutter.
- **Integration role:** Shared interface consumed by many modules that need compositor services.
- **Risks:** API misuse can break subtle serial/timing semantics.
- **Study notes:** Good index of “what services the compositor exports.”

### `sources/desktop/mutter/src/wayland/meta-window-wayland.c`
- **Purpose:** `MetaWindowWayland` implementation bridging Wayland surface state/configure protocol to Mutter window model and move/resize logic.
- **Important symbols/configuration:** Pending configure queue (`pending_configurations`), `last_sent_configuration`/`last_acked_configuration`, geometry scaling (`geometry_scale`), `meta_window_wayland_finish_move_resize()`, min/max size translation, placement rule handling, monitor-scale migration logic.
- **Dependencies:** `MetaWaylandSurface`, `MetaWaylandWindowConfiguration`, compositor drag subsystem, constraints/placement logic, monitor/backend scaling behavior.
- **Integration role:** Central handshake point between xdg-shell configure/ack and actual window geometry/state mutation in compositor.
- **Risks:** Very high: ack-serial ordering, drag/unmaximize special cases, logical<->physical scale conversion, and fallback handling for buggy clients can produce geometry regressions.
- **Study notes:** Trace three paths: configure emission, ack acquisition (`acquire_acked_configuration()`), and finish-move-resize application.

### `sources/desktop/mutter/src/wayland/meta-window-wayland.h`
- **Purpose:** Public API for `MetaWindowWayland`.
- **Important symbols/configuration:** constructors, configure/finish-resize APIs, geometry scale getters, placement rule APIs, size hint APIs, configuration peek/pending serial helpers.
- **Dependencies:** `MetaWindow`, Wayland types/configuration structs.
- **Integration role:** Contract used by xdg-shell and other Wayland internals to drive window state.
- **Risks:** Interface changes affect multiple protocol handlers.
- **Study notes:** Use as call map when navigating xdg-shell/window interactions.

### `sources/desktop/mutter/src/wayland/meta-window-xwayland.c`
- **Purpose:** `MetaWindowXwayland` specialization for X11 clients running via Xwayland on Wayland.
- **Important symbols/configuration:** fullscreen randr emulation workaround (`_XWAYLAND_RANDR_EMU_MONITOR_RECTS`), commit freeze/thaw via `_XWAYLAND_ALLOW_COMMITS`, protocol-stage coordinate conversions with effective Xwayland scale and viewport adjustments, `meta_window_xwayland_viewport_changed()`.
- **Dependencies:** X11 atoms/properties, MetaWindowX11 internals, Wayland compositor and surface viewport state, Xwayland manager scale APIs.
- **Integration role:** Ensures X11 semantics remain usable under Wayland, especially scaling/fullscreen and commit control behavior.
- **Risks:** Property-driven behavior can be brittle across Xwayland versions; conversion/rounding and overflow handling can cause off-by-one/placement issues; freeze counter misuse could stall commits.
- **Study notes:** Key mental model is “X11 protocol coordinates != Wayland stage coordinates,” with extra viewport scaling layer.

### `sources/desktop/mutter/src/wayland/meta-window-xwayland.h`
- **Purpose:** Header for Xwayland-specific window type and utility hooks.
- **Important symbols/configuration:** `MetaWindowXwayland` type, `meta_window_xwayland_set_surface()`, `meta_window_xwayland_viewport_changed()`.
- **Dependencies:** X11 window base classes, Wayland surface type.
- **Integration role:** Minimal API surface for wiring Xwayland window-to-surface behavior.
- **Risks:** Low; mostly declarations.
- **Study notes:** Companion to the `.c` implementation for bridge-specific behaviors.

### `sources/desktop/mutter/src/wayland/meta-xwayland-dnd-private.h`
- **Purpose:** Private declaration for Xwayland DnD data source type.
- **Important symbols/configuration:** `MetaWaylandDataSourceXWayland` GObject type declaration.
- **Dependencies:** Inherits from `MetaWaylandDataSource`.
- **Integration role:** Type anchor used by Xwayland drag-and-drop path elsewhere in codebase.
- **Risks:** None in this file alone; behavior lives in implementation not shown.
- **Study notes:** This header is a marker for private DnD specialization, not logic.

