# Research: sources/desktop/mutter/src/frames/meta-window-tracker.c

Source group: `group-011647-a54c88c6d445`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/frames/main.c`
- **Purpose:** Entry point for `mutter-x11-frames`; initializes GTK/X11 runtime, optional libadwaita integration, window tracking loop, and process shutdown behavior.
- **Important symbols/configuration:** `should_load_libadwaita()`, `load_libadwaita()`, `meta_frames_client_should_monitor_color_scheme()`, `MUTTER_FRAMES_PLATFORM_LIBRARY`, `XDG_CURRENT_DESKTOP`, forced `GSK_RENDERER=cairo`, forced `x11` backend, `XFixesSetClientDisconnectMode(...Terminate)`.
- **Dependencies:** GTK4/GDK X11, GLib main loop + UNIX signal helpers, `GModule`, XFixes, internal `MetaWindowTracker`.
- **Integration role:** Bootstraps the framing sidecar process and hands ongoing behavior to `MetaWindowTracker`; exposes color-scheme monitoring toggle used by tracker.
- **Risks:** Hard exit on SIGTERM (`exit(0)`) skips structured teardown; dynamic `libadwaita-1.so.0` loading is best-effort and silent on failure; runtime behavior depends on environment variables.
- **Study notes:** This file defines the process-level policy knobs (backend/renderer/theme-monitoring). Start here when debugging startup/runtime mode differences.

### `sources/desktop/mutter/src/frames/meson.build`
- **Purpose:** Build definition for the `mutter-x11-frames` executable.
- **Important symbols/configuration:** `x11_frames_sources`, executable target `mutter-x11-frames`, `-DG_LOG_DOMAIN="mutter-x11-frames"`, install to `libexecdir`.
- **Dependencies:** `gtk4_dep`, `x11_dep`, `xfixes_dep`, `xi_dep`, `gmodule_no_export_dep`, `gsettings_desktop_schemas_dep`.
- **Integration role:** Wires all frame-related sources into one helper binary used by Mutter for X11 SSD framing.
- **Risks:** Missing/incorrect dependency versions will break runtime features (XInput/XFixes/theme settings).
- **Study notes:** Confirms this component is a separate installed helper, not a static-internal library.

### `sources/desktop/mutter/src/frames/meta-frame-content.c`
- **Purpose:** Minimal `GtkWidget` wrapper holding the client X11 `Window` ID being framed.
- **Important symbols/configuration:** `MetaFrameContent`, construct-only `xwindow` property (`PROP_XWINDOW`), `meta_frame_content_get_window()`, `measure` returns `1x1`.
- **Dependencies:** GTK object/type system, Xlib `Window`.
- **Integration role:** Lets `MetaFrame` store/retrieve target client XID through GTK widget composition.
- **Risks:** No validation of `Window` value; intentionally trivial sizing can surprise if reused outside current container assumptions.
- **Study notes:** This is a data-carrying widget, not visual content rendering.

### `sources/desktop/mutter/src/frames/meta-frame-content.h`
- **Purpose:** Public type/API declaration for `MetaFrameContent`.
- **Important symbols/configuration:** `META_TYPE_FRAME_CONTENT`, `meta_frame_content_new(Window)`, `meta_frame_content_get_window()`.
- **Dependencies:** GTK headers, Xlib.
- **Integration role:** Shared contract used by `meta-frame.c` for accessing client XIDs.
- **Risks:** API is narrow; callers must ensure valid lifetime/ownership of X window externally.
- **Study notes:** Useful for understanding how frame-to-client mapping is represented in-widget.

### `sources/desktop/mutter/src/frames/meta-frame-header.c`
- **Purpose:** Custom titlebar container widget wrapping a `GtkHeaderBar` with specific CSS classes and custom allocation behavior.
- **Important symbols/configuration:** `MetaFrameHeader`, `dispose` unparents child, `measure` delegates vertical sizing to child, `size_allocate` supports horizontal “shrunk” positioning, CSS classes `titlebar`/`default-decoration`.
- **Dependencies:** GTK widget lifecycle/layout APIs.
- **Integration role:** Provides consistent SSD titlebar node for `MetaFrame`.
- **Risks:** Assumes exactly one child exists; no null-check before `gtk_widget_measure()` in vertical path could fault if child invariant breaks.
- **Study notes:** Layout logic intentionally preserves minimum header width even when frame is narrower.

### `sources/desktop/mutter/src/frames/meta-frame-header.h`
- **Purpose:** Public declaration for `MetaFrameHeader`.
- **Important symbols/configuration:** `META_TYPE_FRAME_HEADER`, `meta_frame_header_new()`.
- **Dependencies:** GTK.
- **Integration role:** Consumed by `meta-frame.c` when attaching custom titlebar.
- **Risks:** None significant in header itself.
- **Study notes:** Keeps frame-titlebar abstraction separate from main frame logic.

### `sources/desktop/mutter/src/frames/meta-frame.c`
- **Purpose:** Core SSD frame window implementation (`GtkWindow`) around X11 client windows, including title sync, hints sync, close handling, fullscreen/extents, and property-event reaction.
- **Important symbols/configuration:** `MetaFrame`, atoms for `_NET_WM_VISIBLE_NAME`, `_NET_WM_NAME`, `_MOTIF_WM_HINTS`, `_NET_WM_STATE(_FULLSCREEN)`, `_MUTTER_FRAME_EXTENTS`, `_MUTTER_FRAME_FOR`; `meta_frame_new()`, `meta_frame_handle_xevent()`, `on_frame_close_request()`, `update_extents()`.
- **Dependencies:** GTK/GDK X11, Xlib/Xatom, internal `MetaFrameHeader` + `MetaFrameContent`.
- **Integration role:** Per-client frame object created by `MetaWindowTracker`; translates X11 properties/hints into GTK window behavior and exposes frame metadata back to compositor/client ecosystem.
- **Risks:** `frame_sync_net_wm_name()` clears `net_wm_visible_name` instead of `net_wm_name` (likely bug/leak/incorrect state interaction); `frame_sync_wm_name()` overwrites `wm_name` without freeing previous value; close request sends `WM_DELETE_WINDOW` with timestamp `0` (`FIXME`); extents right/bottom explicitly marked broken; many X11 calls rely on deprecated GDK X11 APIs and trap-based error handling.
- **Study notes:** This file is the behavioral center for frame semantics; track property handlers first when debugging title/buttons/resizability mismatches.

### `sources/desktop/mutter/src/frames/meta-frame.h`
- **Purpose:** Public API for `MetaFrame`.
- **Important symbols/configuration:** `META_TYPE_FRAME`, `meta_frame_new(Window)`, `meta_frame_handle_xevent(...)`.
- **Dependencies:** GTK, Xlib.
- **Integration role:** Used by window tracker to create/manage per-window frames and forward relevant X events.
- **Risks:** Caller must route correct X events/windows for consistent sync.
- **Study notes:** API intentionally small; most logic is event-driven inside implementation.

### `sources/desktop/mutter/src/frames/meta-frames-client.h`
- **Purpose:** Small shared interface exposing whether color-scheme monitoring should be active.
- **Important symbols/configuration:** `meta_frames_client_should_monitor_color_scheme()`.
- **Dependencies:** GLib boolean type.
- **Integration role:** Bridge between `main.c` startup/libadwaita decision and `MetaWindowTracker` theme-setting behavior.
- **Risks:** Global-process policy surface; any future callers inherit its implicit startup-state coupling.
- **Study notes:** Added copyright year (`2025`) suggests newer cross-file coordination point.

### `sources/desktop/mutter/src/frames/meta-window-tracker.c`
- **Purpose:** Watches X11 root/window events, decides which client windows need SSD frames, creates/removes frames, forwards property events, and manages color-scheme sync.
- **Important symbols/configuration:** `MetaWindowTracker` fields (`display`, `frames`, `client_windows`, `interface_settings`, `xinput_opcode`); `set_up_frame()`, `listen_set_up_frame()`, `remove_frame()`, `on_xevent()`, `query_xi_extension()`, `update_color_scheme()`.
- **Dependencies:** GObject, GSettings (`org.gnome.desktop.interface` + `color-scheme`), GTK/GDK X11, Xlib, XInput2, internal `MetaFrame` and `meta_frames_client_should_monitor_color_scheme()`.
- **Integration role:** Runtime orchestrator for the whole helper process; owns frame lifecycle and X event integration.
- **Risks:** Heavy reliance on low-level X11 event/property correctness; `_MUTTER_NEEDS_FRAME` protocol mismatch breaks framing; potential event-order races during create/configure/destroy transitions; uses deprecated GDK X11 APIs; no explicit `XGetWindowProperty` success check in `listen_set_up_frame()` beyond error trap.
- **Study notes:** Two hash tables maintain bidirectional lookup (`xframe -> frame`, `xclient -> frame`), which is key to understanding event routing and cleanup behavior.

### `sources/desktop/mutter/src/frames/meta-window-tracker.h`
- **Purpose:** Public declaration for window tracker object.
- **Important symbols/configuration:** `META_TYPE_WINDOW_TRACKER`, `meta_window_tracker_new(GdkDisplay*)`.
- **Dependencies:** GTK, Xlib, GObject typing macros.
- **Integration role:** Constructed in `main.c`; encapsulates all ongoing tracking logic.
- **Risks:** Construction requires valid X11-backed `GdkDisplay`; wrong backend setup upstream causes failure modes here.
- **Study notes:** Entry API is minimal by design; behavior is entirely side-effect/event based after construction.

