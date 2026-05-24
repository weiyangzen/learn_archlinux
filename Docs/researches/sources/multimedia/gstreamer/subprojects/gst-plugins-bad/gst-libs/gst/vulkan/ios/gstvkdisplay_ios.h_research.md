# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/ios/gstvkdisplay_ios.h

Source group: `group-024418-d1fc4c1219de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/ios/gstvkdisplay_ios.h`
- **Purpose**: Declares iOS-specific `GstVulkanDisplay` subtype used by GStreamer Vulkan integration.
- **Important symbols/config**
  - `GstVulkanDisplayIos`, `GstVulkanDisplayIosClass` type declarations.
  - GObject type macros (`GST_TYPE_VULKAN_DISPLAY_IOS`, cast/check helpers).
  - Factory API: `gst_vulkan_display_ios_new(void)`.
- **Dependencies**
  - GStreamer core (`gst/gst.h`), Vulkan GStreamer layer (`gst/vulkan/vulkan.h`), iOS Vulkan platform header (`vulkan/vulkan_ios.h`).
- **Integration role**
  - Public interface consumed by iOS Vulkan window/surface code; provides a display object whose handle/type can be checked by window creation logic.
- **Risks**
  - No behavioral logic here; correctness depends on matching implementation in `.m` and runtime availability of iOS Vulkan/MoltenVK path.
- **Study notes**
  - Treat struct as private despite visible parent field; extension points are via GObject virtual methods in implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/ios/gstvkdisplay_ios.m`
- **Purpose**: Implements `GstVulkanDisplayIos` type and returns an iOS-native display handle.
- **Important symbols/config**
  - `G_DEFINE_TYPE(..., GST_TYPE_VULKAN_DISPLAY)`.
  - `class_init` overrides `GstVulkanDisplayClass::get_handle`.
  - `init` sets `display->type = GST_VULKAN_DISPLAY_TYPE_IOS`.
  - `gst_vulkan_display_ios_get_handle()` returns `[UIApplication sharedApplication]` bridged to `gpointer`.
- **Dependencies**
  - UIKit (`UIApplication`), GObject lifecycle, GStreamer Vulkan base display class.
- **Integration role**
  - Supplies display type/handle so `GstVulkanWindowIos` can validate display compatibility.
- **Risks**
  - Assumes UIKit app context exists; non-UI or extension environments may behave differently.
  - Handle semantic is app singleton pointer, not a low-level native display object; consumers must interpret consistently.
- **Study notes**
  - `finalize` currently just chains to parent; no retained ObjC state in this class.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/ios/gstvkios_utils.h`
- **Purpose**: Shared iOS utility declarations for Vulkan window/UI bridging.
- **Important symbols/config**
  - ObjC `GstVulkanUIView : UIView` with `setGstWindow:` link-back to `GstVulkanWindowIos`.
  - Callback typedef `GstVulkanWindowFunc`.
  - Internal helper `_gst_vk_invoke_on_main(...)` for main-thread execution.
- **Dependencies**
  - UIKit, GLib types, `gstvkwindow_ios.h`.
- **Integration role**
  - Defines cross-language boundary: C-side window code can schedule UIKit work safely on main thread.
- **Risks**
  - Internal API (`G_GNUC_INTERNAL`) means ABI is private; external users should not rely on it.
- **Study notes**
  - This header is a contract between window implementation and ObjC UIView lifecycle logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/ios/gstvkwindow_ios.h`
- **Purpose**: Public declaration of iOS-specific Vulkan window class.
- **Important symbols/config**
  - `GstVulkanWindowIos` extends `GstVulkanWindow`.
  - Key fields: `view`, `visible` bitfield, `PFN_vkCreateIOSSurfaceMVK CreateIOSSurface`.
  - APIs: `gst_vulkan_window_ios_new(display)`, `gst_vulkan_window_ios_create_window(window_ios)`.
- **Dependencies**
  - GStreamer Vulkan API and `vulkan_ios.h` (MoltenVK iOS surface extension).
- **Integration role**
  - Encapsulates iOS UIView/CAMetalLayer-backed Vulkan presentation surface creation.
- **Risks**
  - Extension-function pointer path (`vkCreateIOSSurfaceMVK`) is optional at runtime; surface creation can fail if unavailable.
- **Study notes**
  - Header exposes some instance fields; still intended as mostly opaque via comments and reserved padding.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/ios/gstvkwindow_ios.m`
- **Purpose**: Full iOS Vulkan window implementation: lifecycle, UIView creation, CAMetalLayer sizing, Vulkan surface creation.
- **Important symbols/config**
  - Private struct stores `internal_view`, `internal_layer`, `external_view`, preferred size, `GMutex/GCond`.
  - Class vfunc overrides: `open`, `close`, `get_surface`, `get_presentation_support`, `set_window_handle`.
  - `_create_window()` creates `GstVulkanUIView`, attaches to external `UIView`, captures layer.
  - `gst_vulkan_window_ios_get_surface()` builds `VkIOSSurfaceCreateInfoMVK` and calls `vkCreateIOSSurfaceMVK`.
  - `GstVulkanUIView` overrides `+layerClass` to use `CAMetalLayer`, updates drawable size on layout/window changes, triggers `gst_vulkan_window_resize`.
  - `_gst_vk_invoke_on_main()` dispatches UI work to main thread.
- **Dependencies**
  - QuartzCore/CAMetalLayer, UIKit UIView threading model, GLib sync primitives, GStreamer Vulkan window/device/instance APIs.
- **Integration role**
  - Core bridge from GStreamer Vulkan window abstraction to iOS rendering surface mechanics (UIView + Metal layer + Vulkan surface extension).
- **Risks**
  - `create_window` waits on condition variable; if main-thread callback never runs, caller blocks.
  - `set_window_handle` does not support changing external view after first set (`FIXME` path).
  - `get_presentation_support` unconditionally returns `TRUE`; may mask device/queue limitations.
  - Close path assumes retained ObjC pointers are valid; lifecycle misuse upstream can cause UI-thread/order issues.
- **Study notes**
  - Design uses CAMetalLayer as the Vulkan surface backing (MoltenVK path).
  - Resize uses pixel dimensions (`points * scale`), which is critical for correct render resolution on Retina devices.

