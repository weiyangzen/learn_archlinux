# Research: sources/graphics/mesa/include/vulkan/vk_android_native_buffer.h

Source group: `group-020669-b17234e01b43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/include/vulkan/.editorconfig`
- **Purpose:** Local formatting rule for Vulkan headers in this directory.
- **Important symbols/config:** `[*.h]`, `indent_style = space`, `indent_size = 4`.
- **Dependencies:** Editor/formatter support for EditorConfig.
- **Integration role:** Keeps Khronos/Mesa header style consistent, reducing noisy diffs.
- **Risks:** Tools ignoring `.editorconfig` may produce mixed indentation.
- **Study notes:** Treat as style contract for manual edits to non-generated headers.

### FILE: `sources/graphics/mesa/include/vulkan/vk_android_native_buffer.h`
- **Purpose:** Declares `VK_ANDROID_native_buffer` extension types/functions and cross-build `buffer_handle_t`.
- **Important symbols/config:** `buffer_handle_t` conditional typedef, `VK_ANDROID_NATIVE_BUFFER_SPEC_VERSION 11`, `VkNativeBufferANDROID`, deprecated `vkGetSwapchainGrallocUsage*ANDROID`, `vkAcquireImageANDROID`, `vkQueueSignalReleaseImageANDROID`.
- **Dependencies:** `vulkan/vulkan.h`, Android `native_handle_t`/`AHardwareBuffer` when Android macros are set.
- **Integration role:** Bridge between Vulkan WSI swapchain images and Android gralloc/AHB buffer objects.
- **Risks:** Heavy deprecation history (usage/usage2/usage3 and function variants) can cause ABI/API mismatch in mixed loader/driver stacks.
- **Study notes:** Focus on spec-version transition comments (6/8/9/10/11); they explain compatibility behavior.

### FILE: `sources/graphics/mesa/include/vulkan/vk_icd.h`
- **Purpose:** Loader-ICD interface contract for Vulkan drivers.
- **Important symbols/config:** `CURRENT_LOADER_ICD_INTERFACE_VERSION 7`, negotiation/procaddr PFNs, `ICD_LOADER_MAGIC`, `set_loader_magic_value`, `valid_loader_magic_value`, `VkIcdSurface*` platform structs.
- **Dependencies:** `vulkan.h`, platform macros/types (Win32/X11/Wayland/Android/etc.).
- **Integration role:** Enables loader↔driver version negotiation, dispatch hookup, and common surface object representation.
- **Risks:** Wrong interface version handling or missing required procaddr exposure breaks loader-driver interoperability.
- **Study notes:** Track the version-history block; it encodes backward-compat requirements.

### FILE: `sources/graphics/mesa/include/vulkan/vk_layer.h`
- **Purpose:** Loader-layer interface and chaining definitions for Vulkan layers.
- **Important symbols/config:** `CURRENT_LOADER_LAYER_INTERFACE_VERSION 2`, `VkNegotiateLayerInterface`, `VkLayerInstanceCreateInfo`/`VkLayerDeviceCreateInfo`, `VkLayerFunction`, chain structs for enumerate calls.
- **Dependencies:** `vulkan_core.h`; relies on loader-provided function pointers and `pNext` chain contracts.
- **Integration role:** Standardizes how layers negotiate capabilities and call down to next layer/ICD.
- **Risks:** Typos/legacy quirks (`VkLoaderFeastureFlagBits`) and strict chain struct layouts make compatibility fragile.
- **Study notes:** Understand create-info `pNext` payload switching by `VkLayerFunction`.

### FILE: `sources/graphics/mesa/include/vulkan/vk_platform.h`
- **Purpose:** Platform ABI shim for Vulkan calling conventions and fixed-width types.
- **Important symbols/config:** `VKAPI_ATTR`, `VKAPI_CALL`, `VKAPI_PTR`; Android ARM hardfloat special-case; optional `VK_NO_STDDEF_H`/`VK_NO_STDINT_H`.
- **Dependencies:** Compiler/platform macros (`_WIN32`, `__ANDROID__`, `__ARM_ARCH`).
- **Integration role:** Ensures function declarations/pointers match ABI on each target.
- **Risks:** Incorrect macro environment yields calling-convention mismatch (hard-to-debug crashes).
- **Study notes:** This file is foundational; every API prototype correctness depends on it.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan.h`
- **Purpose:** Umbrella public Vulkan header selecting platform extension headers.
- **Important symbols/config:** Includes `vk_platform.h`, `vulkan_core.h`, and conditional `vulkan_*` headers via `VK_USE_PLATFORM_*`/`VK_ENABLE_BETA_EXTENSIONS`.
- **Dependencies:** Platform SDK headers (`windows.h`, X11/XCB, DirectFB, Zircon, etc.) when enabled.
- **Integration role:** Single include entrypoint for app/driver builds across OS targets.
- **Risks:** Defining platform macros without matching system headers breaks compile.
- **Study notes:** Platform macro set effectively defines API surface visible to translation unit.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_android.h`
- **Purpose:** Generated Android-specific Vulkan extensions.
- **Important symbols/config:** `VK_KHR_android_surface`, `VK_ANDROID_external_memory_android_hardware_buffer`, `VK_ANDROID_external_format_resolve`; related create/property/import structs and PFNs.
- **Dependencies:** Core Vulkan types plus forward-declared `ANativeWindow`/`AHardwareBuffer`.
- **Integration role:** Android surface creation and AHB external memory interop.
- **Risks:** `pNext` extensibility and feature/property pairing must be exact; otherwise runtime validation/driver failures.
- **Study notes:** Separate “surface” vs “external memory” flows when tracing usage.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_beta.h`
- **Purpose:** Generated beta/optional extension declarations gated by `VK_ENABLE_BETA_EXTENSIONS`.
- **Important symbols/config:** Includes portability subset, AMDX shader enqueue/dense geometry, NV CUDA kernel launch, NV displacement micromap, etc.
- **Dependencies:** Core Vulkan plus vendor-specific capabilities and handles.
- **Integration role:** Exposes pre-release or optional extension APIs without polluting default stable build.
- **Risks:** High churn; structs/enums/signatures may change between registry updates.
- **Study notes:** Treat as volatile API surface; pin against exact header/spec version when integrating.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_directfb.h`
- **Purpose:** Generated `VK_EXT_directfb_surface` declarations.
- **Important symbols/config:** `VkDirectFBSurfaceCreateInfoEXT`, `vkCreateDirectFBSurfaceEXT`, `vkGetPhysicalDeviceDirectFBPresentationSupportEXT`.
- **Dependencies:** `IDirectFB`, `IDirectFBSurface` types from DirectFB.
- **Integration role:** Linux/embedded DirectFB presentation path.
- **Risks:** Niche backend; easy to bit-rot if not covered by CI.
- **Study notes:** Mirrors pattern used by other WSI surface headers.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_fuchsia.h`
- **Purpose:** Generated Fuchsia surface/external memory/semaphore/buffer-collection extensions.
- **Important symbols/config:** `VK_FUCHSIA_imagepipe_surface`, `external_memory`, `external_semaphore`, `buffer_collection`; Zircon-handle import/export structs and PFNs.
- **Dependencies:** `zx_handle_t` and Fuchsia sysmem concepts.
- **Integration role:** Fuchsia-specific WSI and resource-sharing interop.
- **Risks:** Handle ownership/lifetime mistakes can leak or invalidate Zircon handles.
- **Study notes:** Map each extension to synchronization vs memory vs presentation responsibilities.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_ggp.h`
- **Purpose:** Generated Google Game Platform (GGP) extension declarations.
- **Important symbols/config:** `VK_GGP_stream_descriptor_surface`, `VK_GGP_frame_token`, related structs/PFNs.
- **Dependencies:** `GgpStreamDescriptor`, `GgpFrameToken` types.
- **Integration role:** Stadia-era platform integration for surface creation/present metadata.
- **Risks:** Platform-specific availability likely limited/legacy.
- **Study notes:** Minimal API; mostly WSI plumbing plus present token tagging.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_ios.h`
- **Purpose:** Generated MoltenVK iOS surface extension declarations.
- **Important symbols/config:** `VK_MVK_ios_surface`, `VkIOSSurfaceCreateInfoMVK`, `vkCreateIOSSurfaceMVK`.
- **Dependencies:** Core Vulkan plus Objective-C view pointer passed as `const void*`.
- **Integration role:** iOS surface creation entrypoint.
- **Risks:** Opaque `pView` typing can hide misuse until runtime.
- **Study notes:** Parallels macOS MVK surface API.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_macos.h`
- **Purpose:** Generated MoltenVK macOS surface extension declarations.
- **Important symbols/config:** `VK_MVK_macos_surface`, `VkMacOSSurfaceCreateInfoMVK`, `vkCreateMacOSSurfaceMVK`.
- **Dependencies:** macOS view object passed as opaque pointer.
- **Integration role:** macOS WSI surface creation.
- **Risks:** Same opaque pointer/lifetime caveats as iOS.
- **Study notes:** Simple surface-only header; deeper Metal interop is in `vulkan_metal.h`.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_metal.h`
- **Purpose:** Generated Metal-related extensions for surface creation and object/memory interop.
- **Important symbols/config:** `VK_EXT_metal_surface`, `VK_EXT_metal_objects`, `VK_EXT_external_memory_metal`; Objective-C bridge typedefs (`MTL*`, `CAMetalLayer`, `IOSurfaceRef`), export/import structs, `vkExportMetalObjectsEXT`.
- **Dependencies:** ObjC runtime conventions and Metal object types.
- **Integration role:** Vulkan↔Metal bridge used heavily by MoltenVK-style environments.
- **Risks:** Cross-language ownership semantics (`__unsafe_unretained`, opaque pointers) are error-prone.
- **Study notes:** Distinguish three domains: surface, object export/import, external memory handles.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_ohos.h`
- **Purpose:** Generated OpenHarmony (OHOS) surface/external-memory extensions.
- **Important symbols/config:** `VK_OHOS_external_memory`, `VK_OHOS_surface`, native buffer/window structs, import/export/query PFNs.
- **Dependencies:** OHOS native buffer/window types.
- **Integration role:** OHOS equivalent of Android-style native buffer and WSI integration.
- **Risks:** Similar to Android interop: strict type/lifetime/usage correctness required.
- **Study notes:** Compare semantics to `vulkan_android.h` for portability work.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_screen.h`
- **Purpose:** Generated QNX Screen surface and screen-buffer external memory extensions.
- **Important symbols/config:** `VK_QNX_screen_surface`, `VK_QNX_external_memory_screen_buffer`; create/query/import structs and PFNs.
- **Dependencies:** QNX `_screen_*` types.
- **Integration role:** QNX platform WSI + external buffer interop.
- **Risks:** Platform niche and low testing frequency can hide regressions.
- **Study notes:** Two distinct tracks: presentation support and memory import properties.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_vi.h`
- **Purpose:** Generated Nintendo VI surface extension declarations.
- **Important symbols/config:** `VK_NN_vi_surface`, `VkViSurfaceCreateInfoNN`, `vkCreateViSurfaceNN`.
- **Dependencies:** Platform window handle as opaque `void*`.
- **Integration role:** Minimal platform-specific surface creation.
- **Risks:** Opaque window typing pushes errors to runtime.
- **Study notes:** Straightforward WSI stub-like header.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_wayland.h`
- **Purpose:** Generated Wayland surface extension declarations.
- **Important symbols/config:** `VK_KHR_wayland_surface`, `VkWaylandSurfaceCreateInfoKHR`, `vkCreateWaylandSurfaceKHR`, `vkGetPhysicalDeviceWaylandPresentationSupportKHR`.
- **Dependencies:** `wl_display`, `wl_surface`.
- **Integration role:** Primary Linux desktop WSI path on Wayland.
- **Risks:** Requires compositor/display compatibility and correct queue-family presentation checks.
- **Study notes:** Presentation-support query is key for device/queue selection logic.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_win32.h`
- **Purpose:** Generated Windows-specific Vulkan extensions (surface, external memory/semaphore/fence, keyed mutex, fullscreen exclusive, WinRT display).
- **Important symbols/config:** `VK_KHR_win32_surface`, multiple `*_win32` extensions, handle import/export structs, `vkAcquireFullScreenExclusiveModeEXT`, etc.
- **Dependencies:** Win32 types (`HANDLE`, `HWND`, `HINSTANCE`, `SECURITY_ATTRIBUTES`, `HMONITOR`).
- **Integration role:** Core Windows interop layer for presentation and synchronization/resource sharing with OS/D3D ecosystems.
- **Risks:** Handle rights/ownership/security attributes and keyed-mutex semantics are easy integration failure points.
- **Study notes:** Group by function: WSI surface, memory handles, semaphore/fence handles, fullscreen/display control.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_xcb.h`
- **Purpose:** Generated XCB surface extension declarations.
- **Important symbols/config:** `VK_KHR_xcb_surface`, `VkXcbSurfaceCreateInfoKHR`, create/presentation-support PFNs.
- **Dependencies:** `xcb_connection_t`, `xcb_window_t`, `xcb_visualid_t`.
- **Integration role:** Linux/X11 path via XCB.
- **Risks:** Visual/queue-family compatibility mismatches can block presentation.
- **Study notes:** Comparable to Xlib variant; difference is XCB object model/types.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_xlib.h`
- **Purpose:** Generated Xlib surface extension declarations.
- **Important symbols/config:** `VK_KHR_xlib_surface`, `VkXlibSurfaceCreateInfoKHR`, create/presentation-support PFNs.
- **Dependencies:** X11 `Display`, `Window`, `VisualID`.
- **Integration role:** Classic X11 WSI path.
- **Risks:** Runtime dependence on X server/display configuration.
- **Study notes:** Often paired with XCB support; choose one path per app stack.

### FILE: `sources/graphics/mesa/include/vulkan/vulkan_xlib_xrandr.h`
- **Purpose:** Generated Xlib XRandR display-acquire extension declarations.
- **Important symbols/config:** `VK_EXT_acquire_xlib_display`, `vkAcquireXlibDisplayEXT`, `vkGetRandROutputDisplayEXT`.
- **Dependencies:** X11 `Display` and XRandR `RROutput`.
- **Integration role:** Bridges Vulkan display objects with X RandR outputs for direct-display workflows.
- **Risks:** Highly environment-dependent; incorrect display ownership assumptions can fail at runtime.
- **Study notes:** Relevant mainly for display-control paths, not ordinary windowed rendering.

