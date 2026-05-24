# Research: sources/graphics/mesa/include/vulkan/vulkan_core.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/include/vulkan/vulkan_core.h`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/include/vulkan/vulkan_core.h/chunk-8a2f45c749dc-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/include/vulkan/vulkan_core.h/chunk-8a2f45c749dc-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/include/vulkan/vulkan_core.h/chunk-8a2f45c749dc-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/include/vulkan/vulkan_core.h/chunk-8a2f45c749dc-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/include/vulkan/vulkan_core.h/chunk-8a2f45c749dc-00005-of-00006_research.md` |
| 6 | 1310720-1339147 | `Docs/researches/chunks/sources/graphics/mesa/include/vulkan/vulkan_core.h/chunk-8a2f45c749dc-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8a2f45c749dc-00001-of-00006`

## CHUNK Notes — `sources/graphics/mesa/include/vulkan/vulkan_core.h` (bytes 0–262144)

### Purpose
- Generated Khronos Vulkan C API core header (comment states generated from Vulkan XML registry).
- Establishes foundational ABI/API contracts: opaque handles, scalar aliases, constants, enums/bitflags, core structs, and function-pointer typedefs for Vulkan 1.x + many KHR/EXT/NV/etc extensions.

### Important Symbols / Configuration
- Versioning and header identity:
  - `VK_HEADER_VERSION 352`
  - `VK_HEADER_VERSION_COMPLETE VK_MAKE_API_VERSION(0, 1, 4, VK_HEADER_VERSION)`
  - `VK_API_VERSION_1_0`
  - Macros: `VK_MAKE_API_VERSION`, `VK_VERSION_MAJOR/MINOR/PATCH`, API variant macros.
- Handle model:
  - `VK_DEFINE_HANDLE` (dispatchable as pointer to incomplete struct).
  - `VK_DEFINE_NON_DISPATCHABLE_HANDLE` depends on `VK_USE_64_BIT_PTR_DEFINES` (pointer vs `uint64_t`).
  - `VK_NULL_HANDLE` behavior differs by C++ mode / pointer-width.
- Build-time gates:
  - `VK_ENABLE_BETA_EXTENSIONS` conditionally exposes beta enum values/types.
- Massive enum spaces with aliasing/back-compat:
  - `VkResult`, `VkStructureType`, `VkFormat`, many flag-bit enums (`VkImageUsageFlagBits`, `VkPipelineCreateFlagBits`, etc.).
  - Numerous legacy alias constants map old names to canonical values.
- Core baseline structs included in this chunk:
  - Instance/device creation (`VkApplicationInfo`, `VkInstanceCreateInfo`, `VkDeviceCreateInfo`, queue create info).
  - Memory/resource primitives (`VkMemoryAllocateInfo`, `VkBufferCreateInfo`, `VkImageCreateInfo`, barriers).
  - Pipeline/render pass descriptors (`VkGraphicsPipelineCreateInfo`, `VkRenderPassCreateInfo`, attachments/subpasses).
- Function pointer typedefs begin near end (`PFN_vkCreateInstance`, etc.), chunk truncates mid declaration.

### Dependencies
- Direct include: `vk_platform.h` (platform calling conventions/macros like `VKAPI_PTR`, integer/platform definitions).
- Relies on standard C types (`uint32_t`, `uint64_t`, `size_t`, etc.) via transitive includes.
- Consumer code must match compile-time extension macros (`VK_ENABLE_BETA_EXTENSIONS`, platform macros) for consistent symbol visibility.

### Integration Role
- Acts as the canonical type/constant contract between loader, ICD/driver, validation layers, and applications.
- Mesa source tree likely consumes this header for Vulkan frontend/driver ABI compatibility and extension numbering consistency.
- Alias-heavy enums preserve compatibility with old extension spellings while converging on promoted/core names.

### Risks / Pitfalls
- ABI mismatch risk if different translation units use inconsistent macros (`VK_USE_64_BIT_PTR_DEFINES`, beta flags, platform defines).
- Generated file: manual edits are fragile and likely overwritten by registry regeneration.
- Legacy aliases can hide deprecations and create confusion during feature detection/documentation.
- Large enum growth increases chance of stale assumptions in hand-written switch statements (missing new cases).
- Partial chunk ends mid-typedef, so callable API list and later types are incomplete in this view.

### Study Notes
- Treat this as generated interface, not implementation logic.
- For analysis, prioritize:
  1. Handle/macro ABI rules.
  2. `VkStructureType` and `pNext` chaining model (`VkBaseInStructure` / `VkBaseOutStructure`).
  3. Flag-bit semantics used by synchronization/resource creation.
  4. Alias mapping patterns for extension promotion and legacy names.
- If deeper work is needed, inspect subsequent chunks for full PFN table and later structs/extensions not visible here.

### Chunk 2: `chunk-8a2f45c749dc-00002-of-00006`

### `sources/graphics/mesa/include/vulkan/vulkan_core.h` (chunk `8a2f45c749dc-00002-of-00006`)

**Purpose**
- Declares a large mid-section of Vulkan C ABI: function-pointer typedefs (`PFN_vk*`), optional exported prototypes (`#ifndef VK_NO_PROTOTYPES`), version gates (`VK_VERSION_1_1` to `VK_VERSION_1_4`), and KHR WSI extension types/prototypes (`surface`, `swapchain`, `display`).

**Important symbols/configuration**
- Loader dispatch surface:
  - `PFN_vkGetInstanceProcAddr`, `PFN_vkGetDeviceProcAddr`, then extensive `PFN_vk*` sets for core/extended commands.
- Prototype gating:
  - `#ifndef VK_NO_PROTOTYPES` and `#ifndef VK_ONLY_EXPORTED_PROTOTYPES` control whether callable symbols are declared vs dynamic loading only.
- Version macros:
  - `VK_API_VERSION_1_1/1_2/1_3/1_4` plus many per-version structs/features/properties.
- Feature/property query model:
  - `VkPhysicalDevice*Features`, `VkPhysicalDevice*Properties`, `Vk*Info` structs with `sType`/`pNext` chaining.
- Sync and modern API upgrades:
  - 1.2 timeline semaphores, buffer device address; 1.3 `Vk*2` sync/copy (`VkDependencyInfo`, `VkSubmitInfo2`); 1.4 host image copy, map/unmap v2, pipeline robustness/global priority.
- WSI integration:
  - `VkSurfaceKHR`, `VkSwapchainKHR`, `VkDisplayKHR` handles and related create/query/present structs and functions.
- Large alias surface:
  - Many `KHR`/`EXT`/legacy alias constants map to same values.

**Dependencies**
- Relies on previously defined Vulkan base types/macros (`VkDevice`, `VkImage`, `VkStructureType`, `VKAPI_ATTR`, `VK_DEFINE_NON_DISPATCHABLE_HANDLE`, etc.).
- Depends on compile-time extension toggles like `VK_ENABLE_BETA_EXTENSIONS`.
- Consumers depend on Vulkan loader behavior and correct per-instance/per-device function resolution.

**Integration role**
- Central contract header for Mesa’s Vulkan-facing compilation units and any user-space code including this tree.
- Provides ABI-stable declarations for:
  - Static link path (prototypes enabled).
  - Dynamic dispatch path (PFN types + `vkGet*ProcAddr`).
- Bridges core API evolution and extension namespaces into a single include surface used by drivers, layers, and apps.

**Risks**
- Alias/namespace confusion (`KHR`/`EXT`/legacy names) can cause duplicate handling bugs in wrappers/bindings.
- Mixing old/new synchronization and render-pass paths (`vkCmdPipelineBarrier` vs `vkCmdPipelineBarrier2`, render pass vs dynamic rendering) can create subtle correctness issues.
- 64-bit flag types (`VkFlags64`, `*Flags2`) require careful binding/FFI handling.
- `pNext` chain misuse (`sType` mismatch, wrong struct ordering) is a major runtime failure source.
- Conditional prototype visibility may break builds if project assumptions about `VK_NO_PROTOTYPES` differ.

**Study notes**
- Read this chunk in layers:
  1. Core 1.0 command ABI/prototype pattern.
  2. Per-version blocks (1.1 → 1.4) and what moved from extensions into core.
  3. WSI (`surface/swapchain/display`) object lifecycle and present flow.
- Build a quick map of “feature struct ↔ enabling commands” (e.g., timeline semaphore features/properties and wait/signal APIs).
- Track “old vs v2” command pairs to avoid accidental mixed usage in engine code paths.

### Chunk 3: `chunk-8a2f45c749dc-00003-of-00006`

### `sources/graphics/mesa/include/vulkan/vulkan_core.h` (chunk `00003/00006`)
**Purpose (in this chunk)**  
Declares a large mid-file block of Vulkan extension surface area: KHR/EXT constants, feature/property structs, enum/flag types, handle typedefs, function-pointer typedefs (`PFN_*`), and optional C prototypes guarded by `VK_NO_PROTOTYPES` / `VK_ONLY_EXPORTED_PROTOTYPES`.

**Important symbols / configuration**
- Extension identity macros repeat pattern:
  - `VK_<EXT> = 1`
  - `VK_<EXT>_SPEC_VERSION`
  - `VK_<EXT>_EXTENSION_NAME`
- Loader/prototype gates:
  - `#ifndef VK_NO_PROTOTYPES`
  - `#ifndef VK_ONLY_EXPORTED_PROTOTYPES`
- Heavy use of aliasing to core types (e.g., `typedef VkRenderingInfo VkRenderingInfoKHR;`) for promoted extensions.
- Major functional clusters present:
  - Display/swapchain/display-plane APIs (`VK_KHR_display*`, `VK_KHR_get_display_properties2`)
  - Video core + codec-specific encode/decode (H264/H265/AV1/VP9) and maintenance extensions
  - Dynamic rendering/synchronization/copy command families (`VK_KHR_dynamic_rendering*`, `VK_KHR_synchronization2`, `VK_KHR_copy_commands2`)
  - External memory/semaphore/fence FD interop
  - Device address command model (`VK_KHR_device_address_commands`) with new address-range command structs
  - Pipeline introspection/binaries (`VK_KHR_pipeline_executable_properties`, `VK_KHR_pipeline_binary`)
  - Maintenance 1..11 feature/property expansions
  - Debug callback legacy extension (`VK_EXT_debug_report`)
- Chunk ends mid-token at `#define VK_NV_glsl_shade`, confirming partial/truncated view.

**Dependencies**
- Relies on previously defined Vulkan base types (`VkDevice`, `VkStructureType`, `VkFlags`, etc.).
- Includes codec standard headers under `vk_video/`:
  - H264/H265/AV1/VP9 encode/decode std headers.
- Depends on extension enablement and feature structs passed through `pNext` chains at runtime.

**Integration role**
- Acts as ABI/API contract layer between app/loader/driver for extension discovery and calls.
- Supports both dynamic loading (`PFN_*`) and direct symbol use (when prototypes enabled).
- Central compatibility bridge for promoted extensions by aliasing KHR names to core equivalents.

**Risks / pitfalls**
- Compile-time vs runtime mismatch: macro presence does **not** imply device support.
- Incorrect `pNext` chaining or missing feature enablement can cause silent feature unavailability or validation errors.
- FD import/export APIs require strict ownership/lifetime handling (double-close/leak risk).
- Large alias surface can confuse whether behavior is extension-scoped vs core-promoted.
- Spec-version drift across drivers can change supported fields/flags despite identical headers.

**Study notes**
- Best read by extension family, not linearly.
- Track three layers per extension: identity macros -> data structs/enums -> callable entry points.
- For promoted extensions, cross-check core names first; KHR aliases are often compatibility veneers.
- Video sections are structurally similar across codecs; learn shared session/capability pattern once, then map codec-specific structs.

### Chunk 4: `chunk-8a2f45c749dc-00004-of-00006`

## `vulkan_core.h` (chunk `8a2f45c749dc-00004-of-00006`) — Research Notes

### Purpose
This chunk is a large extension-declaration block in Vulkan’s core C header. It defines extension IDs, spec/version macros, feature/property structs, enum/flag types, handles, function-pointer typedefs (`PFN_vk...`), and optional prototypes (`#ifndef VK_NO_PROTOTYPES`) for many vendor/EXT extensions.

### Important symbols / configuration patterns
- Extension macro pattern repeats throughout:
  - `VK_<vendor>_<name>` preprocessor guard
  - `..._SPEC_VERSION`
  - `..._EXTENSION_NAME`
- Dispatch/prototype control:
  - `VK_NO_PROTOTYPES` disables direct function declarations.
  - `VK_ONLY_EXPORTED_PROTOTYPES` narrows declared prototypes.
- Widespread `pNext`-chain feature/property structs:
  - e.g. `VkPhysicalDevice...Features...`, `VkPhysicalDevice...Properties...`
- Strongly represented extension clusters in this chunk:
  - Debug/instrumentation: `VK_EXT_debug_marker`, `VK_EXT_debug_utils`, `VK_EXT_validation_features`, `VK_EXT_tooling_info`, `VK_EXT_device_memory_report`, `VK_EXT_validation_cache`
  - Pipeline/dynamic state: `VK_EXT_extended_dynamic_state`, `VK_EXT_graphics_pipeline_library`, `VK_EXT_pipeline_creation_feedback`, `VK_AMD_pipeline_compiler_control`
  - Memory/descriptor model evolution: `VK_EXT_buffer_device_address`, `VK_EXT_descriptor_buffer`, `VK_EXT_descriptor_heap`, `VK_EXT_memory_budget`, `VK_EXT_memory_priority`, `VK_EXT_external_memory_host`
  - Ray tracing and advanced geometry: `VK_NV_ray_tracing`, `VK_NV_ray_tracing_motion_blur`, `VK_NV_mesh_shader`, `VK_NV_device_generated_commands`
  - Presentation/display timing: `VK_EXT_present_timing`, `VK_GOOGLE_display_timing`, `VK_EXT_display_control`, `VK_EXT_headless_surface`
  - Platform/vendor perf/control: AMD GPA (`VK_AMD_gpa_interface`), Intel perf query (`VK_INTEL_performance_query`), QCOM tile/perf features.

### Dependencies
- Heavy reuse of core Vulkan base types declared elsewhere in the same header:
  - `VkDevice`, `VkInstance`, `VkCommandBuffer`, `VkStructureType`, `VkFlags`, `VkDeviceSize`, etc.
- Cross-extension aliasing and KHR/NV bridging are common:
  - e.g. NV aliases to KHR enums/flags in ray tracing types.
- Some declarations rely on beta guards:
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS` paths in geometry/build flags.

### Integration role
- This block is the ABI/API contract surface for extension-capable loaders, drivers, and apps.
- It enables runtime capability negotiation via extension strings + feature/property queries, then command dispatch through loaded `PFN_vk...` symbols or prototypes.
- It is a compatibility layer too: many legacy aliases preserve source compatibility across extension renames/promotions.

### Risks / gotchas
- Mixing similarly named legacy/new aliases can cause confusion (especially NV/KHR dual naming).
- Using structs/functions without enabling corresponding extension/feature bits will fail validation or runtime.
- `pNext` chain ordering/composition mistakes are easy in this extension-dense region.
- Descriptor buffer/heap and ray tracing sections are high-complexity and sensitive to alignment/size/property constraints.
- Chunk ends mid-token (`// VK_EX...`), so this is a partial view; adjacent declarations may alter interpretation.

### Study notes
- Build a “feature negotiation map” per extension: required extension name, feature struct fields, property limits, and command entry points.
- Track alias relationships explicitly (EXT/KHR/NV) when reading call sites.
- For implementation analysis, prioritize these high-impact areas first:
  1. `VK_EXT_debug_utils` setup and callback wiring  
  2. `VK_EXT_descriptor_buffer`/`VK_EXT_descriptor_heap` memory layout usage  
  3. `VK_NV_ray_tracing` object lifecycle and command sequencing  
  4. `VK_EXT_extended_dynamic_state` usage vs pipeline static state decisions

### Chunk 5: `chunk-8a2f45c749dc-00005-of-00006`

### `sources/graphics/mesa/include/vulkan/vulkan_core.h` (chunk `chunk-8a2f45c749dc-00005-of-00006`)

- **Purpose**
  - This chunk is a large Vulkan extension declaration block: extension macros, feature/property structs, enum/flag definitions, handle types, PFN typedefs, and optional prototypes.
  - It primarily covers late/advanced vendor and EXT/KHR additions (rendering controls, memory/compression, ray tracing/micromaps, shader object model, data-graph/tensor paths, low-latency/profiling, and driver/runtime controls).

- **Important symbols/configuration patterns**
  - `#define VK_<VENDOR/EXT>_<name> 1`, `_SPEC_VERSION`, `_EXTENSION_NAME` are compile-time guards/metadata.
  - Common enable/query structs follow Vulkan conventions:
    - `VkPhysicalDevice*Features*` for opt-in capabilities.
    - `VkPhysicalDevice*Properties*` for limits/behavior.
    - runtime command structs (`Vk*CreateInfo*`, `Vk*Info*`) chained via `pNext`.
  - Dispatch entry points appear as:
    - `PFN_vk...` function pointer types.
    - optional prototypes gated by `#ifndef VK_NO_PROTOTYPES` and `#ifndef VK_ONLY_EXPORTED_PROTOTYPES`.
  - Heavy aliasing between extension namespaces appears frequently (`EXT`/`KHR`/`NV`/`ARM`/`VALVE` typedef reuse), e.g. mutable descriptor types, memory decompression, ray-tracing reorder.

- **Major capability clusters in this chunk**
  - Dynamic pipeline controls: `VK_EXT_extended_dynamic_state2/3`, `VK_EXT_color_write_enable`, `VK_EXT_vertex_input_dynamic_state`.
  - Ray tracing acceleration detail: opacity micromaps (`VK_EXT_opacity_micromap`), cluster/partitioned acceleration structures (`VK_NV_*`), invocation reorder (`VK_EXT/NV_ray_tracing_invocation_reorder`).
  - Shader model evolution: `VK_EXT_shader_object`, shader module identifier, shader float8/long-vector/subgroup partitioning.
  - Device-generated execution: `VK_EXT_device_generated_commands` and `VK_NV_device_generated_commands_compute`.
  - Memory/data movement: image compression control, memory decompression (`EXT`/`NV`), external memory RDMA, address binding reports.
  - Vendor ML/vision/dataflow paths: `VK_ARM_tensors`, `VK_ARM_data_graph*`, NV optical flow, QCOM image processing.
  - Platform/runtime control: low-latency (`VK_NV_low_latency2`), anti-lag (`VK_AMD_anti_lag`), layered driver (`VK_MSFT_layered_driver`), LUNARG direct driver loading.

- **Dependencies and coupling**
  - Strong dependency on core Vulkan base types and prior extension types (`VkStructureType`, `VkDeviceAddress`, `VkDeferredOperationKHR`, `VkPipelineLayout`, `VkRenderingInfo`, etc.).
  - Many features rely on related extension families:
    - micromaps ↔ acceleration structure/ray tracing objects.
    - shader object ↔ dynamic state and descriptor/push constant layout handling.
    - data graph/tensors ↔ descriptor buffer, external memory, queue-family capability queries.
  - Runtime integration requires extension enablement at instance/device creation plus function pointer resolution (`vkGetDeviceProcAddr` in practice).

- **Integration role in Mesa/source tree context**
  - Acts as ABI/API contract surface: loaders, drivers, and app-facing layers compile against these declarations.
  - Enables Mesa and clients to conditionally compile and dispatch new extension commands without hardcoding per-driver headers.
  - Central reference for pNext chain struct layouts and enum values consumed across command recording, pipeline creation, and capability probing paths.

- **Risks / gotchas**
  - Feature/property gating errors: calling commands without enabling the corresponding extension/feature bit.
  - `pNext` misuse and struct mismatch across aliased EXT/KHR/NV forms can cause silent runtime failures.
  - Function pointer availability is extension- and device-dependent; prototypes existing in headers does not guarantee runtime support.
  - Complex address-based commands (micromap/device-generated/decompression) raise validation and memory-alignment hazards.
  - Vendor-specific blocks (ARM/QCOM/NV/HUAWEI/VALVE/SEC/MSFT/LUNARG) can fragment portability if not abstracted behind capability checks.

- **Study notes**
  - Track each extension with a checklist: required extension name, required feature struct fields, related property limits, and command entry points.
  - Group learning by subsystem (dynamic state, RT/micromap, shader-object, data-graph) instead of by vendor block order.
  - For implementation reading, follow one command end-to-end: capability query → enable path → struct chain assembly → command dispatch → validation expectations.

### Chunk 6: `chunk-8a2f45c749dc-00006-of-00006`

### CHUNK Notes — `sources/graphics/mesa/include/vulkan/vulkan_core.h` (chunk `...00006-of-00006`)

**Purpose**
- This tail section declares Vulkan extension API surface for modern GPU pipelines: acceleration structures (`VK_KHR_acceleration_structure`), ray tracing pipelines/query (`VK_KHR_ray_tracing_pipeline`, `VK_KHR_ray_query`), and mesh shaders (`VK_EXT_mesh_shader`).
- It is a C header contract layer: data structs, feature/property structs, function-pointer typedefs (`PFN_*`), and optional exported prototypes (`vk*`) behind prototype guards.

**Important symbols / configuration**
- Extension guard macros and metadata:
  - `VK_KHR_acceleration_structure`, `VK_KHR_ray_tracing_pipeline`, `VK_KHR_ray_query`, `VK_EXT_mesh_shader`
  - `*_SPEC_VERSION` and `*_EXTENSION_NAME` constants used for extension negotiation.
- Prototype visibility switches:
  - `VK_NO_PROTOTYPES` disables direct function declarations.
  - `VK_ONLY_EXPORTED_PROTOTYPES` constrains which prototypes are emitted.
- Key AS build/config structs:
  - `VkAccelerationStructureBuildGeometryInfoKHR`, `VkAccelerationStructureGeometryKHR`, `VkAccelerationStructureCreateInfoKHR`, copy/serialize structs.
- Capability discovery structs:
  - `VkPhysicalDeviceAccelerationStructureFeaturesKHR` / `...PropertiesKHR`
  - `VkPhysicalDeviceRayTracingPipelineFeaturesKHR` / `...PropertiesKHR`
  - `VkPhysicalDeviceRayQueryFeaturesKHR`
  - `VkPhysicalDeviceMeshShaderFeaturesEXT` / `...PropertiesEXT`
- Dispatch entrypoints:
  - AS build/copy/address APIs (`vkCmdBuildAccelerationStructuresKHR`, `vkGetAccelerationStructureBuildSizesKHR`, etc.)
  - RT pipeline and tracing APIs (`vkCreateRayTracingPipelinesKHR`, `vkCmdTraceRaysKHR`, etc.)
  - Mesh draw APIs (`vkCmdDrawMeshTasks*EXT`).

**Dependencies**
- Relies on core Vulkan scalar/object types already defined earlier in header: `VkDevice`, `VkCommandBuffer`, `VkBuffer`, `VkPipeline`, `VkDeviceAddress`, `VkStructureType`, etc.
- Uses extension-defined enums/bitmasks referenced but not fully shown in this chunk (for example `VkBuildAccelerationStructureFlagsKHR`, `VkRayTracingShaderGroupTypeKHR`), implying strict dependency on prior declarations in the same header.
- Runtime dependency is loader/ICD function resolution model via `PFN_*` and extension enablement at device creation time.

**Integration role**
- Acts as generated ABI boundary between Mesa/Vulkan consumers and driver implementations.
- Enables compile-time access to extension types and runtime dispatch signatures without embedding implementation logic.
- This specific chunk closes out the header and C linkage (`extern "C"` + include guard end), so it is terminal API surface for this generated file.

**Risks / gotchas**
- Feature gating risk: calling functions without enabling matching extension/features leads to undefined behavior or validation/runtime errors.
- Struct chain correctness risk: all extension structs require correct `sType` and valid `pNext` chaining.
- Build-size and alignment risk: acceleration structure scratch/address alignment (`minAccelerationStructureScratchOffsetAlignment`) must be respected.
- Indirect command/address misuse risk: several APIs consume raw GPU addresses/strides; bad values can cause GPU faults.
- Macro misuse risk: comments explicitly warn preprocessor guards are not API-call arguments.

**Study notes**
- Read this in three passes:
  1. Feature/property discovery structs (what hardware supports).
  2. Create/build/copy command structs (how data flows).
  3. Command/prototype layer (how calls are dispatched).
- Map each function to its driving struct(s) to understand invocation contracts.
- Treat this as generated upstream Vulkan schema output; avoid manual edits and trace behavior to Vulkan spec + driver code paths.
