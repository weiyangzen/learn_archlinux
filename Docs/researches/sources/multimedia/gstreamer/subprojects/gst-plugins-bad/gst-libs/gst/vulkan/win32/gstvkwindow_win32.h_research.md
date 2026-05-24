# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/win32/gstvkwindow_win32.h

Source group: `group-024420-60c9d1094c8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstvkwindow_win32.c`
### Purpose
Implements the Win32 backend of `GstVulkanWindow` for GStreamer Vulkan: window creation, message-loop hookup, parent embedding/reparenting, Vulkan surface creation, and presentation-support checks.

### Important symbols / configuration
- `G_DEFINE_TYPE_WITH_CODE(..., GST_TYPE_VULKAN_WINDOW, ...)`: declares `GstVulkanWindowWin32` as a `GstVulkanWindow` subclass.
- Class vfunc bindings in `gst_vulkan_window_win32_class_init()`:
  - `set_window_handle`
  - `get_surface`
  - `open` / `close`
  - `get_presentation_support`
- Private state (`GstVulkanWindowWin32Private`):
  - `msg_io_channel` for Win32 message pump integration via GLib source
  - `preferred_width/height` defaults (`320x240`)
- Win32 window class name: `"GSTVULKAN"` (registered lazily in `gst_vulkan_window_win32_create_window()`).
- Window proc hooks:
  - `window_proc`: handles `WM_CREATE`, `WM_SIZE`, `WM_PAINT`, `WM_CLOSE`, `WM_ERASEBKGND`
  - `sub_class_proc`: subclasses parent HWND to forward resize to child Vulkan window
- Vulkan function pointers loaded at runtime:
  - `vkCreateWin32SurfaceKHR`
  - `vkGetPhysicalDeviceWin32PresentationSupportKHR`

### Dependencies
- GLib/GObject/GStreamer core (`GSource`, `GMainContext`, `GIOChannel`, `GError`, object model).
- GStreamer Vulkan abstractions (`GstVulkanWindow`, `GstVulkanDisplay`, `GstVulkanDevice`).
- Win32 API (`CreateWindowEx`, `WNDCLASSEX`, `SetWindowLongPtr`, `SetProp`, `PeekMessage`, etc.).
- Vulkan Win32 extension types/functions (`VkWin32SurfaceCreateInfoKHR`, KHR surface/presentation APIs).

### Integration role
- Acts as the platform-specific bridge between:
  - GStreamer’s cross-platform Vulkan window lifecycle, and
  - Win32 eventing/embedding semantics.
- `open()` ties Win32 message pumping into the display’s `GMainContext`, creates HWND on the context thread (`g_main_context_invoke` + condvar sync), then shows it.
- `set_window_handle()` supports host-app embedding by reparenting internal HWND into an external parent HWND and installing parent subclass proc.
- `get_surface()` returns `VkSurfaceKHR` targeting parent HWND when embedded, otherwise internal HWND.
- `close()` unwinds subclassing, destroys window, and detaches GLib message source.

### Risks / edge cases
- Synchronous wait in `open()` on `_create_window` completion can deadlock if the target `GMainContext` is not actively iterated.
- Parent subclassing (`GWLP_WNDPROC`) is fragile if multiple components subclass the same parent HWND.
- `is_closed` exists in struct but is unused in this file; close-path reentrancy relies on external behavior.
- Uses string-based Win32 properties (`SetProp`/`GetProp`); collisions are unlikely but possible in hostile/shared HWND scenarios.
- Static window spawn offsets (`x`, `y`) are process-global and not thread-safe (minor UI placement issue).

### Study notes
- Key pattern: GLib main loop + native Win32 loop interop via `g_io_channel_win32_new_messages(0)` and `PeekMessage`.
- Embedding model is “internal child window + parent subclass resize forwarding”.
- WM handling triggers GStreamer rendering hooks (`gst_vulkan_window_resize`, `gst_vulkan_window_redraw`) directly from Win32 messages.

---

## `gstvkwindow_win32.h`
### Purpose
Declares the Win32 Vulkan window type and its ABI-visible instance/class layout for the GStreamer Vulkan library.

### Important symbols / configuration
- Type macros:
  - `GST_TYPE_VULKAN_WINDOW_WIN32`
  - cast/type-check helpers for instance/class
- `struct _GstVulkanWindowWin32` fields:
  - Base: `GstVulkanWindow parent`
  - Vulkan proc pointers: `CreateWin32Surface`, `GetPhysicalDeviceWin32PresentationSupport`
  - Win32 handles/state: `internal_win_id`, `parent_win_id`, `device`, `is_closed`, `visible`
  - GLib source: `msg_source`
  - ABI padding: `_reserved[GST_PADDING]`
- Public API:
  - `gst_vulkan_window_win32_get_type()`
  - `gst_vulkan_window_win32_new(GstVulkanDisplay *display)`
- Header-level Win32 Unicode handling:
  - `#undef UNICODE` before including `<windows.h>`, then `#define UNICODE` after.

### Dependencies
- `<windows.h>` and `<vulkan/vulkan_win32.h>` for platform handles and Vulkan Win32 extension types.
- `<gst/vulkan/vulkan.h>` for base classes/types and GStreamer Vulkan API.

### Integration role
- Provides the concrete platform type consumed by Vulkan-capable GStreamer elements/sinks when running on Win32.
- Exposes enough struct fields for internal library code while preserving forward ABI compatibility via reserved padding.

### Risks / edge cases
- Temporary `UNICODE` macro toggling around `windows.h` may surprise translation units with differing expectations; consistency across build units matters.
- Public struct includes mutable handle/state fields, so internal misuse can violate lifecycle invariants.

### Study notes
- This header is intentionally thin: lifecycle/control logic is in `.c`; header primarily anchors type system and platform handle storage.
- Presence of function pointers in instance struct indicates runtime extension lookup rather than static linkage to Vulkan Win32 entry points.

