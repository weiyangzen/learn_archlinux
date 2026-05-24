# Research: sources/graphics/vulkan-headers/include/vulkan/vulkan_extension_inspection.hpp

Source group: `group-021888-068c003572da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_extension_inspection.hpp`
- **Purpose:** Generated C++ helper layer (in `VULKAN_HPP_NAMESPACE`) for querying Vulkan extension metadata: device/instance classification, dependency rules, and deprecation/obsoletion/promotion relationships.
- **Important symbols/config:**
  - Catalog accessors: `getDeviceExtensions()`, `getInstanceExtensions()`, `getDeprecatedExtensions()`, `getObsoletedExtensions()`, `getPromotedExtensions()`.
  - Dependency APIs: `getExtensionDepends(extension)` and version-aware overload `getExtensionDepends(version, extension)`.
  - Fast checks/mappings: `is*Extension(...)`, `getExtension*By(...)`.
  - Platform/beta gating via `VK_USE_PLATFORM_*` and `VK_ENABLE_BETA_EXTENSIONS`.
- **Dependencies:** STL containers/strings + `vulkan/vulkan.hpp`; macro behavior depends on `VULKAN_HPP_CXX_MODULE`, `VULKAN_HPP_CONSTEXPR_20`, `VULKAN_HPP_ASSERT`.
- **Integration role:** Central metadata source for tooling/wrappers that validate extension enablement and migration paths without hardcoding ad-hoc tables.
- **Risks:**
  - Very large generated static tables increase compile time and binary size.
  - String-based API is typo-prone.
  - Versioned dependency lookup uses `lower_bound`/`prev`; invalid version input in release builds can become unsafe (debug assert only).
  - Conditional compilation means results vary by target platform macros.
- **Study notes:** Treat as generated artifact (do not hand-edit); dependency values are effectively logical clauses (`vector<vector<string>>`) that callers must interpret correctly.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_fuchsia.h`
- **Purpose:** Fuchsia-specific Vulkan C API declarations for surface creation and Zircon/sysmem external memory/semaphore interop.
- **Important symbols/config:**
  - Extensions: `VK_FUCHSIA_imagepipe_surface`, `VK_FUCHSIA_external_memory`, `VK_FUCHSIA_external_semaphore`, `VK_FUCHSIA_buffer_collection`.
  - Key handles/types: `zx_handle_t`, `VkBufferCollectionFUCHSIA`.
  - Key entry points: `vkCreateImagePipeSurfaceFUCHSIA`, `vkGetMemoryZirconHandle*`, `vkImportSemaphoreZirconHandleFUCHSIA`, buffer collection create/set/get/destroy functions.
- **Dependencies:** Vulkan core types + Fuchsia Zircon handle types (`zx_handle_t`) and sysmem concepts.
- **Integration role:** Bridge between Vulkan resources and Fuchsia-native resource passing/allocation pipelines.
- **Risks:** Handle ownership/lifetime and import/export semantics are easy to misuse; extension presence must be runtime-checked; ABI depends on `VK_NO_PROTOTYPES`/loader setup.
- **Study notes:** Track which structs are `pNext` chain payloads vs direct function args; especially important for import/export workflows.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_ggp.h`
- **Purpose:** GGP platform Vulkan extensions for surface creation and frame token tagging.
- **Important symbols/config:**
  - `VK_GGP_stream_descriptor_surface`, `VK_GGP_frame_token`.
  - `VkStreamDescriptorSurfaceCreateInfoGGP`, `VkPresentFrameTokenGGP`.
  - `vkCreateStreamDescriptorSurfaceGGP`.
- **Dependencies:** External platform types `GgpStreamDescriptor`, `GgpFrameToken`.
- **Integration role:** Connects Vulkan presentation path to GGP platform windowing/frame-tracking.
- **Risks:** Platform-specific types must be provided by GGP SDK; limited portability.
- **Study notes:** `VkPresentFrameTokenGGP` is a small struct intended for present-related chaining/metadata.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_hpp_macros.hpp`
- **Purpose:** Core configuration/feature-detection macro layer for Vulkan-Hpp C++ bindings.
- **Important symbols/config:**
  - C++ version detection: `VULKAN_HPP_CPP_VERSION`.
  - Behavior toggles: `VULKAN_HPP_NO_*`, `VULKAN_HPP_TYPESAFE_CONVERSION`, `VULKAN_HPP_DISPATCH_LOADER_DYNAMIC`, `VULKAN_HPP_NAMESPACE`, RAII namespace macros.
  - ABI/attributes: `VULKAN_HPP_INLINE`, `VULKAN_HPP_CONSTEXPR_*`, `VULKAN_HPP_NOEXCEPT`, `VULKAN_HPP_NODISCARD`, deprecation macros.
  - Loader support (`dlfcn`/Win32 declarations) and default dispatcher macros.
- **Dependencies:** Compiler feature macros, `<version>`/`<ciso646>`, optional `<expected>`, platform loader APIs.
- **Integration role:** Foundational header that shapes all subsequent Vulkan-Hpp type/API behavior and binary interface assumptions.
- **Risks:** Inconsistent macro definitions across translation units can cause ODR/behavior drift; 32-bit handle type-safety caveats; dynamic-loader mode changes call paths.
- **Study notes:** Define project-wide Vulkan-Hpp policy macros before first include; this file is the control plane.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_ios.h`
- **Purpose:** iOS (MoltenVK) surface extension declarations.
- **Important symbols/config:** `VK_MVK_ios_surface`, `VkIOSSurfaceCreateInfoMVK`, `vkCreateIOSSurfaceMVK`.
- **Dependencies:** Vulkan instance/surface types; platform view pointer (`pView` as opaque `const void*`).
- **Integration role:** Creates `VkSurfaceKHR` backed by iOS UI layer/view infrastructure.
- **Risks:** Opaque `pView` type provides no compile-time safety; extension is platform-specific and potentially legacy relative to newer Metal paths.
- **Study notes:** Validate extension enablement and correct UIView/CAMetalLayer ownership before surface creation.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_macos.h`
- **Purpose:** macOS (MoltenVK) surface extension declarations.
- **Important symbols/config:** `VK_MVK_macos_surface`, `VkMacOSSurfaceCreateInfoMVK`, `vkCreateMacOSSurfaceMVK`.
- **Dependencies:** Vulkan instance/surface types; opaque Cocoa view pointer (`pView`).
- **Integration role:** Creates macOS-presentable `VkSurfaceKHR` objects for Vulkan presentation.
- **Risks:** Pointer typing is intentionally loose; correctness depends on passing valid macOS view/layer objects.
- **Study notes:** Similar usage model to iOS MVK surface; keep platform-specific windowing lifecycle aligned with surface lifetime.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_metal.h`
- **Purpose:** Apple Metal interop extensions: surface creation, exporting/importing Metal objects, and external memory handles.
- **Important symbols/config:**
  - Extensions: `VK_EXT_metal_surface`, `VK_EXT_metal_objects`, `VK_EXT_external_memory_metal`.
  - ObjC/C bridging typedefs (`MTLDevice_id`, `MTLTexture_id`, etc.) with `__OBJC__` fallbacks.
  - Key APIs: `vkCreateMetalSurfaceEXT`, `vkExportMetalObjectsEXT`, `vkGetMemoryMetalHandle*`.
  - Rich interop structs for buffers/textures/IOSurface/shared events.
- **Dependencies:** Vulkan + Objective-C Metal runtime types (or opaque pointers in pure C/C++).
- **Integration role:** Main Vulkan↔Metal bridge for Apple platforms, including explicit object exchange and external-memory workflows.
- **Risks:** Object ownership/lifetime across API boundaries is subtle; wrong `pNext` chains or handle types can fail at runtime; C vs ObjC compilation mode changes type safety.
- **Study notes:** Map each struct to its expected chain position; verify chosen `VkExportMetalObjectTypeFlagBitsEXT` matches the object being exported.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_ohos.h`
- **Purpose:** OpenHarmony (OHOS) Vulkan extensions for native buffer external memory and OHOS surface creation.
- **Important symbols/config:**
  - `VK_OHOS_external_memory`, `VK_OHOS_surface`.
  - External-memory structs: `VkImportNativeBufferInfoOHOS`, `VkNativeBuffer*PropertiesOHOS`, `VkExternalFormatOHOS`.
  - Surface API: `VkSurfaceCreateInfoOHOS`, `vkCreateSurfaceOHOS`.
  - Memory APIs: `vkGetNativeBufferPropertiesOHOS`, `vkGetMemoryNativeBufferOHOS`.
- **Dependencies:** OHOS platform types (`OH_NativeBuffer`, `OHNativeWindow`) + Vulkan core external-memory mechanisms.
- **Integration role:** Enables OHOS compositor/buffer stack integration for Vulkan rendering and memory sharing.
- **Risks:** External format/YCbCr property handling is easy to misconfigure; platform types are opaque and require correct SDK/runtime linkage.
- **Study notes:** Pay attention to format property structs when creating images from imported native buffers.

## FILE: `sources/graphics/vulkan-headers/include/vulkan/vulkan_screen.h`
- **Purpose:** QNX Screen platform Vulkan extensions for surface creation/presentation support and external screen-buffer memory import.
- **Important symbols/config:**
  - `VK_QNX_screen_surface`, `VK_QNX_external_memory_screen_buffer`.
  - Surface structs/functions: `VkScreenSurfaceCreateInfoQNX`, `vkCreateScreenSurfaceQNX`, `vkGetPhysicalDeviceScreenPresentationSupportQNX`.
  - External-memory structs/functions: `VkImportScreenBufferInfoQNX`, `VkScreenBuffer*PropertiesQNX`, `vkGetScreenBufferPropertiesQNX`.
- **Dependencies:** QNX Screen native types (`_screen_context`, `_screen_window`, `_screen_buffer`) and Vulkan external memory/image format machinery.
- **Integration role:** Integrates Vulkan presentation and memory sharing with QNX Screen compositor/buffer ecosystem.
- **Risks:** Queue family presentation support must be explicitly validated; imported buffer format/usage compatibility is a common failure point.
- **Study notes:** Treat surface and external-memory paths separately during bring-up; validate both extension support and native object validity early.

