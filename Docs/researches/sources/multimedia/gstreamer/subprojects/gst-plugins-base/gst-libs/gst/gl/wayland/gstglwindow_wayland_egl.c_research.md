# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/wayland/gstglwindow_wayland_egl.c

Source group: `group-024760-35a79af5e521`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/wayland/gstgldisplay_wayland.c`

- **Purpose:** Implements `GstGLDisplayWayland` (a `GstGLDisplay` subclass) that owns or wraps a Wayland `wl_display*`.
- **Important symbols/config:**
  - `G_DEFINE_TYPE_WITH_PRIVATE(..., GST_TYPE_GL_DISPLAY)` sets up the GObject type.
  - `gst_gl_display_wayland_new(name)` connects via `wl_display_connect`.
  - `gst_gl_display_wayland_new_with_display(display)` wraps an existing display and marks it as foreign.
  - `gst_gl_display_wayland_get_handle()` returns raw `wl_display*` as `guintptr`.
  - `finalize()` conditionally disconnects only when `foreign_display == FALSE`.
  - Explicit `g_object_set_data(object, "gst.gl.display.egl", NULL)` forces EGL teardown ordering before Wayland disconnect (bug workaround).
- **Dependencies:** GLib/GObject, GStreamer GL base classes, Wayland client API.
- **Integration role:** Base Wayland display provider consumed by Wayland GL window/context code; establishes handle-type identity `GST_GL_DISPLAY_TYPE_WAYLAND`.
- **Risks:** Lifetime/ownership mismatches if caller passes external `wl_display`; teardown ordering is subtle and historically bug-prone.
- **Study notes:** Track how `foreign_display` propagates through callers; check where `"gst.gl.display.egl"` key is set/used for full teardown chain.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/wayland/gstgldisplay_wayland.h`

- **Purpose:** Public struct/API definition for Wayland display backend.
- **Important symbols/config:**
  - Type macros (`GST_TYPE_GL_DISPLAY_WAYLAND`, casts/checks).
  - Public constructors: `gst_gl_display_wayland_new`, `gst_gl_display_wayland_new_with_display`.
  - Struct fields include `display`, `registry`, compositor/shell-related pointers; many marked `/* unset */`.
  - Private-ish state includes `foreign_display` and ABI padding.
- **Dependencies:** `<wayland-client.h>`, GStreamer GL headers, GLib type system.
- **Integration role:** ABI-facing contract for users/plugins that need to pass or inspect Wayland display-level handle.
- **Risks:** Public struct exposure with many internal pointers increases misuse risk; comments imply some fields are placeholders/legacy.
- **Study notes:** Compare this header with current usage in `.c` and window backend to identify dead/legacy fields (`registry/compositor/subcompositor/shell` here vs window-local copies).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/wayland/gstglwindow_wayland_egl.c`

- **Purpose:** Implements `GstGLWindowWaylandEGL`, handling Wayland surface lifecycle, input events, shell/XDG integration, and EGL window binding for GL rendering.
- **Important symbols/config:**
  - GObject type via `G_DEFINE_TYPE(..., GST_TYPE_GL_WINDOW)`.
  - Class vfuncs: `open/close/show/draw/get_display/get_window_handle/set_window_handle/set_render_rectangle/set_preferred_size`.
  - Registry discovery in `registry_handle_global()` binds `wl_compositor`, `wl_subcompositor`, `xdg_wm_base`, `wl_shell`, `wl_seat`.
  - Surface setup paths:
    - XDG: `create_xdg_surface_and_toplevel()`
    - Legacy wl-shell: `create_wl_shell_surface()`
    - Subsurface embedding when foreign parent surface is set.
  - Event flow:
    - Wayland pointer/seat listeners map to GStreamer mouse/scroll events.
    - XDG/wl-shell configure callbacks drive `window_resize`.
  - Threading model:
    - Uses `gst_gl_window_send_message(_async)` to run GL/surface operations on GL thread.
    - Creates dedicated `wl_event_queue` and wrapper proxy to avoid per-resource `wl_proxy_set_queue` races.
  - Cleanup in `close()` destroys listeners/resources and flushes display before source teardown to avoid leaked visible server-side surfaces.
- **Dependencies:** Wayland client + protocols (`xdg-shell`, `wl_shell`), `wayland-egl`, GLib main loop `GSource`, GStreamer GL window/context APIs.
- **Integration role:** Concrete Wayland/EGL window backend under GstGLWindow abstraction; bridges compositor events and GL buffer swaps.
- **Risks:**
  - Dual shell support (XDG + deprecated `wl_shell`) adds complexity and fallback edge cases.
  - Potential race/lifecycle bugs around async message dispatch vs close/destroy.
  - Hardcoded protocol bind versions (`wl_seat` v4, others v1) may limit features/compat behavior.
  - Some display cursor/shm fields are referenced but setup not shown here.
- **Study notes:** Verify where `cursor_theme/default_cursor/cursor_surface` are initialized; audit all `create_surfaces` call paths for repeated/desynced subsurface state.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/wayland/gstglwindow_wayland_egl.h`

- **Purpose:** Internal header defining `GstGLWindowWaylandEGL` structures and constructors.
- **Important symbols/config:**
  - Type macros for casting/checking.
  - `struct display` and `struct window` aggregate Wayland globals, input state, queue, shell/XDG objects, EGL native window, geometry, render rectangle.
  - Internal APIs: `gst_gl_window_wayland_egl_new()`, `gst_gl_window_wayland_egl_create_window()`.
- **Dependencies:** Wayland core/client, xdg-shell protocol header, wayland-egl, wayland-cursor, GStreamer GL.
- **Integration role:** Shared state contract for `.c` implementation; not intended as stable external API (`G_GNUC_INTERNAL` usage).
- **Risks:** Large mutable structs with many raw pointers increase teardown/order sensitivity.
- **Study notes:** Field naming mirrors runtime phases (global display objects vs per-window objects); useful map for debugging lifecycle leaks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/wayland/wayland.h`

- **Purpose:** Thin umbrella include for GL Wayland integration.
- **Important symbols/config:** Only includes `<gst/gl/gl.h>` and `<gst/gl/wayland/gstgldisplay_wayland.h>`.
- **Dependencies:** GStreamer GL + Wayland display header.
- **Integration role:** Convenience public entry point for consumers needing Wayland GL display types.
- **Risks:** Minimal; mainly include-surface management.
- **Study notes:** No logic here; track consumers to understand external API exposure.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/wayland/wayland_event_source.c`

- **Purpose:** Custom `GSource` that integrates Wayland event reading/dispatch into GLib main loop.
- **Important symbols/config:**
  - `WaylandEventSource` stores `wl_display`, optional `wl_event_queue`, poll fd, and `reading` state.
  - `prepare()` uses `wl_display_prepare_read(_queue)` and flushes.
  - `check()` reads events on `G_IO_IN`, otherwise cancels prepared read.
  - `dispatch()` dispatches pending events (queue-specific or global) then invokes optional callback.
  - `finalize()` cancels outstanding prepared read.
  - `wayland_event_source_new(display, queue)` wires fd from `wl_display_get_fd`, watches `G_IO_IN | G_IO_ERR`.
- **Dependencies:** GLib main-loop internals, Wayland client event API, GStreamer logging.
- **Integration role:** Critical glue used by Wayland GL window backend to process compositor/input events in the app main context.
- **Risks:** Error path currently uses `g_critical` on flush failure; `mask` field appears unused; incorrect read/dispatch ordering would deadlock or lose events.
- **Study notes:** Compare with upstream Wayland recommended read loop patterns; verify `G_IO_ERR` handling expectations in caller.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/wayland/wayland_event_source.h`

- **Purpose:** Header for creating the Wayland `GSource`.
- **Important symbols/config:** Declares `wayland_event_source_new(struct wl_display*, struct wl_event_queue*)`.
- **Dependencies:** GLib object headers, Wayland client headers.
- **Integration role:** Small API boundary consumed by Wayland window backend.
- **Risks:** Very small surface; no ownership/lifetime annotations in signature.
- **Study notes:** Caller must ensure `wl_display`/queue outlive the source and are destroyed after source teardown.

