# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/cocoa/gstvkdisplay_cocoa.m

Source group: `group-024417-286306d48fb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/cocoa/gstvkcocoa_utils.h`
- **Purpose**: Declares Cocoa-side helper types/utilities shared by Vulkan Cocoa display/window code.
- **Important symbols/config**:
  - `GstVulkanNSView : NSView` and `GstVulkanNSWindow : NSWindow` Objective-C classes used as custom UI wrappers.
  - `GstVulkanNSWindow` tracks close state (`m_isClosed`) and back-reference to `GstVulkanWindowCocoa *window_cocoa`.
  - `_gst_vk_invoke_on_main(...)` internal helper to run callbacks on macOS main thread.
  - `G_GNUC_INTERNAL` indicates non-public symbol visibility.
- **Dependencies**: GLib/GStreamer headers, Cocoa (`NSView`, `NSWindow`), and `gstvkwindow_cocoa.h`.
- **Integration role**: Bridge layer between GStreamer’s C/GObject Vulkan abstractions and Cocoa UI/threading constraints.
- **Risks**:
  - Objective-C/C pointer ownership/threading mistakes can cause leaks or UI crashes.
  - `NSWindow` API signature uses `unsigned int` style mask; can be sensitive across SDK evolutions.
- **Study notes**: This header defines the threading contract (`main` thread invocation) that downstream window lifecycle relies on.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/cocoa/gstvkdisplay_cocoa.h`
- **Purpose**: Declares Cocoa-specific `GstVulkanDisplay` subclass type and constructor.
- **Important symbols/config**:
  - GObject type macros for `GstVulkanDisplayCocoa`.
  - Struct only exposes parent (`GstVulkanDisplay parent`), internals are private.
  - `gst_vulkan_display_cocoa_new()`.
- **Dependencies**: Core GStreamer, Vulkan GStreamer API, `vulkan_macos.h` for macOS surface ecosystem.
- **Integration role**: Platform display backend registration point for Vulkan on macOS.
- **Risks**:
  - Thin API surface means behavior depends heavily on `.m` implementation and base class contracts.
- **Study notes**: Type identity (`GST_TYPE_VULKAN_DISPLAY_COCOA`) is central for matching compatible window backend.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/cocoa/gstvkdisplay_cocoa.m`
- **Purpose**: Implements Cocoa display backend class behavior.
- **Important symbols/config**:
  - `G_DEFINE_TYPE(..., GST_TYPE_VULKAN_DISPLAY)`.
  - `class_init` sets `get_handle` vfunc; `init` sets `display->type = GST_VULKAN_DISPLAY_TYPE_COCOA`.
  - `gst_vulkan_display_cocoa_new()` warns if `NSApp == nil` (no running `NSApplication` on main thread).
  - `get_handle` returns bridged `NSApp` pointer.
- **Dependencies**: GObject class system, Cocoa app singleton (`NSApp`), Vulkan display base class.
- **Integration role**: Supplies Cocoa application handle to Vulkan/GStreamer stack and marks display as Cocoa type for compatibility checks.
- **Risks**:
  - If app does not initialize `NSApplication` correctly, runtime behavior may degrade despite only warning.
  - `get_handle` returning `NSApp` assumes caller-side interpretation is consistent.
- **Study notes**: Constructor guidance references `gst_macos_main()` / `[NSApplication sharedApplication]`; this is a key runtime prerequisite.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/cocoa/gstvkwindow_cocoa.h`
- **Purpose**: Declares Cocoa-specific Vulkan window subclass and creation APIs.
- **Important symbols/config**:
  - `GstVulkanWindowCocoa` extends `GstVulkanWindow`.
  - Public struct fields include:
    - `gpointer view` (UI view handle),
    - bitfield `visible`,
    - cached `PFN_vkCreateMacOSSurfaceMVK CreateMacOSSurface`.
  - `gst_vulkan_window_cocoa_new(display)` and `gst_vulkan_window_cocoa_create_window(...)`.
- **Dependencies**: GStreamer Vulkan API and `vulkan_macos.h` (MoltenVK/macOS surface extension path).
- **Integration role**: Declares window object used to create macOS Vulkan surfaces and host CAMetal-backed view.
- **Risks**:
  - Some fields are in the public struct; ABI/layout changes must be handled carefully.
  - Reliance on `vkCreateMacOSSurfaceMVK` ties path to extension/function availability.
- **Study notes**: Split between public struct and private instance data (in `.m`) indicates mixed encapsulation.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/cocoa/gstvkwindow_cocoa.m`
- **Purpose**: Full Cocoa window backend implementation: lifecycle, UI creation, Vulkan surface creation, and main-thread dispatch.
- **Important symbols/config**:
  - Type setup: `G_DEFINE_TYPE_WITH_CODE(... GST_TYPE_VULKAN_WINDOW ...)`.
  - Private state: `internal_win_id`, `internal_view`, preferred size, visibility.
  - Vfuncs:
    - `open` -> parent open then `gst_vulkan_window_cocoa_create_window`.
    - `close` -> async main-thread cleanup then parent close.
    - `get_surface` -> builds `VkMacOSSurfaceCreateInfoMVK` and calls `vkCreateMacOSSurfaceMVK`.
    - `get_presentation_support` currently always `TRUE`.
  - Cocoa classes:
    - `GstVulkanNSWindow` handles close button and basic window properties.
    - `GstVulkanNSView` returns `CAMetalLayer` via `layerClass`/`makeBackingLayer`.
  - Thread helper `_gst_vk_invoke_on_main`: immediate call on main thread, otherwise `dispatch_async`.
- **Dependencies**:
  - Cocoa/QuartzCore (`NSWindow`, `NSView`, `CAMetalLayer`),
  - GStreamer object/model and Vulkan utility APIs,
  - macOS Vulkan extension (`VK_STRUCTURE_TYPE_MACOS_SURFACE_CREATE_INFO_MVK`).
- **Integration role**:
  - Creates native macOS window+Metal-backed view and exposes it as Vulkan surface target.
  - Connects GStreamer Vulkan rendering with Cocoa event/lifecycle constraints.
- **Risks**:
  - `gst_vulkan_window_cocoa_create_window()` uses fixed `g_usleep(1000000)` after async main-thread dispatch; race-prone and latency-heavy.
  - `hide` is unimplemented (`FIXME`), so lifecycle/visibility behavior is incomplete.
  - `get_presentation_support` unconditional `TRUE` may mask unsupported queue-family cases.
  - Async close/open paths depend on correct ref/unref and bridge release ordering.
- **Study notes**:
  - Rendering target is `CAMetalLayer`, implying Vulkan-on-macOS path is effectively MoltenVK/Metal-backed.
  - Good next reading targets are base `GstVulkanWindow` contracts and callers expecting window state transitions.

