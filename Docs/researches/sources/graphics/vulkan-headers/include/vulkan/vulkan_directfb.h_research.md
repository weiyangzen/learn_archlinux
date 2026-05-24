# Research: sources/graphics/vulkan-headers/include/vulkan/vulkan_directfb.h

Source group: `group-021887-c261db3bf3ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-headers/include/vulkan/vk_icd.h`
- **Purpose:** Defines the loader-to-ICD (Installable Client Driver) ABI contract used by Vulkan loaders and drivers for negotiation, proc lookup, and surface object handling.
- **Important symbols/configuration:** `CURRENT_LOADER_ICD_INTERFACE_VERSION` (7), min supported versions, `PFN_vk_icd*` typedefs, exported `vk_icd*` prototypes, `ICD_LOADER_MAGIC`, `set_loader_magic_value`, `valid_loader_magic_value`, and platform-tagged `VkIcdSurface*` structs.
- **Dependencies:** Includes `vulkan.h` and `<stdbool.h>`; platform-dependent fields rely on types/macros from Win32/X11/XCB/Wayland/Android/Metal/etc.
- **Integration role:** Core boundary between Vulkan loader and vendor ICD; also defines the common memory/layout expectation for loader dispatch data at object start.
- **Risks:** Interface-version mismatch, missing required proc exposure (notably version 7 behavior), forgetting loader magic initialization, and platform surface struct ABI mismatches.
- **Study notes:** Track the version-history comments carefully; they encode behavioral requirements, not just constants.

### `sources/graphics/vulkan-headers/include/vulkan/vk_layer.h`
- **Purpose:** Defines loader-layer negotiation ABI and chain/link structures layers use for call-down dispatch and loader data wiring.
- **Important symbols/configuration:** `CURRENT_LOADER_LAYER_INTERFACE_VERSION` (2), `VkNegotiateLayerInterface`, `PFN_vkNegotiateLoaderLayerInterfaceVersion`, `VkLayerInstanceCreateInfo`, `VkLayerDeviceCreateInfo`, `VkLayer*Link`, `VkChainHeader` + enumerate chain structs, `MAX_NUM_UNKNOWN_EXTS`.
- **Dependencies:** Includes `vulkan_core.h`; shares `PFN_GetPhysicalDeviceProcAddr` convention with ICD side.
- **Integration role:** Enables explicit layer stacking and next-function forwarding during instance/device creation and enumerate flows.
- **Risks:** Wrong `sType/function` interpretation in loader create-info chains, bad `pNext` traversal, and negotiation-version incompatibility causing layer load failures.
- **Study notes:** The chain structs with `CallDown()` show the intended modern pattern for enumerate interception in C++ builds.

### `sources/graphics/vulkan-headers/include/vulkan/vk_platform.h`
- **Purpose:** Provides foundational platform ABI macros/types (`VKAPI_ATTR`, `VKAPI_CALL`, `VKAPI_PTR`) and integer/stddef compatibility.
- **Important symbols/configuration:** Windows `__stdcall`, Android ARM hardfloat calling-convention handling, legacy MSVC `<stdint.h>` fallback typedefs, `VK_NO_STDDEF_H` / `VK_NO_STDINT_H`.
- **Dependencies:** Compiler/platform predefines (`_WIN32`, `__ANDROID__`, `__ARM_ARCH`, `_MSC_VER`).
- **Integration role:** All Vulkan function declarations depend on these macros for binary-compatible calling conventions.
- **Risks:** Incorrect macro setup can produce silent ABI breakage; Android ARM special case is especially sensitive.
- **Study notes:** This file is tiny but critical: wrong calling convention here invalidates the whole API boundary.

### `sources/graphics/vulkan-headers/include/vulkan/vulkan.cppm`
- **Purpose:** C++20 named module (`export module vulkan;`) wrapping Vulkan C and Vulkan-Hpp APIs with exported symbols/types.
- **Important symbols/configuration:** `VULKAN_HPP_CXX_MODULE`, experimental warning macro, `VULKAN_HPP_STATIC_ASSERT(VK_HEADER_VERSION == 352)`, platform/compiler diagnostic guards, massive `using ::PFN_*` export surface.
- **Dependencies:** `<vulkan/vulkan.h>`, Vulkan-Hpp headers (`vulkan.hpp`, `vulkan_raii.hpp`, etc.), `std` module, compiler module support.
- **Integration role:** Single import point for C++ module consumers to access Vulkan function-pointer types and C++ wrappers consistently.
- **Risks:** Header-version mismatch trips static assert, module support/compiler flags vary by toolchain, and generated export set is high-churn across Vulkan updates.
- **Study notes:** Treat as generated artifact; diffs are mostly registry-driven and should be reviewed for version/compat impacts, not hand-edited style.

### `sources/graphics/vulkan-headers/include/vulkan/vulkan.h`
- **Purpose:** Umbrella C header that includes core Vulkan plus platform/extension-specific headers behind feature macros.
- **Important symbols/configuration:** Include gates like `VK_USE_PLATFORM_ANDROID_KHR`, `VK_USE_PLATFORM_WIN32_KHR`, `VK_ENABLE_BETA_EXTENSIONS`, `VK_USE_PLATFORM_OHOS`, etc.
- **Dependencies:** `vk_platform.h`, `vulkan_core.h`, and system headers per platform (`windows.h`, `xcb/xcb.h`, `X11/Xlib.h`, etc.).
- **Integration role:** Primary include entrypoint for C consumers; controls platform surface/API availability via preprocessor contract.
- **Risks:** Defining inconsistent platform macros can cause missing declarations or platform header conflicts.
- **Study notes:** Build-system macro policy determines the visible Vulkan API surface from this file.

### `sources/graphics/vulkan-headers/include/vulkan/vulkan_android.h`
- **Purpose:** Android-specific Vulkan extension declarations (surface creation, AHardwareBuffer interop, external format resolve).
- **Important symbols/configuration:** `VK_KHR_android_surface`, `VK_ANDROID_external_memory_android_hardware_buffer`, `VK_ANDROID_external_format_resolve`, associated `*_SPEC_VERSION`, structs, and `PFN_vk*` prototypes.
- **Dependencies:** Forward-declared `ANativeWindow`/`AHardwareBuffer`; relies on core Vulkan types and loader proc conventions.
- **Integration role:** Bridges Vulkan with Android native windowing and external memory pathways used by media/camera/compositor pipelines.
- **Risks:** Lifetime/ownership misuse of `ANativeWindow` and `AHardwareBuffer`, incorrect `pNext` chains for format-properties queries, and extension enablement mismatches.
- **Study notes:** Pay attention to v1/v2 format-property struct differences (`VkFormatFeatureFlags` vs `VkFormatFeatureFlags2`).

### `sources/graphics/vulkan-headers/include/vulkan/vulkan_beta.h`
- **Purpose:** Declares provisional/beta or gated extensions and vendor experimental APIs not always present in standard builds.
- **Important symbols/configuration:** Includes `VK_KHR_portability_subset` plus vendor sets like `VK_AMDX_shader_enqueue`, `VK_NV_cuda_kernel_launch`, `VK_NV_displacement_micromap`, `VK_AMDX_dense_geometry_format`, with related structs/procs.
- **Dependencies:** Core Vulkan types, pipeline/AS/ray-tracing-related types, optional inclusion via `VK_ENABLE_BETA_EXTENSIONS` from umbrella header.
- **Integration role:** Enables early adoption/testing of non-final or specialized functionality in toolchains that opt in.
- **Risks:** API instability across SDK/spec revisions, portability concerns, and potential feature probing mistakes if app assumes broad availability.
- **Study notes:** Treat every symbol here as opt-in and capability-gated at runtime; avoid hard assumptions across drivers.

### `sources/graphics/vulkan-headers/include/vulkan/vulkan_directfb.h`
- **Purpose:** Declares `VK_EXT_directfb_surface` integration for DirectFB-based surface creation/presentation support queries.
- **Important symbols/configuration:** `VK_EXT_DIRECTFB_SURFACE_SPEC_VERSION`, `VkDirectFBSurfaceCreateInfoEXT`, `PFN_vkCreateDirectFBSurfaceEXT`, `PFN_vkGetPhysicalDeviceDirectFBPresentationSupportEXT`.
- **Dependencies:** DirectFB interfaces (`IDirectFB`, `IDirectFBSurface`) and core Vulkan instance/physical-device types.
- **Integration role:** Platform bridge for legacy/embedded Linux environments using DirectFB windowing paths.
- **Risks:** Narrow platform relevance, dependency availability in modern toolchains, and queue-family support checks being easy to skip incorrectly.
- **Study notes:** Useful mainly in embedded stacks; in mainstream desktop Linux, Wayland/X11 paths are typically more relevant.

