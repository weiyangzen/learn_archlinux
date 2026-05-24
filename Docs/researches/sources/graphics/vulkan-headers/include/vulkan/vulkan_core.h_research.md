# Research: sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h/chunk-877729ea6420-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h/chunk-877729ea6420-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h/chunk-877729ea6420-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h/chunk-877729ea6420-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h/chunk-877729ea6420-00005-of-00006_research.md` |
| 6 | 1310720-1339147 | `Docs/researches/chunks/sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h/chunk-877729ea6420-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-877729ea6420-00001-of-00006`

## CHUNK Notes: `sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h` (bytes 0-262144)

### Purpose
This chunk is the front half of Vulkan’s generated C API contract (`vulkan_core.h`), defining ABI-stable core types, handles, constants, enums/flags, foundational structs, and early function-pointer prototypes for instance/device setup and core rendering/resource primitives.

### Important symbols and configuration
- Versioning/macros:
  - `VK_HEADER_VERSION 352`, `VK_HEADER_VERSION_COMPLETE`, `VK_API_VERSION_1_0`
  - Version pack/unpack helpers: `VK_MAKE_API_VERSION`, `VK_API_VERSION_*`, `VK_MAKE_VERSION`
- Handle model:
  - `VK_DEFINE_HANDLE` (dispatchable handles as pointers)
  - `VK_DEFINE_NON_DISPATCHABLE_HANDLE` (pointer on 64-bit, `uint64_t` on 32-bit)
  - `VK_USE_64_BIT_PTR_DEFINES`, `VK_NULL_HANDLE`
- Core scalar typedefs: `VkBool32`, `VkDeviceSize`, `VkDeviceAddress`, `VkFlags`
- Large enum surface:
  - `VkResult` error/success contract (including many extension aliases)
  - `VkStructureType` (very large, includes promoted + alias entries)
  - Object/format/layout/pipeline/descriptor/query/rasterization enums and many `*_FLAG_BITS`
- Foundational structs:
  - Base chaining: `VkBaseInStructure`, `VkBaseOutStructure` (`sType` + `pNext`)
  - App/device creation: `VkApplicationInfo`, `VkInstanceCreateInfo`, `VkDeviceCreateInfo`
  - Memory/resource/pipeline/render pass primitives (`VkImageCreateInfo`, `VkBufferCreateInfo`, `VkGraphicsPipelineCreateInfo`, etc.)
- Early PFN typedefs:
  - Begins defining loader-resolved function pointer signatures (`PFN_vkCreateInstance`, etc.); chunk ends mid-typedef list.

### Dependencies
- Direct include: `vk_platform.h` (calling convention/platform macros like `VKAPI_PTR`).
- Implicit dependency on Khronos XML registry generation pipeline (header is generated, not hand-maintained).
- Consumers depend on strict C ABI layout and numeric enum stability across compilers/platforms.

### Integration role
- Acts as the canonical low-level API surface for loaders, ICDs, validation layers, and all Vulkan apps/wrappers.
- All higher-level Vulkan C/C++ bindings ultimately map to these types/constants and `sType/pNext` extension-chaining rules.
- Alias constants (`*_KHR`, `*_EXT`, legacy names) provide backward compatibility during extension promotion.

### Risks / pitfalls
- Do not edit manually: generated file; local edits will be overwritten by regen/update.
- Alias-heavy enums can cause duplicate-case or confusion in switch statements if not normalized.
- Bitflag width assumptions: `VkFlags` is 32-bit here; mixing with newer 64-bit flag types (defined later in file) needs care.
- Handle representation differs by architecture for non-dispatchable handles; avoid serialization assumptions.
- Correct `sType`/`pNext` population is critical; mismatches usually fail at runtime/validation.
- Chunk is incomplete; function pointer table and later definitions are not yet visible.

### Study notes
- Read this as an ABI/schema file, not business logic.
- Useful learning path:
  1. Track creation flow structs (`VkApplicationInfo` → `VkInstanceCreateInfo` → `VkDeviceCreateInfo`).
  2. Understand synchronization enums (`VkPipelineStageFlagBits`, `VkAccessFlagBits`, `VkDependencyFlagBits`) early.
  3. Treat `VkStructureType` and alias mapping as the key to extension promotion history.
- For practical coding, pair this header with Vulkan spec chapters and validation-layer messages to map each field/flag to behavioral rules.

### Chunk 2: `chunk-877729ea6420-00002-of-00006`

### `sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h` (chunk `chunk-877729ea6420-00002-of-00006`)

**Purpose**
- This chunk is the API surface-definition layer: function-pointer typedefs (`PFN_vk*`), optional direct prototypes (`vk*`), version/extension guards, enums/flags, and `Vk*CreateInfo`/properties/features structs.
- It covers core Vulkan progression from 1.0 command sets into 1.1/1.2/1.3/1.4 feature models, then begins WSI/display extensions (`VK_KHR_surface`, `VK_KHR_swapchain`, `VK_KHR_display`).

**Important symbols and configuration**
- Loader/prototype control:
  - `PFN_vk...` typedefs define dynamic dispatch signatures.
  - `#ifndef VK_NO_PROTOTYPES` controls whether direct prototypes are emitted.
  - `VK_ONLY_EXPORTED_PROTOTYPES` further filters exposed prototypes in some extension blocks.
- Version gates and API version macros:
  - `VK_VERSION_1_1`, `VK_API_VERSION_1_1`
  - `VK_VERSION_1_2`, `VK_API_VERSION_1_2`
  - `VK_VERSION_1_3`, `VK_API_VERSION_1_3`
  - `VK_VERSION_1_4`, `VK_API_VERSION_1_4`
- Core thematic additions visible here:
  - 1.1: device groups, `*_2` query pattern, descriptor update templates, YCbCr conversion, external memory/fence/semaphore capability structs.
  - 1.2: timeline semaphores, buffer device address, descriptor indexing, render pass2.
  - 1.3: synchronization2 (`VkPipelineStageFlags2`, `VkAccessFlags2`, `VkDependencyInfo`), dynamic rendering (`VkRenderingInfo`), private data slots, submit2.
  - 1.4: map/unmap2, host image copy, pipeline robustness modes, global queue priority, expanded flag64 usage (`VkBufferUsageFlags2`, `VkPipelineCreateFlags2`), push-descriptor helper infos.
- WSI extension anchors:
  - `VK_KHR_surface` (`VkSurfaceKHR`, present modes, color spaces, surface capabilities).
  - `VK_KHR_swapchain` (`VkSwapchainKHR`, create/present/acquire flows, device-group present structs).
  - `VK_KHR_display` starts in this chunk (definitions begin, block is partial at chunk end).

**Dependencies**
- Relies on previously declared Vulkan base types/macros in the same header (`VkDevice`, `VkImage`, `VkStructureType`, `VK_DEFINE_NON_DISPATCHABLE_HANDLE`, etc.).
- Requires C integer/size types and ABI macros (`uint32_t`, `uint64_t`, `size_t`, `VKAPI_ATTR`, `VKAPI_CALL`, `VKAPI_PTR`).
- Semantically depends on runtime loader/ICD support: declaring symbols does not guarantee device support.

**Integration role**
- Acts as the canonical compile-time contract between app/engine code and Vulkan loader/drivers.
- Enables both linking modes:
  - Static/direct call style via prototypes.
  - Runtime symbol resolution style via `vkGetInstanceProcAddr`/`vkGetDeviceProcAddr` and `PFN_vk*`.
- Supports cross-version feature negotiation via `pNext`-chained feature/property structs used during instance/device creation and capability queries.

**Risks / pitfalls**
- High alias density (`*_KHR`, `*_EXT`, legacy aliases) can cause accidental duplicate handling or wrong capability checks.
- Many structs are valid only when corresponding feature bits/extensions are enabled; misuse compiles but fails validation/runtime.
- 64-bit flag domains (`VkFlags64`) require careful typing/serialization; truncation bugs are easy in wrappers.
- `pNext` chains are correctness-critical; wrong `sType` or chain ordering leads to silent capability loss.
- WSI calls are platform/runtime dependent; extension presence must be verified before use.
- This is a partial chunk; some types/functions are introduced but completed later (notably display section).

**Study notes**
- Study by capability families instead of strict file order:
  - Dispatch model (`PFN_vk*`, prototype guards).
  - Feature/property query model (`VkPhysicalDevice*Features*`, `*Properties*`, `pNext` chaining).
  - Sync evolution (`vkCmdPipelineBarrier` -> `vkCmdPipelineBarrier2` + `VkDependencyInfo`).
  - Rendering evolution (render pass APIs -> dynamic rendering APIs).
  - WSI path (`surface` -> `swapchain` -> present/acquire loop).
- Track “promoted from extension to core” patterns using alias constants to avoid duplicate abstraction layers.

### Chunk 3: `chunk-877729ea6420-00003-of-00006`

## Chunk Notes: `vulkan_core.h` (chunk-877729ea6420-00003-of-00006)

### Purpose
This chunk is a large extension-declaration block for Vulkan KHR/EXT APIs. It defines:
- Extension macros (`VK_*_SPEC_VERSION`, `VK_*_EXTENSION_NAME`)
- Type aliases from KHR names to core types
- New structs/enums/flags for extension feature/property chains
- `PFN_vk*` function-pointer typedefs and optional prototypes (`VK_NO_PROTOTYPES` guarded)

It is interface surface, not implementation.

### Important Symbols / Configuration
- Prototype gating:
  - `#ifndef VK_NO_PROTOTYPES`
  - `#ifndef VK_ONLY_EXPORTED_PROTOTYPES`
- Extension families heavily represented:
  - Display/swapchain/display2 (`VK_KHR_display*`, `VK_KHR_present_*`, `VK_KHR_surface_*`)
  - Video stack (`VK_KHR_video_queue`, decode/encode H.264/H.265/AV1/VP9, maintenance, quantization/intra-refresh)
  - Dynamic rendering and rendering maintenance (`VK_KHR_dynamic_rendering`, `*_local_read`, maintenance10/11)
  - Memory/sync modernization (`VK_KHR_synchronization2`, `VK_KHR_map_memory2`, `VK_KHR_bind_memory2`, `VK_KHR_get_memory_requirements2`)
  - External handle interop (`*_external_memory_fd`, `*_external_semaphore_fd`, `*_external_fence_fd`)
  - Pipeline/debug/profiling (`VK_KHR_pipeline_executable_properties`, `VK_KHR_pipeline_binary`, `VK_EXT_debug_report`)
  - Device fault and diagnostics (`VK_KHR_device_fault`)
  - Newer maintenance/features (`maintenance4..11`, robustness2, cooperative matrix, etc.)
- Chunk ends mid-token at `#define VK_NV_glsl_shade` (partial/truncated boundary).

### Dependencies
- Internal Vulkan core types defined earlier in `vulkan_core.h` (`VkDevice`, `VkStructureType`, `VkFlags`, etc.)
- Video codec standard headers:
  - `vk_video/vulkan_video_codec_h264std*.h`
  - `vk_video/vulkan_video_codec_h265std*.h`
  - `vk_video/vulkan_video_codec_av1std*.h`
  - `vk_video/vulkan_video_codec_vp9std*.h`
- Build/runtime behavior depends on loader + extension enablement + feature structs in `pNext` chains.

### Integration Role
- This block is the ABI/API contract consumed by:
  - Vulkan loaders/layers (function resolution and dispatch)
  - Engine/platform code (feature/property query chains)
  - Extension-aware command recording paths
- It bridges old KHR names to core promotions via typedef aliases, preserving source compatibility.

### Risks
- High misuse risk from name aliases: KHR/core/EXT equivalents can be confused.
- Function availability is conditional:
  - extension enabled at instance/device creation
  - corresponding feature bit enabled
  - function pointer loaded from the right dispatch object
- Two-call enumeration patterns (`count` then allocate/fill) are error-prone.
- External `*_fd` APIs are platform-sensitive (Unix FD semantics/lifetime).
- Video structs are deeply chained and codec-specific; wrong `pNext` composition can fail silently or return `VK_ERROR_FEATURE_NOT_PRESENT`.

### Study Notes
- Read by extension family, not linearly; this chunk is generator output and intentionally repetitive.
- Track each extension with a checklist:
  1. extension name/version macro
  2. feature/property structs
  3. create/use structs
  4. commands (`PFN_` + prototype)
- Pay special attention to:
  - synchronization2 barriers/stage2/access2 migration
  - video session lifecycle (create -> memory reqs -> bind -> params -> cmd begin/decode/encode/end)
  - present-id/present-wait evolution (`present_id2`, `present_wait2`)
  - device-fault and pipeline-binary diagnostic workflows.

### Chunk 4: `chunk-877729ea6420-00004-of-00006`

## Chunk Notes: `vulkan_core.h` (bytes `786432-1048576`)

### Purpose
This chunk is the extension-heavy middle of Vulkan’s canonical C API header. It declares extension IDs, spec versions, feature/property structs, enums, handle types, function pointer typedefs (`PFN_*`), and optional prototypes for many vendor/EXT/KHR-adjacent features.

### Important Symbols / Configuration Patterns
- Extension guards and metadata:
  - `#define VK_<vendor>_<name> 1`
  - `VK_<...>_SPEC_VERSION`, `VK_<...>_EXTENSION_NAME`
- Prototype gating:
  - `#ifndef VK_NO_PROTOTYPES`
  - `#ifndef VK_ONLY_EXPORTED_PROTOTYPES`
- Common struct ABI pattern:
  - Every extensible struct uses `VkStructureType sType` + `void*/const void* pNext`
- Alias bridging to core/KHR:
  - Many `typedef ...EXT` map directly to `KHR`/core types (maintenance and promotion path)
- Legacy alias compatibility appears frequently (old enum/define names mapped to new canonical names).

### Major Extension Clusters in This Chunk
- Debug/instrumentation:
  - `VK_EXT_debug_marker`, `VK_EXT_debug_utils`, `VK_EXT_validation_flags`, `VK_EXT_validation_features`, `VK_EXT_validation_cache`, `VK_EXT_tooling_info`
- Pipeline/raster state controls:
  - `VK_EXT_extended_dynamic_state`, `VK_EXT_discard_rectangles`, `VK_EXT_conservative_rasterization`, `VK_EXT_depth_clip_enable`, `VK_EXT_depth_bias_control`, `VK_EXT_line_rasterization`
- Memory/addressing/descriptors:
  - `VK_EXT_buffer_device_address`, `VK_EXT_descriptor_buffer`, `VK_EXT_descriptor_heap`, `VK_EXT_memory_budget`, `VK_EXT_memory_priority`, `VK_EXT_private_data`
- Ray tracing / GPU-driven:
  - `VK_NV_ray_tracing`, `VK_NV_ray_tracing_motion_blur`, `VK_NV_device_generated_commands`
- Vendor perf/profiling:
  - `VK_AMD_gpa_interface`, `VK_INTEL_performance_query`, `VK_NV_device_diagnostic_checkpoints`, `VK_EXT_device_memory_report`
- Presentation/display timing:
  - `VK_GOOGLE_display_timing`, `VK_EXT_present_timing`, `VK_EXT_display_control`, `VK_EXT_headless_surface`
- Mobile/vendor-specific advanced paths:
  - Multiple `QCOM` extensions (tile shading, queue perf hint, render-pass transform/store ops), plus `NV`, `AMD`, `IMG`, `INTEL`, `GOOGLE`.

### Dependencies
- Strong dependency on core Vulkan opaque handles/types and bitflag conventions (`VkDevice`, `VkCommandBuffer`, `VkFlags`, `VkDeviceSize`, etc.).
- Heavy reliance on extension discovery and enable flow outside this header:
  - Instance/device extension enumeration
  - Feature/property queries via `pNext` chains
  - Dynamic symbol resolution for extension commands
- Frequent semantic coupling with promoted KHR/core constructs through typedef aliases.

### Integration Role
- Acts as ABI contract for loaders, drivers, validation layers, and apps.
- Defines how extension capabilities are:
  - Named and negotiated (`EXTENSION_NAME`)
  - Queried (`VkPhysicalDevice*Features*`, `*Properties*`)
  - Invoked (PFN typedefs + optionally exported prototypes)
- Serves as compatibility bridge across generations (vendor-first -> KHR/core).

### Risks / Gotchas
- Misusing guard macros as runtime extension checks (they are compile-time only).
- `pNext` chain misuse:
  - Wrong `sType`
  - Wrong chain position
  - Missing feature enable before usage
- Alias confusion (`NV`/`KHR`/legacy names) can hide behavioral differences across implementations.
- Vendor lock-in and portability gaps (many APIs are vendor-specific or provisional-feeling).
- Descriptor/ray-tracing/device-generated-command paths are high-complexity and alignment-sensitive.
- Debug marker/debug utils overlap can cause duplicated instrumentation paths if not standardized in app code.

### Study Notes
- Learn by extension family, not linearly:
  - Debug/validation
  - Descriptor/memory model
  - Pipeline dynamic state
  - Ray tracing/GPU-generated work
  - Presentation timing
- Track for each extension:
  - Required feature bit
  - Required property limits/alignment
  - Command entrypoints and command-buffer scope
- Pay attention to “alias-only” entries: they usually indicate promotion history and preferred modern type names.

### Chunk 5: `chunk-877729ea6420-00005-of-00006`

## Chunk Notes: `sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h` (bytes `1048576-1310720`)

### Purpose
This chunk is the Vulkan extension-definition block for a large set of late/core-adjacent extensions. It provides:
- Extension ID macros (`VK_*`, spec version, extension name string).
- Feature/property/query structs for `pNext` chains.
- Enum/flag/type definitions.
- Function pointer typedefs (`PFN_vk...`) and optional C prototypes (`vk...`).

### Important symbols/configuration
- Common pattern repeated per extension:
  - `VK_<VENDOR>_<ext>`, `..._SPEC_VERSION`, `..._EXTENSION_NAME`
  - `VkPhysicalDevice*Features*`, `VkPhysicalDevice*Properties*`
  - Optional commands (`vkCmd*`, `vkGet*`, `vkCreate*`, `vkDestroy*`)
- Prototype gating:
  - `#ifndef VK_NO_PROTOTYPES`
  - `#ifndef VK_ONLY_EXPORTED_PROTOTYPES`
- Notable high-impact extension groups in this chunk:
  - Dynamic pipeline state: `VK_EXT_extended_dynamic_state2/3`, `VK_EXT_color_write_enable`
  - Shader model evolution: `VK_EXT_shader_object`, `VK_EXT_shader_module_identifier`, `VK_EXT_shader_64bit_indexing`, `VK_EXT_shader_float8`
  - Ray tracing/AS ecosystem: `VK_EXT_opacity_micromap`, `VK_KHR_acceleration_structure` (start appears at chunk end), NV cluster/partitioned AS extensions
  - Device-generated/indirect execution: `VK_EXT_device_generated_commands`, `VK_NV_device_generated_commands_compute`
  - New compute/ML paths: `VK_ARM_tensors`, `VK_ARM_data_graph` family, QCOM data-graph model
  - Optical flow paths: `VK_NV_optical_flow`, `VK_ARM_data_graph_optical_flow`
  - Memory/compression paths: `VK_EXT/NV_memory_decompression`, image compression control extensions

### Dependencies and cross-extension coupling
- Heavy reuse/aliasing across namespaces:
  - `EXT` aliases to `KHR`/vendor types (e.g., mutable descriptor type, present mode FIFO latest ready, depth clamp zero one).
  - NV/EXT decompression share `VkMemoryDecompressionMethodFlagsEXT`.
- Many structs depend on already-defined core/KHR types:
  - `VkStructureType`, `VkDeviceAddress`, `VkDeferredOperationKHR`, `VkMemoryRequirements2`, `VkPipelineLayout`, etc.
- Optional beta gates appear (`#ifdef VK_ENABLE_BETA_EXTENSIONS`) around micromap-related enum entries.

### Integration role
- This is API contract surface, not implementation.
- Engine/loader integration uses these definitions to:
  - Enumerate and enable extension names at instance/device creation.
  - Build correct `pNext` chains for feature/property negotiation.
  - Dynamically fetch extension commands and issue them when feature bits are enabled.

### Risks / pitfalls
- `sType`/`pNext` misuse is the primary correctness hazard.
- Availability is highly vendor-specific (ARM/NV/QCOM/HUAWEI/VALVE/MSFT/SEC/LUNARG); portability risk is high.
- Alias-heavy definitions can cause confusion about which extension actually guarantees behavior.
- Command usage without feature enablement or extension enablement leads to validation/runtime failures.
- Some APIs imply strict memory/address/stride alignment and lifecycle ordering (especially micromap/AS/DGC/tensors).

### Study notes
- Learn extension blocks by pattern, not one-off structs:
  1. Enable extension name.
  2. Query feature/property structs in `pNext`.
  3. Create required objects.
  4. Record related commands.
- Prioritize these clusters first for practical understanding:
  - `extended_dynamic_state2/3`
  - `shader_object`
  - `device_generated_commands`
  - `opacity_micromap` + `acceleration_structure`
  - `ARM_tensors` / `ARM_data_graph` family
- Treat this chunk as a capability map for modern vendor-specialized Vulkan workloads.

### Chunk 6: `chunk-877729ea6420-00006-of-00006`

### CHUNK: `sources/graphics/vulkan-headers/include/vulkan/vulkan_core.h` (bytes `1310720-1339147`)

**Purpose**
- This tail chunk defines Vulkan RT/mesh-shader API surface: data structures, feature/property structs, function pointer typedefs (`PFN_*`), and optional C prototypes for extension commands.
- It is declaration-only glue for loader/apps; no runtime logic is implemented here.

**Important symbols / configuration**
- Acceleration structure build/copy/create types:
  - `VkAccelerationStructureGeometry*KHR`, `VkAccelerationStructureBuildGeometryInfoKHR`, `VkAccelerationStructureCreateInfoKHR`
  - Copy/serialization info structs: `VkCopyAccelerationStructure*KHR`
  - Feature/property query structs: `VkPhysicalDeviceAccelerationStructureFeaturesKHR`, `...PropertiesKHR`
- Ray tracing pipeline types:
  - `VkRayTracingPipelineCreateInfoKHR`, `VkRayTracingShaderGroupCreateInfoKHR`
  - Runtime query/control: `vkGetRayTracingShaderGroupStackSizeKHR`, `vkCmdSetRayTracingPipelineStackSizeKHR`
- Ray query feature gate:
  - `VkPhysicalDeviceRayQueryFeaturesKHR` under `VK_KHR_ray_query`
- Mesh shader extension surface:
  - `VkPhysicalDeviceMeshShaderFeaturesEXT`, `...PropertiesEXT`
  - Draw commands: `vkCmdDrawMeshTasksEXT`, indirect variants
- Preprocessor/ABI guards:
  - Extension macros (`VK_KHR_*`, `VK_EXT_mesh_shader`)
  - Prototype gating via `VK_NO_PROTOTYPES` and `VK_ONLY_EXPORTED_PROTOTYPES`

**Dependencies**
- Relies on core Vulkan handle/types declared earlier in the same header (`VkDevice`, `VkCommandBuffer`, `VkBuffer`, `VkStructureType`, `VkDeviceAddress`, etc.).
- Relies on extension enablement and feature chaining (`pNext`) from Vulkan instance/device creation flow.
- Function pointer typedefs are for dynamic dispatch via loader (`vkGetDeviceProcAddr` pattern).

**Integration role**
- Serves as the canonical compile-time contract for ray tracing/acceleration-structure/mesh-shader integration in engine code.
- Connects three layers:
  - Capability discovery (`VkPhysicalDevice*Features*`, `*Properties*`)
  - Resource/pipeline creation (`CreateInfo` structs)
  - Command recording and device/host operations (`vkCmd*`, `vk*Copy*`, `vk*Build*`)

**Risks**
- Feature mismatch risk: calling commands without enabling matching extensions/features leads to validation/runtime failure.
- Struct-chain risk: incorrect `sType`/`pNext` population silently breaks capability negotiation.
- Memory/addressing risk: wrong `VkDeviceOrHostAddress*KHR`, stride, alignment, or scratch buffer sizing can cause undefined behavior/device loss.
- Build/copy mode misuse risk: incorrect `VkCopyAccelerationStructureModeKHR` or build ranges can produce invalid AS content.
- Prototype/loader mismatch risk when using `VK_NO_PROTOTYPES` or mixing static prototypes with manual dispatch.

**Study notes**
- Read this chunk as API contracts grouped by extension blocks, not as algorithmic code.
- For each extension block, map in order: macro gate -> feature struct -> property struct -> create/build structs -> command entry points.
- Pay attention to dual forms: host/device operations and direct/indirect command variants; these imply distinct synchronization and memory-prep paths in higher-level engine code.
