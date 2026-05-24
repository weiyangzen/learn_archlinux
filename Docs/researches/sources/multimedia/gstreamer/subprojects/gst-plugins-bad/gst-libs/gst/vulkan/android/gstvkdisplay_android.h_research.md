# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/android/gstvkdisplay_android.h

Source group: `group-024416-0f1146bdc2a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstvkdisplay_android.c`
**Purpose**  
Implements `GstVulkanDisplayAndroid`, a minimal Android-specific `GstVulkanDisplay` subclass used to tag display type as Android within GStreamer Vulkan plumbing.

**Important symbols / configuration**  
- `G_DEFINE_TYPE (GstVulkanDisplayAndroid, ..., GST_TYPE_VULKAN_DISPLAY)` registers the GObject type.
- `gst_vulkan_display_android_init()` sets `display->type = GST_VULKAN_DISPLAY_TYPE_ANDROID`.
- Class vfunc wiring:
  - `get_handle -> gst_vulkan_display_android_get_handle`
  - `finalize -> gst_vulkan_display_android_finalize`
- `gst_vulkan_display_android_new()` creates and sink-refs the object.
- `gst_vulkan_display_android_get_handle()` currently returns `NULL` (no exported native display handle).

**Dependencies**  
- GObject/GStreamer core.
- GStreamer Vulkan base types (`GstVulkanDisplay`).

**Integration role**  
Acts as the display-type discriminator so Android window backends can validate compatibility (`GST_VULKAN_DISPLAY_TYPE_ANDROID`) before creating surfaces/windows.

**Risks / limitations**  
- No native handle exposure (`get_handle == NULL`) may constrain consumers expecting platform handles.
- `finalize()` has no Android resource teardown, implying ownership lies elsewhere or functionality is intentionally minimal.

**Study notes**  
- Compare with other platform display backends (X11/Wayland/Win32) to understand whether Android intentionally avoids a display handle abstraction.

---

## `gstvkdisplay_android.h`
**Purpose**  
Declares the public type/interface for `GstVulkanDisplayAndroid`.

**Important symbols / configuration**  
- Type macros: `GST_TYPE_VULKAN_DISPLAY_ANDROID`, cast/check helpers.
- Struct layout: thin wrapper with `GstVulkanDisplay parent;` only.
- Public constructor: `gst_vulkan_display_android_new()`.

**Dependencies**  
- `<gst/vulkan/vulkan.h>` for base Vulkan display API.
- `<vulkan/vulkan_android.h>` for Android Vulkan platform definitions.

**Integration role**  
Public contract enabling Android-specific display object creation and RTTI checks across Vulkan components.

**Risks / limitations**  
- Very small API surface; no Android-specific configuration knobs exposed here.
- ABI relies on private internals staying out of header (good), but also means extension points are limited.

**Study notes**  
- Header indicates Android support is mostly mediated through shared `GstVulkanDisplay` behavior rather than rich Android-specific API.

---

## `gstvkwindow_android.c`
**Purpose**  
Implements Android Vulkan window backend (`GstVulkanWindowAndroid`) that binds an `ANativeWindow` and creates a `VkSurfaceKHR` via `vkCreateAndroidSurfaceKHR`.

**Important symbols / configuration**  
- Private state (`GstVulkanWindowAndroidPrivate`):
  - `internal_window` (`ANativeWindow*`)
  - `window_width/window_height` (currently unused in this file)
  - `preferred_width/preferred_height` initialized to `320x240`
- Type registration: `G_DEFINE_TYPE_WITH_CODE(... GST_TYPE_VULKAN_WINDOW, ... _init_debug())`.
- Vfuncs:
  - `open`, `close`
  - `get_surface`
  - `get_presentation_support` (returns `TRUE` unconditionally)
  - `set_window_handle`
- Surface creation path:
  - Validates `internal_window`.
  - Resolves `vkCreateAndroidSurfaceKHR` dynamically via `gst_vulkan_instance_get_proc_address`.
  - Calls function pointer and maps Vulkan errors into `GError`.
- `gst_vulkan_window_android_new()` rejects non-Android display handle type.

**Dependencies**  
- GStreamer core + Vulkan helper layer (`GstVulkanWindow`, `GstVulkanDevice`, error helpers).
- Android native window type via Vulkan Android headers (`vulkan_android.h`).
- Vulkan instance function loading.

**Integration role**  
Core Android presentation bridge: converts a user-provided `ANativeWindow` handle into Vulkan surface used by swapchain/presentation pipeline.

**Risks / limitations**  
- Requires `set_window_handle()` before `open()/get_surface()`; otherwise initialization fails.
- Window replacement not implemented (`GST_FIXME`: view changes ignored), so surface lifecycle on UI view recreation may break.
- `get_presentation_support()` always `TRUE`; does not validate queue-family/platform support explicitly.
- No explicit `ANativeWindow` ref/unref management in this file, so ownership/lifetime expectations must be respected externally.

**Study notes**  
- Audit call sites to confirm who sets `window_handle` and how Android view recreation is handled.
- Check other backends for robust presentation-support checks and resize/view-change handling patterns.

---

## `gstvkwindow_android.h`
**Purpose**  
Declares Android Vulkan window type and public constructor/API.

**Important symbols / configuration**  
- Type macros for cast/check/get-class.
- `GstVulkanWindowAndroid` struct fields:
  - `GstVulkanWindow parent`
  - `visible` bitfield
  - `PFN_vkCreateAndroidSurfaceKHR CreateAndroidSurface` cache
  - `_reserved[GST_PADDING]` for ABI stability
- Public APIs:
  - `gst_vulkan_window_android_new (GstVulkanDisplay *display)`
  - `gst_vulkan_window_android_create_window (...)`

**Dependencies**  
- GStreamer Vulkan base window abstractions.
- Vulkan Android platform header for function pointer/type definitions.

**Integration role**  
Defines ABI-visible Android window object shape and entry points used by higher-level Vulkan sink/windowing code.

**Risks / limitations**  
- Public struct includes function pointer cache and visibility bit; behavioral guarantees depend on `.c` implementation details.
- `create_window()` API suggests explicit lifecycle step; misuse/order errors are possible if callers skip handle setup first.

**Study notes**  
- Confirm whether `visible` is used in other files; in this snippet it appears unused.
- `_reserved` padding indicates ABI-conscious design; extensions should preserve this contract.

