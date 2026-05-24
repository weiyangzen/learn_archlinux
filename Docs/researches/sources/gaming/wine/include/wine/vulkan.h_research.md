# Research: sources/gaming/wine/include/wine/vulkan.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/include/wine/vulkan.h`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/include/wine/vulkan.h/chunk-710728b716fd-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/include/wine/vulkan.h/chunk-710728b716fd-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/include/wine/vulkan.h/chunk-710728b716fd-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/include/wine/vulkan.h/chunk-710728b716fd-00004-of-00005_research.md` |
| 5 | 1048576-1146344 | `Docs/researches/chunks/sources/gaming/wine/include/wine/vulkan.h/chunk-710728b716fd-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-710728b716fd-00001-of-00005`

### `sources/gaming/wine/include/wine/vulkan.h` (chunk 1/5)

**Purpose**
- Auto-generated Vulkan C header for Wine (`vk.xml` + `video.xml`), providing ABI-stable type/macros/enums/constants for Vulkan core, extensions, and Vulkan Video.
- Acts as a compatibility surface across Windows-style Wine code and Unix-side Vulkan usage.

**Important symbols / configuration**
- Generation/guarding:
  - `/* Automatically generated ... DO NOT EDIT */`
  - Include guard `__WINE_VULKAN_H`.
- Calling/ABI macros:
  - `VKAPI_CALL`, `VKAPI_PTR`, `WINE_VK_ALIGN`.
  - `WINE_UNIX_LIB` branch sets `VK_NO_PROTOTYPES` and neutral call/align macros.
- Platform-facing typedefs/forwards:
  - X11 (`Window`, `Display`) unless `WINE_VULKAN_NO_X11_TYPES`.
  - Android (`AHardwareBuffer`, `ANativeWindow`), Metal/Objective-C (`CAMetalLayer`, `MTL*`), OHOS (`OHNativeWindow`).
- Version/config macros:
  - `VK_API_VERSION_1_0..1_4`, `VK_HEADER_VERSION 350`, `VK_HEADER_VERSION_COMPLETE`.
  - `VK_MAKE_API_VERSION`, `VK_MAKE_VIDEO_STD_VERSION`, `VKSC_API_VERSION_1_0`.
- Handle model:
  - `VK_DEFINE_HANDLE` / `VK_DEFINE_NON_DISPATCHABLE_HANDLE`.
  - `VK_USE_64_BIT_PTR_DEFINES` is defined as `0` in this generated output, so non-dispatchable handles are integer-style (`uint64_t`) in this configuration.
- Massive extension + spec-version macro table:
  - `VK_*_EXTENSION_NAME`, `VK_*_SPEC_VERSION` for AMD/ARM/EXT/KHR/NV/QCOM/etc.
- Type system breadth in this chunk:
  - Core aliases (`VkFlags`, `VkFlags64`, many `typedef VkFlags ...`).
  - Vulkan Video std enums (`StdVideoAV1*`, `StdVideoH264*`, `StdVideoH265*`, `StdVideoVP9*`).
  - Core and extension enums/bitmasks: access flags, buffer/image usage, formats, descriptor/pipeline/device/object enums, etc.
  - 64-bit flag constants represented as `static const` (e.g., `VK_ACCESS_2_*`, `VK_FORMAT_FEATURE_2_*`, `VK_PIPELINE_CREATE_2_*`).

**Dependencies**
- Direct includes: `<windef.h>`, `<stdint.h>`.
- Semantic dependency on Khronos registry XML schemas and Wine’s generation pipeline.
- Build behavior depends on preprocessor environment (`WINE_UNIX_LIB`, `__OBJC__`, `WINE_VULKAN_NO_X11_TYPES`, pointer-size/ABI macros).

**Integration role**
- Foundational contract header used across Wine Vulkan components and likely wrappers/loader glue.
- Normalizes extension aliases (KHR/EXT/NV synonyms) so Wine code can compile against multiple naming generations.
- Provides the canonical IDs/flags needed for dispatch tables, struct packing compatibility, and feature negotiation.

**Risks / pitfalls**
- Regeneration-only file: manual edits will be lost and can desync with XML truth.
- ABI sensitivity: macro toggles (`VK_USE_64_BIT_PTR_DEFINES`, call conventions, align macros) can break handle/layout assumptions if inconsistent across units.
- Alias-heavy surface (`*_KHR`, `*_EXT`, `*_NV` remaps) can hide semantic drift if code assumes synonyms are always identical.
- Very large enum/constant surface increases compile-time and chance of accidental symbol collisions in mixed headers.
- Chunk is partial (ends mid `VkPipelineStageFlagBits`), so downstream structs/prototypes and later enums are not visible here.

**Study notes**
- Treat as generated API inventory, not handwritten logic.
- For targeted understanding, index by pattern:
  - `VK_*_EXTENSION_NAME` (feature presence),
  - `Vk*FlagBits2` / `static const` (64-bit feature bits),
  - `typedef ...KHR = ...` (alias chains).
- When debugging runtime feature issues, cross-check:
  1. extension name macro,
  2. relevant enum/flag bits,
  3. handle/type alias path (core vs KHR/EXT/NV).

### Chunk 2: `chunk-710728b716fd-00002-of-00005`

## CHUNK Notes — `sources/gaming/wine/include/wine/vulkan.h` (bytes 262144–524288)

**Purpose**
- This chunk is a large ABI definition block for Wine’s Vulkan header: enum values, flag bitmasks, struct/union layouts, and callback typedefs used to match Vulkan API binary interfaces.
- It heavily covers synchronization/pipeline stage flags, `VkStructureType` IDs, video codec std types (H.264/H.265/AV1/VP9), ray tracing/acceleration structures, descriptor mapping, and core create-info structs.

**Important symbols and configuration**
- Synchronization and pipeline stages:
  - `VkPipelineStageFlagBits`, `VkPipelineStageFlagBits2` + many `_KHR/_EXT/_NV` aliases.
- Massive structure-type registry:
  - `VkStructureType` includes core and extension IDs; aliases map renamed/promoted symbols.
- Result/error surface:
  - `VkResult` includes standard and extension-specific status/error codes.
- Video standard payload structs:
  - `StdVideo*` families for decode/encode state and parameter sets.
- ABI/layout-critical definitions:
  - Frequent `WINE_VK_ALIGN(8)` on handles, addresses, sizes, and union members.
  - Function pointer typedefs (`PFN_vk*`) for allocation/debug callbacks.

**Dependencies**
- Relies on prior type/macro definitions not shown in this chunk: `Vk*` base types, `VkFlags64`, `WINE_VK_ALIGN`, many `STD_VIDEO_*` constants/enums, `VKAPI_PTR`, size macros.
- Depends on extension namespace compatibility (`KHR/EXT/NV/ARM/QCOM/HUAWEI/VALVE/...`) being consistent with loader/driver expectations.

**Integration role**
- Serves as contract glue between Wine, Vulkan loader, and host drivers.
- Ensures extension-rich APIs (video, RT, synchronization2, descriptor buffer, data graph/tensor, etc.) are representable with correct numeric IDs and memory layout.

**Risks**
- Alias/value drift risk: if upstream Vulkan registry changes, stale constants break compatibility subtly.
- ABI risk from packing/alignment mismatches in unions/bitfields/pointer-bearing structs.
- High maintenance surface: very large enum spaces and vendor extensions increase regression probability.
- Partial-chunk caveat: starts/ends mid-definition (`VkDeviceQueueCreateInfo` truncated), so full context validation requires adjacent chunks.

**Study notes**
- Track this file as schema-like generated data rather than hand-edited logic.
- For debugging, prioritize:
  - `VkStructureType` numeric correctness.
  - `WINE_VK_ALIGN(8)` placement on 64-bit fields.
  - `StdVideo*` pointer graph consistency and array bounds constants.
- Cross-check with Vulkan XML/upstream headers when investigating extension-specific failures.

### Chunk 3: `chunk-710728b716fd-00003-of-00005`

## `sources/gaming/wine/include/wine/vulkan.h` (chunk `00003/00005`)

**Purpose**
- This chunk is a large ABI-definition block of Vulkan C structs/unions used by Wine’s Vulkan layer.
- It mirrors core Vulkan plus many extension/vendor types (KHR/EXT/NV/AMD/ARM/QCOM/VALVE/HUAWEI/MSFT/INTEL), so Wine can marshal app-visible Vulkan data exactly.

**Important symbols / configuration**
- ABI-sensitive layout marker: `WINE_VK_ALIGN(8)` appears on 64-bit fields/handles to enforce packing/alignment compatibility.
- Core creation/config structs shown here include `VkInstanceCreateInfo`, `VkDeviceCreateInfo`, `VkGraphicsPipelineCreateInfo`, `VkComputePipelineCreateInfo`, `VkPipelineLayoutCreateInfo`, `VkFramebufferCreateInfo`.
- Synchronization/data-movement path includes `VkDependencyInfo`, `VkMemoryBarrier2`, `VkImageMemoryBarrier2`, `VkBufferMemoryBarrier`, `VkCopy*Info2`, `VkBlitImageInfo2`.
- Feature/property query chain is heavily represented: `VkPhysicalDevice*Features*` and `VkPhysicalDevice*Properties*`, including umbrella versions `VkPhysicalDeviceVulkan11/12/13/14Features` and `...Properties`.
- Extension aliasing pattern is frequent, e.g. `typedef X YKHR`, `YEXT`, `YNV`, etc. (same binary layout, different API names).

**Dependencies**
- Depends on prior declarations of Vulkan handles/enums/flags (`VkStructureType`, `VkImage`, `VkPipelineStageFlags2`, etc.).
- Uses C runtime/system types like `size_t`, fixed-width integers, plus platform-specific handle types (`HANDLE`, `LPCWSTR`, `SECURITY_ATTRIBUTES`, `DWORD`) and Unix fd-based fields (`int fd`).
- Relies on Vulkan `pNext` extensibility convention across most structs (`sType` + `pNext`).

**Integration role**
- Acts as contract surface between Windows apps, Wine, loader/ICD, and driver-facing Vulkan calls.
- Enables extension negotiation and capability queries by defining exact payload types used in chained feature/property discovery and pipeline/memory/sync configuration.
- Bridges cross-platform interop paths (Win32 handles and POSIX FDs) inside one header.

**Risks**
- ABI break risk if alignment/packing differs from official Vulkan headers.
- High churn risk: extension additions/renames can drift from upstream registry.
- Alias maintenance risk: wrong `KHR/EXT/NV` typedef pairing can silently misroute feature handling.
- `pNext` chain safety risk: incorrect `sType`/struct pairing can cause undefined behavior at runtime.
- This chunk ends mid-declaration (`VkPipelineRasterizat...`), so local context is incomplete.

**Study notes**
- Read this file as generated schema, not business logic.
- Track by domains: creation, sync/copies, memory/external memory, pipelines, physical-device features/properties.
- For debugging, focus first on `sType + pNext` chains, alias typedefs, and `WINE_VK_ALIGN(8)` placements.

### Chunk 4: `chunk-710728b716fd-00004-of-00005`

### `sources/gaming/wine/include/wine/vulkan.h` (chunk `00004/00005`)

**Purpose**
- This chunk is a large ABI declaration block for Vulkan in Wine: it defines many `Vk*` structs, extension aliases, function-pointer typedefs (`PFN_vk*`), and direct prototypes (`vk*`) under `#ifndef VK_NO_PROTOTYPES`.
- It is interface-only (no logic), intended to keep compile-time and call ABI compatibility with upstream Vulkan plus many vendor/extension paths.

**Important symbols / configuration**
- Heavy use of extension aliasing, e.g. core↔KHR↔EXT typedef reuse (`VkRenderingInfo`/`VkRenderingInfoKHR`, `VkSubmitInfo2`/`VkSubmitInfo2KHR`, etc.).
- ABI-sensitive layout annotations via `WINE_VK_ALIGN(8)` on handles/64-bit fields in many structs (`VkPresentWait2InfoKHR`, `VkPushConstantsInfo`, `VkSwapchainTimingPropertiesEXT`, video structs, etc.).
- Major struct families in this chunk:
  - Pipeline/rendering state (`VkPipeline*CreateInfo*`, `VkRenderPass*`, `VkRendering*`).
  - Present/swapchain/surface (`VkPresentInfoKHR`, `VkSwapchainCreateInfoKHR`, present timing/scaling structs).
  - Sync/submission (`VkSubmitInfo`, `VkSubmitInfo2`, timeline semaphore structs).
  - Shader/ray tracing/micromap/tensor/datagraph/video encode/decode capability + session structs.
- Massive command/function coverage through:
  - `PFN_vk...` typedefs for dynamic dispatch.
  - Matching exported prototypes when prototypes are enabled.

**Dependencies**
- Depends on prior definitions of Vulkan base types/enums/handles (`VkStructureType`, `VkFormat`, `VkPipelineLayout`, etc.).
- Pulls in platform-native types for surface interop: Wayland (`wl_display`, `wl_surface`), Win32 (`HINSTANCE`, `HWND`, `HANDLE`), Xlib (`Display`, `Window`, `VisualID`).
- Depends on vendor/std-video types (`StdVideo*`) for video encode/decode structs.

**Integration role**
- Central contract layer used by Wine Vulkan loader/translation code and any modules that resolve/forward Vulkan entry points.
- Enables both static-call and dynamic-call paths (prototype declarations + `PFN_vk*` signatures), including many extension/vendor commands that games/drivers may probe at runtime.

**Risks**
- ABI drift risk: wrong field order/alignment/constness would break binary compatibility or cause subtle memory corruption.
- Alias consistency risk: mismatches between core/KHR/EXT synonyms can create duplicate or conflicting call paths.
- Platform-conditional risk: mixed Win32/X11/Wayland type declarations require correct include ordering/guards.
- Ongoing maintenance burden due to rapid Vulkan extension growth and vendor-specific APIs.

**Study notes**
- Treat this as generated/spec-synced interface data; edits should be minimized and validated against Vulkan headers/spec versions.
- When debugging call failures, compare both `PFN_vk...` typedef and `vk...` prototype signatures in this file first.
- Focus review on `WINE_VK_ALIGN(8)` usage and extension alias pairs; those are highest ABI-sensitivity points in this chunk.

### Chunk 5: `chunk-710728b716fd-00005-of-00005`

## `sources/gaming/wine/include/wine/vulkan.h` (Chunk `00005/00005`)

### Purpose
This tail chunk is the generated/maintained Vulkan dispatch surface for Wine: it declares a very large set of Vulkan entry-point prototypes, then groups function names and extension names into macro lists used for loader/dispatch table generation.

### Important symbols and configuration
- `#ifndef VK_NO_PROTOTYPES ... #endif`: raw Vulkan function prototypes are emitted unless prototype suppression is enabled.
- Function prototype block (this chunk includes mostly `vkGet*`, sync/memory ops, queue submit/present, descriptor updates, etc.), including core + alias/extension variants (`KHR`, `EXT`, `NV`, `ARM`, etc.).
- `ALL_VK_DEVICE_FUNCS`: macro list of device-level commands wrapped in `USE_VK_FUNC(...)`.
- `ALL_VK_CLIENT_DEVICE_EXTS`: macro list of client-visible device extensions via `USE_VK_EXT(...)`.
- `ALL_VK_DEVICE_EXTS`: extends client device extensions with platform/FD-specific ones (`dma_buf`, `fd`, `metal`, DRM modifiers, etc.).
- `ALL_VK_INSTANCE_FUNCS`: instance-level function list (`vkCreateDevice`, physical-device queries, surface/platform functions, debug utils/report).
- `ALL_VK_CLIENT_INSTANCE_EXTS` and `ALL_VK_INSTANCE_EXTS`: instance extension allowlists (client subset + platform extras like wayland/xlib/metal/macos/headless).

### Dependencies
- Depends on macro contracts defined elsewhere: `USE_VK_FUNC`, `USE_VK_EXT`.
- Depends on prior type/handle declarations in the same header or included Vulkan headers (`VkDevice`, `VkInstance`, `Vk*Info*`, platform types like `Display`, `HANDLE`, `wl_display`).
- Platform-specific prototypes imply conditional platform header dependencies (Win32/Xlib/Wayland/Metal/MacOS surfaces).

### Integration role
- Acts as a single source of truth for:
  - which Vulkan commands Wine tries to resolve into dispatch tables,
  - which instance/device extensions are considered supported/requestable paths.
- Macro lists likely feed code generation or repeated include patterns to build function-pointer structs, stubs, and extension negotiation logic consistently.

### Risks
- Drift risk: function prototype set, `ALL_VK_*_FUNCS`, and `ALL_VK_*_EXTS` can get out of sync.
- Alias duplication risk (`core` vs `KHR/EXT`) may cause double-resolution or inconsistent fallback behavior if loader logic is fragile.
- Platform extension overexposure risk if extension list is broader than backend capability checks.
- This chunk begins mid-token (`sult ...`), so boundary integrity should be verified in full-file context.

### Study notes
- Verify where `USE_VK_FUNC`/`USE_VK_EXT` are expanded to understand dispatch struct layout and load-time failure handling.
- Compare these lists against upstream Vulkan XML generation source if this file is auto-derived.
- Audit extension gating path: “listed here” vs “actually enabled/advertised at runtime” for Wine Vulkan driver/backend combinations.
