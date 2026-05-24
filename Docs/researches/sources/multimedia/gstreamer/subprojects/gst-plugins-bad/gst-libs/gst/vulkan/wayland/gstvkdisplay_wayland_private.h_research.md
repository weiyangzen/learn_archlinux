# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/gstvkdisplay_wayland_private.h

Source group: `group-024419-062544d3bf78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/gstvkdisplay_wayland.c`
- Purpose: Implements `GstVulkanDisplayWayland` (Wayland-backed `GstVulkanDisplay`) lifecycle, registry discovery, and event-loop integration.
- Important symbols/configuration: `G_DEFINE_TYPE_WITH_CODE`, `_connect_listeners()`, `registry_handle_global()`, `gst_vulkan_display_wayland_new()`, `gst_vulkan_display_wayland_new_with_display()`, `gst_vulkan_display_wayland_roundtrip_async()`, private `xdg_wm_base` listener (`ping`/`pong`).
- Dependencies: GObject/GStreamer Vulkan base classes, Wayland client APIs (`wl_display`, `wl_registry`, `wl_compositor`, `wl_shell`, `xdg_wm_base`), custom `wayland_event_source`.
- Integration role: Discovers compositor/shell globals via registry roundtrip, exposes native display handle to Vulkan stack, and (for self-owned display) attaches a Wayland `GSource` to the display main context.
- Risks: hardcoded interface version `1` binding may miss newer protocol features; removal callback is TODO (no reaction to global disappearance); no explicit destroy for bound globals (depends on display disconnect semantics); foreign-display path skips local event-source attach (caller must ensure external dispatching).
- Study notes: Ordering comment is important: listeners are connected before attaching event source to avoid race/deadlock where source consumes awaited events.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/gstvkdisplay_wayland.h`
- Purpose: Public API/type declaration for Wayland Vulkan display object.
- Important symbols/configuration: `GST_TYPE_VULKAN_DISPLAY_WAYLAND`, cast/check macros, struct fields (`display`, `registry`, `compositor`, `subcompositor`, `shell`, `foreign_display`), constructors for named and existing `wl_display`.
- Dependencies: `<wayland-client.h>`, GStreamer Vulkan core headers, `<vulkan/vulkan_wayland.h>`.
- Integration role: Surface-level contract used by window/backend code to access native Wayland display handle and create display objects.
- Risks: Public struct exposes backend pointers directly (ABI-sensitive); typo in doc comment `GstVulkanDisplayWaylandClass:s`; macros use legacy GObject style.
- Study notes: Header declares internals as “private” in docs but struct still contains protocol handles, so real encapsulation is partial.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/gstvkdisplay_wayland_private.h`
- Purpose: Internal private extension for display object, currently to store XDG-shell global.
- Important symbols/configuration: `GstVulkanDisplayWaylandPrivate`, field `struct xdg_wm_base *xdg_wm_base`, internal accessor `gst_vulkan_display_wayland_get_private()`.
- Dependencies: Wayland client + generated XDG protocol header `gst/vulkan/xdg-shell-client-protocol.h`.
- Integration role: Bridges display global discovery with window creation logic that prefers XDG-shell over legacy `wl_shell`.
- Risks: Very narrow private state; cleanup behavior for `xdg_wm_base` not shown here and depends on owner lifecycle.
- Study notes: This split (public struct + private xdg state) indicates incremental protocol migration without fully hiding legacy fields.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/gstvkwindow_wayland.c`
- Purpose: Implements Wayland-backed `GstVulkanWindow` including shell/xdg surface creation and Vulkan `VkSurfaceKHR` creation/presentation support checks.
- Important symbols/configuration: `gst_vulkan_window_wayland_open/close/get_surface/get_presentation_support`, `create_surfaces()`, `create_xdg_surface()`, `create_wl_shell_surface()`, XDG listeners (`configure`, `close`), lazy loading of `vkCreateWaylandSurfaceKHR` and `vkGetPhysicalDeviceWaylandPresentationSupportKHR`.
- Dependencies: GStreamer Vulkan window/device/instance APIs, Wayland client + xdg-shell + wl_shell, Linux input header (currently unused in shown code).
- Integration role: Converts a generic Vulkan window into native Wayland surface objects, then into Vulkan KHR Wayland surfaces for rendering/presentation.
- Risks: Uses deprecated `wl_shell` fallback; configure events do not apply resize (TODO/disabled code); close path unconditionally destroys/unrefs `wl_source` (assumes it exists); window title/app-id fixed strings; queue handling mostly NULL in this file.
- Study notes: Behavior prefers XDG when compositor advertises `xdg_wm_base`; async display roundtrip after opening helps finalize protocol state without blocking caller thread.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/gstvkwindow_wayland.h`
- Purpose: Declares `GstVulkanWindowWayland` type and per-instance native/Vulkan function pointers.
- Important symbols/configuration: fields for Wayland objects (`surface`, `shell_surface`, `xdg_surface`, `xdg_toplevel`, `queue`), Vulkan proc pointers, cached window size, `wl_source`, constructor `gst_vulkan_window_wayland_new()`.
- Dependencies: Wayland client/cursor headers, Vulkan Wayland extension types, GStreamer Vulkan window base.
- Integration role: Defines storage used by `.c` implementation for both protocol objects and dynamically resolved Vulkan entry points.
- Risks: Header guard end comment mismatches file (`__GST_GL_WINDOW_X11_H__`), indicating copy/paste debt; mixes legacy and modern shell fields in one struct.
- Study notes: `wl_source` ownership is explicit in struct, but creation path is not in this file; worth tracing parent class open/close for lifecycle guarantees.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/wayland.h`
- Purpose: Thin umbrella include for Vulkan Wayland support.
- Important symbols/configuration: only includes `gst/vulkan/vulkan.h` and Wayland display header.
- Dependencies: GStreamer Vulkan core + Wayland display API.
- Integration role: Convenience entry header for users needing Vulkan+Wayland integration types.
- Risks: Minimal; no window header included, so consumers still need additional includes for window APIs.
- Study notes: Pure aggregation layer; no logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/wayland_event_source.c`
- Purpose: Implements GLib `GSource` wrapper for Wayland fd/event dispatch and a queue-aware roundtrip helper.
- Important symbols/configuration: `gst_vulkan_wl_display_roundtrip_queue()`, `WaylandEventSource` struct, `wayland_event_source_prepare/check/dispatch/finalize`, `wayland_event_source_new()`.
- Dependencies: Wayland client read/dispatch/flush APIs, GLib source/poll APIs.
- Integration role: Lets GStreamer main-context drive Wayland event processing safely, with optional per-queue dispatch.
- Risks: `wl_display_flush()` failure only logs critical (no recovery); potential EAGAIN noted in FIXME; thread-safety constrained (“only thread safe iff called on same thread queue is dispatched on”); critical logs on dispatch failures without escalation path.
- Study notes: Read/prepare/cancel pattern is careful about Wayland read protocol correctness; queue-aware path avoids default-queue races during roundtrip.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/wayland/wayland_event_source.h`
- Purpose: Declares event source constructor and internal roundtrip helper APIs.
- Important symbols/configuration: `wayland_event_source_new()`, internal `gst_vulkan_display_wayland_roundtrip_async()`, `gst_vulkan_wl_display_roundtrip_queue()`.
- Dependencies: GLib object system, Wayland client types; implicitly depends on `GstVulkanDisplayWayland` type being visible before include.
- Integration role: Shared internal interface between display/window implementations and Wayland source backend.
- Risks: Header uses `GstVulkanDisplayWayland *` without declaring or including that type, creating include-order coupling.
- Study notes: Marking helpers `G_GNUC_INTERNAL` confirms this is not stable public API despite being in shared source tree.

