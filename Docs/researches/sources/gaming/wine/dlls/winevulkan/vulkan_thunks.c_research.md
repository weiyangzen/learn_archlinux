# Research: sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c`
Chunk count: 13

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00001-of-00013_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00002-of-00013_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00003-of-00013_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00004-of-00013_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00005-of-00013_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00006-of-00013_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00007-of-00013_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00008-of-00013_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00009-of-00013_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00010-of-00013_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00011-of-00013_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00012-of-00013_research.md` |
| 13 | 3145728-3385894 | `Docs/researches/chunks/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c/chunk-7c648919a0bf-00013-of-00013_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7c648919a0bf-00001-of-00013`

## `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk `7c648919a0bf-00001-of-00013`)

### Purpose
This chunk is the auto-generated ABI bridge layer for Wine Vulkan thunking, specifically the **32-bit structure definitions** (`*32`) used to marshal Vulkan data across ABI boundaries (likely WoW64-style 32-bit guest to host representation).

### Important symbols / configuration
- File header: generated from `vk.xml` + `video.xml`; marked **DO NOT EDIT**.
- Includes:
  - `config.h`
  - `vulkan_private.h`
- Debug channel setup:
  - `WINE_DEFAULT_DEBUG_CHANNEL(vulkan);`
- Core pattern:
  - `PTR32` for 32-bit pointer fields
  - `DECLSPEC_ALIGN(8)` to preserve Vulkan-required alignment for 64-bit handles/sizes.
- Massive coverage of Vulkan structs and aliases:
  - Base/core (`VkInstanceCreateInfo32`, `VkDeviceCreateInfo32`, `VkMemoryAllocateInfo32`, etc.)
  - KHR/EXT/NV/ARM/QCOM/HUAWEI/VALVE/MSFT vendor/extension variants
  - Video codec std types (`StdVideo*32`)
  - Ray tracing / micromap / descriptor buffer / tensor / data graph / sync2 / maintenance feature families.
- Alias normalization examples:
  - `typedef VkAttachmentReference232 VkAttachmentReference2KHR32;`
  - Similar KHR/EXT aliasing repeated throughout.

### Dependencies
- Depends on Vulkan type universe and extension enums/types from Wine Vulkan headers.
- Depends on Wine portability macros/types (`PTR32`, `DECLSPEC_ALIGN`, Win32 types like `DWORD`, `BOOL`).
- This chunk itself has **type declarations only**; no callable thunks shown yet.

### Integration role
This is foundational schema for later thunk/conversion functions in the same generated file: conversion code will read/write these `*32` layouts when translating API calls and structure chains (`pNext`) between guest and host ABI/layouts.

### Risks
- ABI/layout drift risk when Vulkan XML updates and generated code is stale.
- High fragility around:
  - pointer-sized fields encoded as `PTR32`
  - alignment-sensitive 64-bit members
  - nested/union/pNext-heavy structures.
- Easy to break if manually edited (and edits would be overwritten by regeneration).
- Chunk ends mid-struct (`VkPhysicalDeviceVulkan14Features32`), so semantic completeness requires later chunks.

### Study notes
- Treat this file as generated artifact; investigate generator scripts for logic changes.
- Learn the naming convention:
  - `OriginalType` -> `OriginalType32` (32-bit mirror)
  - direct aliasing for KHR/EXT compatibility types.
- For debugging thunk bugs, focus on:
  - struct packing/alignment mismatches
  - `pNext` chain type coverage
  - size/count fields paired with `PTR32` pointers.

### Chunk 2: `chunk-7c648919a0bf-00002-of-00013`

## CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (bytes 262144–524288)

**Purpose**
- This chunk is the ABI-bridge core for Wine Vulkan thunks: it defines many `*32` struct mirrors and conversion routines that transform Win32-facing Vulkan inputs into host Vulkan structs before dispatch.
- It also includes handle unwrapping logic (`wine_vk_unwrap_handle`) to map Wine wrapper handles to host driver handles.

**Important symbols / configuration**
- `Vk*32` typedefs: 32-bit layout variants of Vulkan core/extension structs (especially pipeline, render, swapchain, ray tracing, video encode/decode, micromap, tensor, etc.).
- `convert_*_win32_to_host(...)`: main conversion functions; often recurse through nested structs and arrays.
- `#ifdef _WIN64` parallel paths: separate conversion behavior for Win64 callers vs Win32 callers.
- `conversion_context_alloc(ctx, ...)`: allocator used for temporary converted trees/lists.
- `UlongToPtr` / `PtrToUlong`: pointer-width translation helpers.
- `VkBaseInStructure32` traversal of `pNext` chains with `switch (sType)` dispatch.
- `FIXME("Unhandled sType ...")` and `FIXME("Unexpected pNext")`: explicit unsupported-path markers.

**Dependencies**
- Vulkan headers/types (core + many vendor/extensions).
- Wine Vulkan wrapper objects and resolvers like `vulkan_device_memory_from_handle`, `vulkan_swapchain_from_handle`, `vulkan_*_from_handle`.
- Windows ABI helpers/types (`SECURITY_ATTRIBUTES32`, `HANDLE`, `LPCWSTR`, etc.).
- Internal thunk infrastructure (`conversion_context`, logging macros, wrapper handle model).

**Integration role**
- Sits between Windows application Vulkan calls and host Vulkan ICD calls.
- Ensures:
  - pointer-size-safe struct marshaling,
  - host-handle substitution for wrapped objects,
  - extension `pNext` chain reconstruction where implemented.
- High-impact call families in this chunk: memory binding, command buffer begin/inheritance, render pass/dynamic rendering, copy/blit operations, acceleration structure/micromap, and Vulkan video encode/decode paths.

**Risks / fragility**
- Many converters reject/ignore unknown `pNext` entries (`FIXME`), so newer extension chains can be silently dropped in behavior.
- Some paths assume single-element optional structs (`count=1` conversions), which is correct for many Vulkan fields but easy to misuse if schema evolves.
- Mixed shallow/deep copies: many pointers are passed through directly; correctness depends on caller-side memory lifetime and ABI compatibility.
- Handle unwrapping coverage is selective by object type; missing cases may leak wrapped handles to host.
- Very large extension surface means regression risk when Vulkan spec/extensions expand.

**Study notes**
- Pattern to learn: `sType/pNext` reset, field copy, then `pNext` chain rebuild via per-`sType` allocations.
- Prioritize auditing `FIXME` branches to identify unsupported real-world extensions.
- Good verification targets:
  - deep `pNext` chains (video + rendering + descriptor buffer features),
  - nested arrays/pointer-arrays (`ppUsageCounts`, `ppGeometries`),
  - handle-bearing structs (memory/swapchain/tensor) for unwrap correctness.
- This chunk indicates mostly generated/mechanical glue with hand-maintained edge handling; review should focus on coverage gaps rather than algorithmic logic.

### Chunk 3: `chunk-7c648919a0bf-00003-of-00013`

## Chunk Notes: [vulkan_thunks.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c) (bytes 524288–786432)

### Purpose
This chunk is a large marshaling layer for Wine Vulkan thunking, mainly converting Windows-side Vulkan structs (`*32` and some Win64 handle forms) into host Vulkan structs before driver calls, plus a smaller reverse path for feedback fields (`host_to_win32`).

### Important symbols and configuration
- Core pattern:
  - `convert_<VkType>_win32_to_host(...)`
  - `convert_<VkType>_array_win32_to_host(...)`
  - extension-chain walkers on `pNext` via `VkBaseInStructure32` + `switch (sType)`
- Memory/context:
  - `conversion_context_alloc(ctx, ...)` for per-call temporary converted objects/arrays.
- Pointer/handle bridge:
  - `UlongToPtr`, `PtrToUlong`
  - handle mapping helpers like `vulkan_command_buffer_from_handle(...)`, `vulkan_physical_device_from_handle(...)`.
- Diagnostics/fallback:
  - `FIXME("Unhandled sType %u.\n", ...)`
  - `FIXME("Unexpected pNext\n")`
- Build split:
  - `#ifdef _WIN64` variants for native-width Windows structs.

### Dependencies
- Vulkan core + many extension structs/enums (`VK_STRUCTURE_TYPE_*`, ray tracing, descriptor buffer, video, ARM data graph, etc.).
- Wine runtime/helpers/macros (`FIXME`, pointer helpers, handle translation wrappers).
- Assumes paired 32-bit mirror struct definitions exist for each supported Vulkan struct.

### Integration role
This code sits on the ABI boundary between guest app ABI and host driver ABI. It ensures:
- pointer width adaptation (32-bit guest pointers to host pointers),
- nested array conversion,
- `pNext` chain reconstruction for extension structs,
- selective back-propagation for mutable output-side data (e.g., pipeline creation feedback).

### Risks and correctness hotspots
- **Potential incomplete copy bug:** `convert_VkPipelineCreationFeedback_array_win32_to_host()` allocates output but does not copy fields from input; downstream code may read uninitialized feedback structs.
- **Extension coverage drift:** unknown `sType` only logs `FIXME`; new Vulkan extensions can silently lose behavior.
- **`pNext` strictness mismatch:** many converters reject any `pNext` (`Unexpected pNext`), which can break apps using valid but unimplemented extension chains.
- **Selector union handling:** `convert_VkDescriptorMappingSourceDataEXT_win32_to_host()` uses multiple `if` checks (not `else if`); correct only if `selector` is guaranteed single-valued, risky if treated as flags.
- **Shallow pointer forwarding:** several fields are passed as raw pointers (`UlongToPtr`) without deep copy; lifetime/ownership assumptions must match call boundaries.

### Study notes
- The file appears largely generated from Vulkan registry metadata, then patched for Wine-specific handle conversion.
- Good review strategy:
  1. Compare each `pNext` switch against current Vulkan extension sets used by wrapped entry points.
  2. Audit all `FIXME("Unexpected pNext")` cases for now-valid extension chains.
  3. Verify host-to-win32 back-copy paths for all structs containing output pointers/feedback.
  4. Add targeted tests around complex chains (descriptor mapping EXT, pipeline creation feedback, data graph ARM, video profile chains).

### Chunk 4: `chunk-7c648919a0bf-00004-of-00013`

## Chunk: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (`chunk-7c648919a0bf-00004-of-00013`)

### Purpose
This chunk is part of Wine’s Vulkan thunk layer that converts Win32-side Vulkan create-info structures (notably `VkDeviceCreateInfo32` and nested `pNext` chains) into host-native Vulkan structs before forwarding calls to the Unix/host driver.

### Important symbols / configuration
- `convert_VkDeviceQueueCreateInfo_win32_to_host(...)`
- `convert_VkDeviceQueueCreateInfo_array_win32_to_host(...)`
- `convert_char_pointer_array_win32_to_host(...)`
- `convert_VkPhysicalDevice_array_win32_to_host(...)`
- `convert_VkDeviceCreateInfo_win32_to_host(...)`
- `conversion_context_alloc(ctx, size)`: allocator for all converted transient structs.
- `UlongToPtr(...)`: 32-bit pointer/handle unpacking.
- `VkBaseInStructure32` iteration + `VkBaseOutStructure` chaining:
  - walks input `pNext`
  - allocates per-`sType` output extension
  - copies fields
  - appends into output `pNext` list via `out_header`.
- `FIXME("Unhandled sType %u.\n", in_header->sType);`: fallback for unsupported extension structs.
- `_WIN64` guard is visible around adjacent conversion code, indicating WOW64/ABI-bridge handling paths are conditionally compiled.

### Dependencies
- Vulkan core + many extension struct definitions (`VkPhysicalDevice*Features*`, `VkDevice*CreateInfo*`, etc.).
- Wine handle/object mapping, e.g. `vulkan_physical_device_from_handle(...)`.
- Wine utility/macros (`UlongToPtr`, `FIXME`) and conversion-context memory lifetime management.

### Integration role
- Sits on the device-creation hot path: converts queue create infos, extension name arrays, physical-device arrays, and a very large `pNext` feature chain.
- Acts as ABI glue between 32-bit Windows app expectations and host Vulkan ABI/layout.
- Critical for extension-heavy apps: missing/incorrect conversion directly affects feature negotiation and device creation success.

### Risks
- Coverage risk: huge `switch` tables are easy to desync from new Vulkan `sType`s; unhandled entries only log `FIXME`.
- Maintenance risk: duplicated/near-duplicated case lists (including `...32` input variants) increase copy/paste error probability.
- Data-mapping risk: wrong field copy or wrong struct pairing (`Foo32` -> `Foo`) can silently misreport capabilities.
- Lifetime assumptions: all converted pointers rely on `conversion_context` lifetime correctness.
- This chunk ends mid-case, so full control flow/completeness for this function is not visible here.

### Study notes
- Trace callsites that consume `convert_VkDeviceCreateInfo_win32_to_host` output during `vkCreateDevice`.
- Compare this switch coverage against Vulkan header `VK_STRUCTURE_TYPE_*` set used by Wine’s targeted API version.
- Audit default `FIXME` hit frequency in logs for real-world titles to prioritize missing `sType` support.
- Verify helper conversions (`ppEnabled*Names`, physical-device handle mapping) for alignment and lifetime assumptions across 32/64-bit boundaries.

### Chunk 5: `chunk-7c648919a0bf-00005-of-00013`

### `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk `7c648919a0bf-00005-of-00013`)

**Purpose**
- This chunk is a large mid-file block of Wine Vulkan ABI translation helpers.
- It converts Vulkan structs between Windows-side layouts (`*32`, and some win64 variants) and host-native Vulkan structs, especially for create-info structs with `pNext` chains.
- It also includes selected reverse conversions (`host_to_win32`) for output/feedback data.

**Important symbols and patterns**
- Core alloc/copy flow:
  - `conversion_context_alloc(ctx, sizeof(...))`
  - `UlongToPtr(...)` / `PtrToUlong(...)` for 32-bit pointer marshalling
  - `memcpy(...)` for fixed arrays/byte payloads
- Repeated conversion pattern:
  - Initialize base fields (`sType`, `pNext = NULL`, scalar members)
  - Walk `pNext` chain via `VkBaseInStructure32`/`VkBaseInStructure`
  - `switch (in_header->sType)` and append converted extension structs
- Prominent converters in this chunk:
  - Pipeline-related: `convert_VkGraphicsPipelineCreateInfo_win32_to_host`, `convert_VkRayTracingPipelineCreateInfoKHR/NV_win32_to_host`, plus matching partial `*_host_to_win32` for creation feedback.
  - Render pass and subpass trees: `convert_VkRenderPassCreateInfo*`, `convert_VkSubpassDescription*`, `convert_VkAttachment*`.
  - Resource creation: `convert_VkImageCreateInfo*`, `convert_VkImageViewCreateInfo*`, `convert_VkSwapchainCreateInfoKHR_win32_to_unwrapped_host`.
  - Sync/object creation: `convert_VkFenceCreateInfo*`, `convert_VkSemaphoreCreateInfo*`.
  - Video and codec parameter translation: AV1/H264 session/profile/session-parameters structs and nested std headers.
  - Performance counter structs and shader instrumentation descriptors.
- Error/coverage markers:
  - `FIXME("Unhandled sType %u.\n", ...)`
  - `FIXME("Unexpected pNext\n")`

**Dependencies**
- Vulkan type universe: many core + extension structs (`KHR`, `EXT`, `NV`, `QCOM`, `ARM`, `VALVE`, etc.).
- Wine Vulkan handle helpers:
  - `wine_vk_unwrap_handle(...)`
  - `vulkan_swapchain_from_handle(...)`
  - `vulkan_device_memory_from_handle(...)`
- Windows interop types/functions:
  - `SECURITY_ATTRIBUTES32`, `HINSTANCE`, `HWND`, wide strings, callback pointer casts.
- Internal helper converters for nested arrays/structs (many called from this chunk, defined elsewhere in file).

**Integration role**
- Acts as the marshaling boundary between Windows app ABI and host Vulkan driver ABI inside Wine’s thunk layer.
- Ensures `vkCreate*`/query calls can pass complex nested structs and extension chains correctly across architecture/ABI boundaries.
- Reverse conversion paths propagate selected host-returned data back into Win32 memory layouts.

**Risks / correctness hotspots**
- **Extension coverage drift:** unhandled `sType` values degrade feature support; manifests as `FIXME` and missing behavior.
- **Shallow vs deep pointer handling:** many fields are pointer-reinterpreted (`UlongToPtr`) rather than deep-copied; correctness depends on call lifetime and expected ownership.
- **Asymmetric conversions:** some `host_to_win32` functions only handle specific sub-extensions (not full round-trip parity).
- **Nested structure complexity:** deep chains (graphics/raytracing/video) increase risk of missed field or wrong count propagation.
- **Handle assumptions:** unwrap/lookups assume valid wrapped handles; invalid inputs could fail hard.
- **`Unexpected pNext` paths:** several structs explicitly reject extra chain elements, potentially dropping newer extension metadata.

**Study notes**
- Treat this region as mostly generated/mechanical marshaling code; verify by pattern, not one-off logic.
- For debugging a feature, trace:
  1. top-level `convert_*CreateInfo*`
  2. `pNext` `sType` branch presence
  3. nested array converter correctness and counts
  4. reverse conversion if output data is expected.
- Missing functionality often starts with absent `sType` case or incomplete reverse path rather than core Vulkan call logic.

### Chunk 6: `chunk-7c648919a0bf-00006-of-00013`

## CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (bytes `1310720-1572864`)

### Purpose
This chunk is part of Wine’s Vulkan ABI bridge layer, focused on struct marshalling between Windows guest layouts (`*32`, some win64 paths) and host Vulkan layouts. It mainly converts request/response structs and `pNext` chains for many Vulkan extensions/features.

### Important symbols and configuration
- Core conversion patterns:
  - `convert_*_win32_to_host(...)`
  - `convert_*_host_to_win32(...)`
  - `convert_*_array_win32_to_host(...)` / reverse array helpers
- Allocation/context plumbing:
  - `conversion_context_alloc(ctx, ...)` for temporary converted objects.
  - `find_next_struct32(...)` for writing back into existing win32 `pNext` chains.
- Pointer and handle bridging:
  - `UlongToPtr(...)`, `PtrToUlong(...)` for 32-bit pointer fields.
  - Handle remapping via helpers like `vulkan_swapchain_from_handle(...)`, `vulkan_device_memory_from_handle(...)`.
- Conditional build paths:
  - `#ifdef _WIN64` paths exist for native 64-bit guest handling (often simpler / pass-through `pNext`).
- Defensive logging:
  - `FIXME("Unexpected pNext\n")`
  - `FIXME("Unhandled sType %u.\n", ...)` for unsupported chain entries.

### Dependencies
- Vulkan type system and extension enums (`VK_STRUCTURE_TYPE_*`, `Vk*` structs).
- Wine utility/macros for pointer conversion and debug logging.
- Wine Vulkan object wrappers for host-handle extraction.
- Conversion context lifetime management (assumed external).

### Integration role
- Sits on the call boundary between Windows Vulkan apps and Linux host drivers.
- Ensures ABI-safe translation of:
  - base structs (`sType`, `pNext`, scalar fields),
  - nested pointer fields,
  - extension-heavy `pNext` chains,
  - outbound write-back structs for query APIs.
- The large `VkPhysicalDeviceFeatures2_win32_to_host` switch is a key compatibility surface for feature-query/create flows across many Vulkan extensions.

### Risks / gaps observed in this chunk
- Several converters are effectively stubs/incomplete:
  - `convert_VkDeviceFaultAddressInfoKHR_array_win32_to_host(...)` allocates but does not copy elements.
  - `convert_VkDeviceFaultVendorInfoKHR_array_win32_to_host(...)` same pattern.
  - `convert_VkPresentStageTimeEXT_array_win32_to_host(...)` same pattern.
  - `convert_VkPartitionedAccelerationStructureInstancesInputNV_host_to_win32(...)` empty body.
- Many functions reject/ignore unexpected `pNext`; unsupported chains only emit `FIXME`, which can silently reduce feature behavior.
- Heavy manual/generated switch logic is high-maintenance; missing new `sType`s can cause partial feature exposure.
- Repeated `count = 1` conversions for pointer members are intentional in many cases, but easy to misuse if source semantics change.

### Study notes
- Prioritize auditing stubbed array converters and empty bodies; these are likely correctness bugs, not just missing extension support.
- Cross-check this chunk with neighboring chunks for corresponding reverse-direction coverage (symmetry often reveals missing fields).
- For regression triage, grep `FIXME("Unhandled sType` and correlate with app-required extensions.
- Treat `VkPhysicalDeviceFeatures2` conversion coverage as a critical compatibility map for modern titles/drivers.

### Chunk 7: `chunk-7c648919a0bf-00007-of-00013`

## Chunk Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk-7c648919a0bf-00007-of-00013)

### Purpose
This chunk is part of Wine’s Vulkan ABI bridge code that converts Vulkan structs between Windows-facing 32-bit layouts (`*32`) and host/native Vulkan layouts, especially for deep `pNext` chains in capability query structs.

### Important symbols / configuration
- `convert_VkPhysicalDeviceFeatures2_win32_to_host` and `convert_VkPhysicalDeviceFeatures2_host_to_win32`  
  - Massive `switch (sType)` mappers for many core/EXT/KHR/NV/etc feature structs.
  - Win32→host path allocates new host-side extension nodes with `conversion_context_alloc`.
  - Host→win32 path finds preexisting 32-bit nodes with `find_next_struct32` and fills fields.
- `UlongToPtr(...)`  
  - Used to decode 32-bit pointer fields (`pNext`, nested pointers) in win32 structs.
- `FIXME("Unhandled sType ...")` / `FIXME("Unexpected pNext")`  
  - Defensive diagnostics for unsupported chain elements or unexpected nested chains.
- `_WIN64` blocks  
  - Separate conversion logic for win64-host cases where pointer packing differs from win32 thunk path.
- Additional conversion clusters in this chunk:
  - `VkFormatProperties2`, `VkImageFormatProperties2`, `VkPhysicalDeviceImageFormatInfo2`
  - `VkPhysicalDeviceMemoryProperties2`
  - Array helpers (e.g., fragment shading rate / optical flow arrays)
  - Basic struct-copy converters (`VkPhysicalDeviceLimits`, `VkPhysicalDeviceProperties`)

### Dependencies
- Vulkan type universe (many extension structs and `VkStructureType` values).
- Wine thunk helpers/macros:
  - `conversion_context_alloc`
  - `find_next_struct32`
  - `UlongToPtr`
  - `FIXME`
- Other local converters (e.g., `convert_VkVideoProfileInfoKHR_array_win32_to_host`).

### Integration role
This code sits on the Vulkan call boundary in Wine’s `winevulkan` thunk layer. It ensures query/create structs with chained extension data are ABI-correct when crossing between guest Windows app memory layout and host Vulkan driver expectations.

### Risks
- High maintenance drift: manual `sType` switch tables can lag new Vulkan extensions.
- Chain-shape assumptions: host→win32 relies on `find_next_struct32`; missing expected node could break conversion.
- Pointer-field risk: some pointer members are forwarded directly or converted shallowly; correctness depends on call lifetime and memory ownership assumptions.
- Inconsistent handling policy:
  - Some win32→host paths `FIXME` on unknown `sType`.
  - Some host→win32 defaults silently ignore unknown nodes.

### Study notes
- Treat this as generated-pattern code: validate by symmetry between win32→host and host→win32 for each `sType`.
- Prioritize auditing structs with nested pointers/arrays (`pProfiles`, `pFixedRateFlags`, etc.) since they are most error-prone.
- For future updates, diff against Vulkan header `sType` additions and check both conversion directions.

### Chunk 8: `chunk-7c648919a0bf-00008-of-00013`

### CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (`chunk-7c648919a0bf-00008-of-00013`)

**Purpose (partial view)**
- This chunk is a large part of Wine Vulkan thunk marshalling for `VkPhysicalDeviceProperties2`-family `pNext` chains.
- It translates property structs across ABI boundaries: host ↔ Win64 and host ↔ Win32 (WOW64), including nested layered-API property arrays.

**Important symbols / configuration**
- Compile guards: `_WIN64` blocks separate Win64-specific conversion paths from generic/Win32 paths.
- Core helpers:
  - `conversion_context_alloc(ctx, sizeof(...))`: allocates converted nodes while building host-side chains.
  - `find_next_struct(...)` / `find_next_struct32(...)`: locates preexisting destination `pNext` nodes by `sType`.
  - `UlongToPtr(...)`: converts 32-bit pointer fields to host pointers in Win32->host paths.
- Key functions visible here:
  - `convert_VkPhysicalDeviceProperties2_host_to_win64`
  - `convert_VkPhysicalDeviceProperties2_win32_to_host`
  - `convert_VkPhysicalDeviceProperties2_host_to_win32`
  - `convert_VkPhysicalDeviceLayeredApiPropertiesKHR_{win32_to_host,host_to_win32,host_to_win64}`
  - Array helpers for layered API properties conversion.
- Pattern: giant `switch (in_header->sType)` per direction, with per-struct field-by-field copies.

**Dependencies**
- Vulkan core and many extension structs (`VK_STRUCTURE_TYPE_*`), including newer/optional vendor extensions.
- Wine base thunk types for 32-bit variants (`...32` structs, `VkBaseInStructure32`, `VkBaseOutStructure32`).
- Correctly preconstructed destination `pNext` layouts for host->win conversions (required by `find_next_struct*`).

**Integration role**
- This is critical plumbing between Windows Vulkan app ABI and Linux host Vulkan driver ABI.
- Ensures physical-device capability/property queries preserve expected structure layout and contents across bitness/ABI boundaries.
- Supports layered API metadata (`VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_LAYERED_API_PROPERTIES_LIST_KHR`) including recursive property conversion.

**Risks / fragility**
- `default` branches with `FIXME("Unhandled sType ...")` mean unknown/new extension structs are dropped, causing silent feature loss.
- Heavy manual copy surface is drift-prone when Vulkan adds fields/sTypes; missing one field can produce subtle capability mismatches.
- Some pointer fields are shallow-copied (`pCopySrcLayouts`, `pCopyDstLayouts`), so correctness depends on caller lifetime/ownership assumptions.
- Count-driven copies trust incoming counts; malformed inputs could stress conversion code paths.

**Study notes**
- Treat this code as a bidirectional schema map, not business logic.
- Verify parity in three directions for any added sType: `win32->host`, `host->win32`, and (where relevant) `host->win64`.
- For debugging missing Vulkan features under Wine, first check whether the extension `sType` appears in all relevant switches and whether all fields are copied.

### Chunk 9: `chunk-7c648919a0bf-00009-of-00013`

## `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk `00009/00013`)

### Purpose
This chunk is part of Wine’s Vulkan thunk conversion layer, translating Vulkan structs between Win32 client ABI layouts (`*32` structs, 32-bit pointers/handles) and host-side Vulkan structs used by the Unix driver. It heavily handles `pNext` chains and array marshalling for query/result paths.

### Important symbols and patterns
- `find_next_struct32(...)`: Locates already-allocated Win32 extension nodes when writing host results back to Win32 memory.
- `conversion_context_alloc(ctx, ...)`: Central allocator for temporary converted host-side structs/arrays; avoids ad-hoc malloc/free.
- `UlongToPtr(...)` / `PtrToUlong(...)`: Pointer-width bridge for 32-bit pointer fields.
- Handle unwrapping/wrapping helpers:
  - `vulkan_semaphore_from_handle(...)`
  - `vulkan_device_memory_from_handle(...)`
  - `vulkan_swapchain_from_handle(...)`
  - `vulkan_fence_from_handle(...)`
  - `wine_vk_unwrap_handle(...)`
- Repeated converter families:
  - `*_win32_to_host`, `*_host_to_win32`
  - `*_array_win32_to_host`, `*_array_host_to_win32`
  - “unwrapped host” variants for paths that must pass raw handles/pointers.

### Configuration/ABI split
- Extensive `#ifdef _WIN64` duplication: separate conversion paths for 64-bit callers vs 32-bit callers.
- `pNext` handling is explicit per `sType`; known extensions are allocated/copied, unknown ones often trigger `FIXME("Unhandled sType ...")`.
- Many input converters set `out->pNext = NULL` and emit `FIXME("Unexpected pNext")` for unsupported nested chains.

### Dependencies
- Vulkan core/extension struct definitions and constants (`VK_STRUCTURE_TYPE_*`).
- Wine Vulkan object model (host-handle lookup helpers).
- Internal conversion context/lifetime management.
- C runtime (`memcpy`) for fixed-size arrays/UUIDs and string fields.

### Integration role
This code sits on the critical boundary for:
- Physical device property queries (`VkPhysicalDevice*Properties*`).
- Queue family/surface capability discovery.
- Video encode/decode capability enumeration.
- Pipeline executable introspection structures.
- Sparse binding submit structures (`VkBindSparseInfo` chains).
- Present/submit flows (`VkPresentInfoKHR`, `VkSubmitInfo`, `VkSubmitInfo2`) with extension-rich `pNext`.

If these converters are wrong, Vulkan calls succeed but return corrupted caps/results, or submit/present with invalid handles/pointers.

### Risks and fragility
- Partial `pNext` coverage: unhandled extension structs silently degrade behavior (only `FIXME` logging).
- Pointer/array trust: counts and pointer fields are passed through with minimal validation.
- Wrapped vs unwrapped confusion: wrong helper choice can pass invalid host handles.
- Struct drift risk: very large manual switch/copy code is error-prone when Vulkan extensions evolve.
- Chunk ends mid-function (`convert_VkLatencySleepModeInfoNV_win32_to_host`), so local completeness is not guaranteed in this view.

### Study notes
- Track one full call path (e.g., `vkQueueSubmit2` or `vkQueuePresentKHR`) to map exactly where these converters are invoked.
- Audit `FIXME("Unhandled sType")` and `FIXME("Unexpected pNext")` sites first; they indicate current extension gaps.
- Compare wrapped vs unwrapped variants for the same struct family to avoid semantic mix-ups.
- For future maintenance, prioritize generator-based conversion for repetitive property/array structs to reduce manual drift.

### Chunk 10: `chunk-7c648919a0bf-00010-of-00013`

### CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (bytes 2359296-2621440)

**Purpose**
- This slice is the ABI bridge layer for Wine Vulkan calls, mainly:
  - `convert_*_win32_to_host` / `convert_*_win64_to_host` structure translators.
  - `thunk32_*` / `thunk64_*` syscall-style wrappers that invoke host Vulkan entry points.

**Important symbols and configuration**
- Architecture split via `#ifdef _WIN64`.
  - `thunk64_*` usually forwards pointers/values with minimal conversion.
  - `thunk32_*` performs pointer widening (`UlongToPtr`), struct conversion, and handle remapping.
- Conversion memory lifecycle: `init_conversion_context(ctx)` / `conversion_context_alloc()` / `free_conversion_context(ctx)`.
- Handle remap helpers are central: `vulkan_device_from_handle`, `vulkan_command_buffer_from_handle`, `vulkan_device_memory_from_handle`, `wine_deferred_operation_from_handle`.
- `pNext` chain handling is mixed:
  - Some converters explicitly parse known extension structs via `switch (sType)`.
  - Many others set `out->pNext = NULL` and emit `FIXME("Unexpected pNext")`.

**Dependencies**
- Vulkan dispatch tables and per-device function pointers (`vk_funcs->p_vk*`, `device->p_vk*`).
- Wine/WOW64 compatibility types/macros: `PTR32`, `DECLSPEC_ALIGN(8)`, `UlongToPtr`.
- Large internal converter ecosystem (`convert_Vk..._array_win32_to_host`, `convert_*_host_to_win32`).

**Integration role**
- This code is in the hot path translating guest Windows Vulkan command streams to host-native Vulkan ABI.
- It covers a broad command set in this chunk: acquire/allocate/bind/build/copy/draw/dispatch/renderpass/pipeline barrier/push descriptor flows, including many extension commands.
- It also handles some output/write-back scenarios (for example, host-to-win32 back-conversion after indirect build/dispatch-related calls).

**Risks**
- Extension coverage gaps: unrecognized `pNext` `sType` values only log `FIXME`, which can silently degrade feature behavior.
- Correctness sensitivity: repetitive wrappers are prone to subtle mismatches (wrong converter, missing conversion context, missing write-back path).
- Lifetime/ownership complexity when deferred operations reuse a persistent conversion context.
- Mixed “wrapped vs unwrapped” handle paths (`*_to_host` vs `*_to_unwrapped_host`) increase chance of accidental handle-space misuse.

**Study notes**
- Pattern is highly mechanical and likely generated; auditing should focus on exceptions to the template.
- Prioritize reviewing:
  1. Functions that parse/construct `pNext` chains.
  2. Calls with host-to-win32 write-back.
  3. Deferred-operation branches that skip local context free.
- For debugging runtime issues, start from the relevant `thunk32_vkCmd*` wrapper, then trace its converter chain and handle remap calls.

### Chunk 11: `chunk-7c648919a0bf-00011-of-00013`

### `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (CHUNK `chunk-7c648919a0bf-00011-of-00013`)

- **Purpose**
  - This slice is the syscall/ABI bridge layer for Wine Vulkan, forwarding many Vulkan entrypoints from guest-facing argument blocks into host Vulkan calls.
  - It heavily covers `vkCmdSet*` dynamic-state commands, ray tracing command submission (`vkCmdTraceRays*`), sync/event commands (`vkCmdSetEvent*`, `vkCmdWaitEvents*`), and a large create/destroy block (`vkCreate*`, `vkDestroy*`).

- **Important symbols and patterns**
  - `thunk64_*` and `thunk32_*`: paired handlers for 64-bit vs 32-bit guest argument layouts.
  - `PTR32`, `UlongToPtr`, `PtrToUlong`, `DECLSPEC_ALIGN(8)`: explicit 32-bit marshaling and alignment handling.
  - Dispatch objects and function tables: `vulkan_command_buffer_from_handle(...)->device->p_vk...`, `vulkan_device_from_handle(...)->p_vk...`, `vk_funcs->p_vk...`, plus `wine_vk*` wrappers for select APIs.
  - Struct conversion helpers: `convert_Vk*_*_to_host`, array converters, and occasional `*_host_to_win32` writeback.
  - Memory scratch management for deep conversions: `conversion_context`, `init_conversion_context()`, `free_conversion_context()`.

- **Dependencies**
  - Internal handle mappers: `vulkan_command_buffer_from_handle`, `vulkan_device_from_handle`, `vulkan_instance_from_handle`, `wine_deferred_operation_from_handle`.
  - Conversion subsystem for Win32/Win64 Vulkan structs and arrays.
  - Vulkan loader dispatch tables (`vk_funcs`) and Wine-specific wrappers (`wine_vkCreate*`, `wine_vkDestroy*`).
  - Logging/debug helpers: `TRACE`, `wine_dbgstr_longlong`, `wine_vk_unwrap_handle`.

- **Integration role**
  - Sits between Wine’s syscall/IPC argument marshalling and host Vulkan driver calls.
  - Normalizes guest ABI differences while preserving Vulkan semantics, including result propagation via `params->result` for `NTSTATUS` thunks.
  - Handles extension/KHR/EXT alias entrypoints in parallel to keep broad API coverage consistent.

- **Risks / fragility points**
  - Highly repetitive manual glue code can drift (wrong converter, wrong count field, wrong function pointer).
  - Allocator callbacks are often intentionally passed as `NULL` in device dispatch paths; behavior depends on Wine policy and must stay consistent.
  - `UlongToPtr`/`PTR32` and alignment-sensitive fields are error-prone for 32/64 interop edge cases.
  - Array conversions trust count values from caller-side buffers; bad counts can amplify corruption risk if upstream validation is weak.
  - Deferred-operation paths reuse a stored conversion context in some create calls; lifecycle mistakes would be subtle.

- **Study notes**
  - Useful mental model: each thunk does `(decode args) -> (optional convert) -> (unwrap handle/dispatch) -> (call host vk) -> (optional convert-back/free)`.
  - This chunk includes both “fire-and-forget” void command thunks and `NTSTATUS` result-returning thunks; auditing should verify both code paths for each API family.
  - Good review targets: conversion+writeback APIs (`vkCreateGraphicsPipelines`, `vkCreateComputePipelines`, ray tracing/data graph pipeline creates), and sync commands with multiple converted arrays (`vkCmdWaitEvents*`).

### Chunk 12: `chunk-7c648919a0bf-00012-of-00013`

## CHUNK Notes: `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk-7c648919a0bf-00012-of-00013)

### Purpose
This chunk is a dense section of Wine Vulkan thunk glue for cross-ABI dispatch, primarily:
- `vkDestroy*`, `vkFree*`, `vkEnumerate*`, and many `vkGet*` entrypoints.
- Bridging Win32 guest structs/handles to host Vulkan ABI and dispatch tables.
- Returning `NTSTATUS` for syscall/thunk boundary, with Vulkan results written into parameter blocks.

### Important Symbols / Configuration
- Dual-path thunk pattern:
- `#ifdef _WIN64` `thunk64_*` for 64-bit argument layout.
- `thunk32_*` for 32-bit guest layout (`PTR32`, `UlongToPtr`, `PtrToUlong`, `DECLSPEC_ALIGN(8)`).
- Core dispatch/lookup helpers:
- `vulkan_device_from_handle`, `vulkan_physical_device_from_handle`, `vulkan_command_buffer_from_handle`, `vulkan_surface_from_handle`, `vulkan_swapchain_from_handle`, `vulkan_fence_from_handle`, `vulkan_device_memory_from_handle`.
- Dispatch tables/wrappers:
- `vk_funcs->p_vk*` (global function table),
- device/instance function pointers (`...->p_vk*`),
- Wine wrappers (`wine_vk*`) for selected calls.
- Structure marshalling framework:
- `conversion_context`, `init_conversion_context`, `free_conversion_context`, `conversion_context_alloc`.
- Large family of `convert_Vk*_{win32|win64}_to_host` and reverse converters, including array converters.

### Dependencies
- Strong dependency on generated/maintained Vulkan struct conversion helpers.
- Depends on Wine handle-wrapper model (`host.*` members inside wrapped objects).
- Relies on Vulkan extension-specific structs across many vendors/extensions (KHR/EXT/NV/ARM/QCOM/HUAWEI/VALVE/etc.), so extension coverage is tightly coupled to converter completeness.

### Integration Role
- Acts as a central ABI shim between Windows app-visible Vulkan calls and host Vulkan driver calls inside Wine.
- Enforces handle unwrapping/wrapping conventions and struct layout adaptation at the syscall boundary.
- Supports both core and extension APIs with consistent thunk templates, suggesting mostly generated code and broad API surface synchronization.

### Risks / Fragile Areas
- Count-driven array conversion risk: many paths allocate/convert using `*count` and then reconvert using post-call `*count`; if drivers mutate count unexpectedly, overread/overwrite hazards are possible if helper logic is not defensive.
- Size-width edge cases: some 32-bit paths round-trip sizes through `PTR32`/32-bit storage (for example data-size outputs), which can truncate very large host-reported values.
- Allocator semantics inconsistency: many destroy/free wrappers ignore guest `pAllocator` and pass `NULL`, while some routes use `vk_funcs` with guest allocator pointer; behavior differences may matter for apps relying on custom allocators.
- Repetition risk: highly repetitive code increases chance of copy/paste or generator-template defects propagating across many entrypoints.

### Study Notes
- This is best treated as generated thunk code; systemic correctness likely lives in the generator + conversion helper library, not per-function hand edits.
- For auditing, prioritize:
1. `count + buffer` two-call idiom conversions,
2. pointer/size round-trips in 32-bit paths,
3. calls that unwrap Wine handles vs pass raw handles,
4. places where allocator is dropped (`NULL`) vs forwarded.

### Chunk 13: `chunk-7c648919a0bf-00013-of-00013`

## `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk `00013/00013`)

**Purpose**  
This tail chunk implements a large block of Vulkan call thunks for Wine’s Unix bridge, mostly `vkGet*`, `vkQueue*`, `vkSet*`, `vkReset*`, `vkWait*`, `vkMap/Unmap*`, and descriptor/video/tensor/raytracing helpers. It adapts guest-side Windows ABI data (32-bit and 64-bit call paths) to host Vulkan calls, then marshals results back.

**Important symbols / configuration**  
- `thunk32_*` and `thunk64_*`: per-API wrappers for WoW64 (`PTR32`) and native 64-bit paths.  
- `conversion_context` (`init_conversion_context`, `free_conversion_context`): transient allocator for deep struct/array conversion (especially `pNext` chains and array payloads).  
- Conversion helpers: `convert_*_win32_to_host`, `convert_*_win32_to_unwrapped_host`, `convert_*_host_to_win32`, and array variants.  
- Handle mapping/unwrapping: `vulkan_*_from_handle(...)`, `wine_vk_unwrap_handle(...)`, and host handle fields like `->host.device`.  
- Dispatch tables:  
  - `__wine_unix_call_funcs[]` (native `_WIN64` build)  
  - `__wine_unix_call_wow64_funcs[]` / `__wine_unix_call_funcs[]` (WoW64/32 path)  
  Both are validated by `C_ASSERT(ARRAYSIZE(...) == unix_count)`.  
- `wine_vk_is_type_wrapped(VkObjectType)`: explicit whitelist of wrapped handle object types.

**Dependencies**  
- `vk_funcs` global function table for direct Vulkan entrypoints.  
- Wine Vulkan wrapper object model (`vulkan_device_from_handle`, `vulkan_queue_from_handle`, `vulkan_surface_from_handle`, etc.).  
- Generated marshalling layer (`Vk*32` shadow structs, pointer-width conversion macros `UlongToPtr`/`PtrToUlong`).  
- NT layer conventions (`NTSTATUS`, `STATUS_SUCCESS`, `TRACE`, `DECLSPEC_ALIGN`).

**Integration role**  
This chunk is where many exported Vulkan operations are finally wired into the Unix-call index tables. Correct ordering is critical: call ID ↔ thunk index must match across 64-bit and WoW64 tables. This is effectively ABI glue between Wine user-space callers and host Vulkan ICD interactions.

**Risks / review hotspots**  
- 32-bit size marshalling: multiple APIs copy `size_t` via `PTR32` temporaries; large-size truncation behavior needs careful validation.  
- Count-driven conversions (`*(uint32_t*)pCount` before/after call) rely on caller-provided counts and can be sensitive to malformed inputs.  
- Mixed wrapped/unwrapped conversions are easy to misapply; wrong helper choice can leak guest handles into host calls.  
- Some paths intentionally ignore allocator args (e.g., pass `NULL` for allocator); confirm this is by design for compatibility.  
- Dispatch table maintenance risk: adding/removing thunks without synchronized `unix_count`/ordering changes can silently break function routing.

**Study notes**  
- Read as a generated pattern: `TRACE` → convert inputs → call host Vulkan function pointer → convert outputs → free context.  
- Compare paired core/KHR/EXT variants (e.g., `MapMemory2` vs `MapMemory2KHR`) to understand when Wine uses `vk_funcs` directly vs wrapper object dispatch.  
- `wine_vk_is_type_wrapped()` is a quick anchor for understanding which Vulkan object types are tracked with Wine-side wrapper structs.
