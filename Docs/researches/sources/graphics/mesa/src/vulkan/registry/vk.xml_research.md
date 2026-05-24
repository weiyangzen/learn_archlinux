# Research: sources/graphics/mesa/src/vulkan/registry/vk.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/vulkan/registry/vk.xml`
Chunk count: 13

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00001-of-00013_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00002-of-00013_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00003-of-00013_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00004-of-00013_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00005-of-00013_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00006-of-00013_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00007-of-00013_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00008-of-00013_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00009-of-00013_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00010-of-00013_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00011-of-00013_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00012-of-00013_research.md` |
| 13 | 3145728-3311525 | `Docs/researches/chunks/sources/graphics/mesa/src/vulkan/registry/vk.xml/chunk-bb8768a0eab1-00013-of-00013_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bb8768a0eab1-00001-of-00013`

## CHUNK Notes — `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes 0–262144)

### Purpose
This chunk is the front section of the Vulkan registry XML: the normative machine-readable API definition used to generate headers/spec reference material and validation metadata. It sets foundational registry data (platforms, vendor tags, core macros/types/handles, and many core structs/enums/bitmasks).

### Important symbols / configuration
- **Platform gating** via `<platform ... protect="...">` (e.g., `VK_USE_PLATFORM_XLIB_KHR`, `VK_USE_PLATFORM_WIN32_KHR`, `VK_ENABLE_BETA_EXTENSIONS`).
- **Vendor/author tags** (`KHR`, `EXT`, `NV`, `MESA`, `ARM`, etc.) defining extension naming ownership.
- **Version macros**:
  - `VK_MAKE_VERSION`, `VK_MAKE_API_VERSION`, decomposition macros.
  - API constants up through `VK_API_VERSION_1_4`.
  - `VK_HEADER_VERSION` split by API (`vulkan/vulkanbase` = `352`, `vulkansc` = `21` in this chunk).
- **Handle model macros**:
  - `VK_DEFINE_HANDLE`, `VK_DEFINE_NON_DISPATCHABLE_HANDLE`, `VK_NULL_HANDLE`.
  - 32/64-bit behavior controlled by `VK_USE_64_BIT_PTR_DEFINES`.
- **Type system backbone**:
  - Basetypes (`VkBool32`, `VkFlags`, `VkDeviceSize`, `VkDeviceAddress`).
  - Massive bitmask+enum declarations with many alias relationships (`KHR/EXT/NV` aliases).
  - Core object handles (`VkInstance`, `VkDevice`, `VkBuffer`, `VkImage`, etc.).
- **Struct metadata features** used heavily:
  - `optional`, `len`, `structextends`, `requires`, `values`, `returnedonly`, `externsync`, `noautovalidity`, `limittype`.
  - Defines pNext-chain extensibility and validation semantics.
- **Coverage in this chunk** includes core creation/description structs (`VkInstanceCreateInfo`, `VkDeviceCreateInfo`, memory/image/buffer/pipeline structs) and WSI surface/swapchain-related structs; chunk ends mid-`VkSwapchainCreateInfoKHR`.

### Dependencies
- Primary include dependency: `vk_platform.h`.
- Platform/native type dependencies declared via `requires` on headers/types (`X11/Xlib.h`, `windows.h`, `wayland-client.h`, `xcb/xcb.h`, `zircon/types.h`, `screen/screen.h`, etc.).
- Apple/Metal interop basetypes use Objective-C conditional typedef blocks (`__OBJC__` paths).
- Internal dependency graph is explicit through `requires`, `alias`, and `structextends`.

### Integration role
In Mesa’s tree, this file acts as upstream registry input for Vulkan interface generation/consistency. Downstream generated headers, dispatch/type metadata, and validation-oriented artifacts depend on these XML declarations and attributes being exact.

### Risks
- **Upstream drift risk**: local edits can desync from Khronos canonical registry.
- **Alias/API-split risk**: dual definitions for `vulkan` vs `vulkansc` and many alias types can cause generator/consumer mismatches.
- **Platform guard risk**: incorrect `protect` or native type requirements can break cross-platform header builds.
- **Validation semantics risk**: mishandling attributes like `len`, `optional`, `noautovalidity`, `externsync` can produce incorrect autogenerated checks/docs.

### Study notes
- Treat this as a schema+data source, not hand-written API headers.
- For understanding behavior, follow:
  1. `type` declarations and macro baselines,
  2. alias/requires chains,
  3. struct member metadata (`len`, `optional`, `values`, `structextends`),
  4. API split tags (`api="vulkan,vulkanbase"` vs `api="vulkansc"`).
- Since this is chunked, commands, feature/extension tables, and later registry sections are not visible here; avoid conclusions beyond foundational type/configuration layers shown.

### Chunk 2: `chunk-bb8768a0eab1-00002-of-00013`

## CHUNK Notes: `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes 262144–524288)

### Purpose
This chunk is a large registry segment defining Vulkan `type` metadata (mostly `struct`, some `union`, many `alias` entries). It encodes ABI and validation semantics used by generators (headers, dispatch, validation rules, docs), not runtime logic.

### Important Symbols / Configuration Patterns
- Core schema fields repeated across entries:
  - `category`, `name`, `alias`, `structextends`, `returnedonly`, `allowduplicate`, `requiredlimittype`
  - member attributes: `optional`, `len`, `externsync`, `noautovalidity`, `values` (`sType` tags), `featurelink`, `selector/selection`, `limittype`
- Heavy pNext-chain ecosystem:
  - Feature/property carriers (`VkPhysicalDevice*Features*`, `VkPhysicalDevice*Properties*`)
  - Create/bind/query extension structs (`Vk*CreateInfo`, `Vk*Info`, `Vk*Properties`)
- Promotion/back-compat aliasing:
  - Many `KHR`/`EXT` names alias core structs (e.g., `VkPhysicalDeviceFeatures2KHR -> VkPhysicalDeviceFeatures2`)
- Notable domains in this chunk:
  - Presentation/swapchain timing (`VkPresentInfoKHR`, `VkPresentId*`, `VkPresentTiming*`, `VkSurfaceCapabilities2*`)
  - Debug APIs (`VkDebugReport*`, `VkDebugMarker*`, `VkDebugUtils*`)
  - External memory/semaphore/fence interop (Win32, FD, Zircon, Metal, Android, SciSync/SciBuf)
  - NV advanced features (device generated commands, cluster acceleration structures)
  - Descriptor indexing / inline uniform block / render pass v2 / timeline semaphore
  - Maintenance feature/property ladder (`maintenance4` … `maintenance11`)

### Dependencies
- Depends on Vulkan XML registry grammar and Vulkan type universe (enums/handles defined elsewhere in file).
- Platform ABI dependencies: `HANDLE`, `LPCWSTR`, `DWORD`, `zx_handle_t`, `AHardwareBuffer`, `CAMetalLayer`, `NvSci*`.
- Tooling dependency: Mesa/Vulkan codegen paths must interpret XML attributes consistently.

### Integration Role
- Serves as canonical source for generated C headers and extension capability plumbing.
- Drives feature negotiation and limits/property querying through `VkPhysicalDevice*` chains.
- Encodes synchronization and validity hints consumed by validation tooling (`externsync`, `noautovalidity`, `len`, selector unions).

### Risks / Fragility
- Alias/promotion drift can create duplicate or conflicting generated symbols.
- Platform-specific handle structs increase portability hazards in generators.
- Union selector correctness (`selector`/`selection`) is easy to mishandle in bindings.
- Bitfield structs flagged as non-normative in C layout (cluster structs) are high risk for language bindings.
- `allowduplicate` + `structextends` combinations can cause pNext chain ambiguity if tooling is naive.
- `vulkan` vs `vulkansc` split members (e.g., `oldSwapchain`) require API-profile-aware generation.

### Study Notes
- Trace how this repo consumes `vk.xml` attributes into generated code (especially `externsync`, `limittype`, alias collapsing).
- Verify handling of newest maintenance structs and present-timing structs in downstream generators.
- Cross-check extension promotion map (KHR/EXT/NV -> core) to prevent duplicate wrappers.

### Chunk 3: `chunk-bb8768a0eab1-00003-of-00013`

## Chunk Notes: `sources/graphics/mesa/src/vulkan/registry/vk.xml` (chunk-bb8768a0eab1-00003-of-00013)

### Purpose
This chunk is a dense registry segment defining Vulkan XML `<type>` entries (mostly `struct`/`union`) for feature/property query chains, pipeline/raster/ray-tracing configuration, copy command v2 structs, and many vendor/extension variants. It is schema data used by generators, not runtime logic.

### Important symbols and configuration patterns
- Core extension-chain schema patterns:
  - `sType`, `pNext`, `structextends=...`
  - `returnedonly="true"` for output structs
  - `requiredlimittype="true"` with per-member `limittype` (`max`, `min`, `exact`, `bitmask`, etc.)
- Alias normalization is heavy:
  - Many `KHR`/`EXT`/`NV`/`VALVE` aliases map to canonical structs (example pattern: `...KHR` aliasing core type).
- Validation metadata embedded in XML:
  - `optional`, `len`, `selector`, `selection`, `noautovalidity`, `featurelink`.
- Major thematic clusters in this chunk:
  - Ray tracing + acceleration structures (`VkAccelerationStructure*KHR/NV`, `VkRayTracingPipeline*KHR/NV`)
  - Mesh/task shader and shading-rate families
  - Vulkan 1.1/1.2/1.3/1.4 aggregate feature/property structs
  - Copy command “2” API family (`Vk*Copy2`, `VkCopy*Info2`, `VkResolve*2`)
  - Memory/buffer device address and capture-replay structs
  - Performance/profiling families (`KHR`, `INTEL`, `AMD` GPA)

### Dependencies
- Depends on previously declared Vulkan base symbols (`VkStructureType`, `VkBool32`, enum/flag types, handles, and constants like `VK_UUID_SIZE`).
- Cross-references many extension enums/flags and vendor-specific types (`HMONITOR`, `GgpFrameToken`, AMD GPA structs, etc.).
- Semantically depends on Vulkan’s pNext chaining and extension promotion model (extension structs later absorbed into core feature/property aggregates).

### Integration role
- Acts as authoritative metadata input for Vulkan header/dispatch/validation/codegen in Mesa’s Vulkan stack.
- Encodes capability negotiation surface (`VkPhysicalDevice*Features*`, `*Properties*`) and object/create-info wiring used across driver/frontend layers.
- Alias/promotion entries help generators avoid duplicate APIs while preserving extension compatibility names.

### Risks / gotchas
- Alias handling mistakes can duplicate or drop symbols across core vs extension names.
- `len`/`optional`/`selector` metadata is easy to mis-handle in generators, especially for pointer-of-pointer cases (`ppGeometries`) and tagged unions.
- `noautovalidity` fields indicate manual validation expectations; blindly autogenerated validation can be wrong.
- Bitfield-like layouts (e.g., acceleration-structure instance bitfields) are specification-sensitive and easy to misrepresent in C/C++ bindings.
- Ongoing extension churn (especially vendor blocks) can break brittle parsers that assume fixed ordering or limited attributes.

### Study notes
- Read this chunk by feature families, not linearly:
  1. Ray tracing/AS object model and geometry/address unions.
  2. Core-version aggregate structs (`Vulkan11/12/13/14 Features/Properties`) and how they subsume older extension feature bits.
  3. Copy2 API migration structs and their KHR aliases.
  4. Dynamic state expansion (`ExtendedDynamicState2/3`) and related pipeline state structs.
- For research mapping, track one canonical type + aliases instead of treating each alias as independent behavior.

### Chunk 4: `chunk-bb8768a0eab1-00004-of-00013`

## `sources/graphics/mesa/src/vulkan/registry/vk.xml` (CHUNK `chunk-bb8768a0eab1-00004-of-00013`)

### Purpose
This chunk is a dense schema block defining Vulkan API data types (mostly `struct`/`union`) for newer core and extension features. It drives generated headers/validation metadata rather than runtime logic.

### Important symbols and configuration patterns
- XML metadata patterns are central:
  - `structextends` defines legal `pNext` chain attachment points.
  - `returnedonly` and `requiredlimittype` mark query-only capability/property structs.
  - `alias` maps KHR/EXT/NV aliases onto canonical types.
  - `optional`, `len`, `selector`/`selection`, `noautovalidity`, `limittype` encode validation and ABI rules.
- Major feature groups in this chunk:
  - Device-generated commands (`VkGeneratedCommands*EXT`, `VkIndirectExecutionSet*EXT`, token layouts/unions).
  - Synchronization2 (`VkMemoryBarrier2`, `VkImageMemoryBarrier2`, `VkBufferMemoryBarrier2`, `VkDependencyInfo`, `VkSubmitInfo2` + KHR aliases).
  - Host image copy and dynamic rendering (`VkCopyMemoryToImageInfo`, `VkRenderingInfo`, `VkPipelineRenderingCreateInfo`, inheritance/rendering attachments).
  - Vulkan Video decode/encode model: base session/profile/capability structs and codec-specific H.264/H.265/VP9/AV1 structs; includes to `vk_video/*std*.h`.
  - Descriptor buffer and descriptor capture-replay (`VkPhysicalDeviceDescriptorBuffer*EXT`, `VkDescriptorDataEXT`, `VkDescriptorGetInfoEXT`, opaque capture info).
  - Ray tracing/micromap/motion/displacement structures (`VkAccelerationStructure*Motion*`, `VkMicromap*`, opacity/displacement micromap feature/property structs).
  - Vendor/platform-specific blocks (FUCHSIA buffer collections, NV CUDA interop, DRM properties, ARM/VALVE feature structs).

### Dependencies
- Strong type coupling to previously declared Vulkan handles/enums/bitmasks (`VkFormat`, `VkDeviceAddress`, `VkVideo*`, `VkMicromap*`, etc.).
- External codec header dependencies via `<type category="include">` and `requires=...` for `StdVideo*` types.
- Extensive extension-to-core compatibility through aliases (e.g., `...KHR` aliases to core structs).

### Integration role
- Acts as authoritative registry input for:
  - Vulkan headers/API signatures.
  - Loader/layer validation rule generation.
  - Capability/property query surfaces (`vkGetPhysicalDevice*2`, video capability queries, etc.).
- Enables cross-extension interoperability via consistent `pNext` extensibility and aliasing.

### Risks
- High schema fragility: wrong `len`/`selector`/`optional` annotations can create generator or validation defects.
- Alias drift risk: mismatches between canonical and alias structs can cause extension/core inconsistency.
- `noautovalidity` fields require manual validation in tooling; easy to under-validate.
- Very large, mixed vendor/core surface increases regression risk when rebasing registry versions.

### Study notes
- Read by thematic slices, not linearly: Sync2, Dynamic Rendering, Video, Descriptor Buffer, Ray Tracing/Micromaps.
- Track `structextends` chains to understand where each feature plugs into existing create/query structs.
- For video blocks, map base (`VkVideoProfileInfoKHR`, `VkVideoCapabilitiesKHR`) first, then codec-specific add-ons.
- Pay extra attention to unions (`VkIndirectExecutionSetInfoEXT`, `VkDescriptorDataEXT`, motion-instance unions) and their discriminator fields.

### Chunk 5: `chunk-bb8768a0eab1-00005-of-00013`

## `vk.xml` Chunk Notes (`chunk-bb8768a0eab1-00005-of-00013`)

**Purpose**
- This chunk is a large registry segment defining Vulkan `type` metadata (mostly `struct`, plus some `union`/`handle`) for many extensions/vendors, then transitions into core token definitions (`API Constants`) and base enum tables (`VkImageLayout`, `VkDescriptorType`, etc.).
- It encodes schema used for header/code/spec generation rather than runtime logic.

**Important symbols/configuration**
- Common schema attributes used heavily: `structextends`, `returnedonly`, `requiredlimittype`, `alias`, `allowduplicate`, `optional`, `len`, `noautovalidity`, `externsync`.
- Repeated feature/property pattern: `VkPhysicalDevice*Features*` (enable bits) + `VkPhysicalDevice*Properties*` (limits/capabilities).
- Notable clusters in this chunk:
  - Apple interop (`VkExportMetal*EXT`, `VkImportMetal*EXT`, `IOSurface`).
  - Robustness/fault/reporting (`VkPipelineRobustness*`, `VkDeviceFault*`).
  - Swapchain/present maintenance and scaling (`VkSurfacePresent*`, `VkSwapchainPresent*`).
  - Shader/pipeline evolution (`VkShaderCreateInfoEXT`, descriptor-buffer/heap mappings, shader object features).
  - Vendor AI/ML/data-graph/tensor additions (`*ARM`, `*QCOM`, `*AMDX`, `*NV`, `*VALVE`, `*OHOS`, `*QNX`).
  - Device-address command family (`VkDeviceAddressRangeKHR`, `Vk*2InfoKHR` command structs).
- Constants block introduces canonical limits/macros such as `VK_UUID_SIZE`, `VK_MAX_DESCRIPTION_SIZE`, `VK_WHOLE_SIZE`, `VK_QUEUE_FAMILY_*`.

**Dependencies**
- Depends on previously defined Vulkan base types (`VkStructureType`, `VkBool32`, flag types, handles) and platform/native types (`MTLDevice_id`, `IOSurfaceRef`, `OHNativeWindow`, `_screen_buffer`).
- Depends on extension enum values via `values="VK_STRUCTURE_TYPE_*"` and descriptor/flag enums referenced in members.
- Unions (`VkResourceDescriptorDataEXT`, `VkDescriptorMappingSourceDataEXT`) depend on selector enums (`VkDescriptorType`, `VkDescriptorMappingSourceEXT`).

**Integration role**
- Acts as authoritative registry input for generated C headers, validation metadata, loader/ICD interfaces, and extension tables in Mesa/Vulkan toolchains.
- The transition to `API Constants` and core enums marks a boundary between type declarations and token namespace definitions consumed by generators.

**Risks**
- Alias churn (`EXT`/`KHR`/vendor aliases) can cause accidental duplicate handling or stale mappings in generators.
- `len`/pointer/count contracts are dense; mistakes here propagate to invalid validation layers or bindings.
- `noautovalidity` fields indicate areas where automatic validation is intentionally limited; higher chance of manual-spec mismatch.
- Heavy platform-specific handles increase portability and conditional-compilation complexity.
- New/experimental vendor blocks (data graph, tensor, descriptor heap mapping) may evolve quickly and break downstream assumptions.

**Study notes**
- Read this chunk by pattern, not linearly: feature bits -> properties -> create/dispatch/runtime structs.
- Track extension families by suffix (`KHR/EXT/NV/ARM/QCOM/...`) and alias relationships first.
- For tooling work, prioritize verifying:
  - `sType`/`values` consistency,
  - `structextends` chain legality,
  - `len` fields and optionality pairs,
  - selector-driven unions against enum domains.

### Chunk 6: `chunk-bb8768a0eab1-00006-of-00013`

## CHUNK Notes: `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes `1310720-1572864`)

**Purpose**
- This chunk is a schema/data segment of Vulkan’s canonical registry XML, defining large blocks of enum/bitmask constants and the start of core command signatures.
- It serves as source-of-truth input for generated headers, loader/validation metadata, docs, and tooling in Mesa/Vulkan ecosystems.

**Important symbols and configuration patterns**
- Core fixed enums: `VkCompareOp`, `VkPolygonMode`, `VkBlendFactor`, `VkResult`, `VkStructureType`, `VkObjectType`, etc.
- Large format table: `VkFormat` values (uncompressed, depth/stencil, BC/ETC/ASTC compressed formats).
- Bitmask families: memory, pipeline, access/stage, usage, synchronization, descriptor, query, rendering, video, and many extension/vendor flag sets.
- “Versioned” flag models appear in parallel, e.g. `VkAccessFlagBits` vs `VkAccessFlagBits2`, `VkPipelineStageFlagBits` vs `VkPipelineStageFlagBits2`, `VkFormatFeatureFlagBits` vs `VkFormatFeatureFlagBits2`.
- Alias/deprecation metadata is explicit (`alias=...`, `deprecated="aliased"`), plus reserved/unused slots and comments about non-alias rules (e.g., sampler mirror clamp reservation).
- Command metadata starts here: `<command>` entries with `successcodes`, `errorcodes`, `queues`, `renderpass`, `cmdbufferlevel`, `tasks`, `externsync`, `len`, `optional`, and API split (`vulkan` vs `vulkansc`).

**Dependencies**
- Depends on shared Vulkan registry conventions (`type`, `enum`, `bitmask`, command parameter annotations).
- References many external extension namespaces (`KHR`, `EXT`, `NV`, `AMD`, `QCOM`, `ARM`, etc.) and dual API targets (`vulkan`, `vulkansc`).
- Consumed by codegen/validation/doc pipelines that interpret XML attributes semantically (not just textually).

**Integration role**
- Defines compatibility and behavior contracts for runtime and tooling: object lifetimes, sync semantics, queue support, valid return codes, and feature gating.
- Command definitions here begin core lifecycle and execution APIs (`vkCreateInstance`, `vkCreateDevice`, memory/buffer/image/pipeline creation, command buffer recording, transfer/draw/dispatch/barrier commands).

**Risks / sharp edges**
- High churn and extension growth can cause generator drift if parsers don’t handle aliases, reserved values, or 64-bit bitmasks correctly.
- Dual-path differences (`vulkan` vs `vulkansc`) can be missed, especially distinct `errorcodes` and behavior contracts.
- Sync metadata (`externsync`, implicit sync params, stage/access flags) is easy to mis-handle and leads to subtle validation/runtime bugs.
- Enum value collisions or wrong assumptions about contiguity are dangerous; comments explicitly warn about non-aliasable reserved values.

**Study notes**
- Treat this file as declarative API spec data, not implementation code.
- When studying commands, read attributes first (`queues`, `renderpass`, `tasks`, `successcodes/errorcodes`) before parameters.
- Track migration patterns: legacy + “2” flag families, alias bridges, and extension interaction comments.
- For tooling work, validate parser support for: optional+len rules, alias-only entries without value, bitwidth=64, and API-specific command overloads.

### Chunk 7: `chunk-bb8768a0eab1-00007-of-00013`

## CHUNK Notes — `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes `1572864-1835008`)

### Purpose
This chunk is part of Vulkan’s XML command registry: a declarative API catalog used to define command signatures, metadata, valid usage shape, and extension/core aliasing. It is source-of-truth input for generated Vulkan headers/loaders/validation metadata in downstream tooling.

### Important symbols/configuration seen
- `<command>` entries define full prototypes and parameters (`<proto>`, `<param>`).
- Behavioral metadata attributes are heavily used:
  - `export`, `api` (vulkan/vulkansc split),
  - `queues`, `renderpass`, `videocoding`, `cmdbufferlevel`,
  - `tasks` (`action`, `state`, `synchronization`, `indirection`),
  - `conditionalrendering`, `allownoqueues`,
  - `successcodes` / `errorcodes`.
- Parameter-shape/validation metadata:
  - `optional`, `len`, `externsync`, `objecttype`, `noautovalidity`, `altlen`.
- Alias/promotion pattern is explicit:
  - many `KHR/EXT/NV/...` names alias to core commands (e.g. `vkCmdPipelineBarrier2KHR` -> `vkCmdPipelineBarrier2`).

### Major API families in this chunk
- Query/timestamp/render pass command buffer ops.
- Surface/swapchain/presentation across many platforms (Wayland/X11/Win32/DirectFB/FUCHSIA/QNX/Metal/headless/etc.).
- Debug APIs (`DebugReport`, `DebugMarker`, `DebugUtils`).
- External memory/semaphore/fence handle interop (Win32 FD/Zircon/SciSync/etc.).
- Device groups, memory requirement v2 APIs, descriptor templates/push descriptors.
- Dynamic rendering (`vkCmdBeginRendering` / `vkCmdEndRendering`) and dynamic state expansion (`vkCmdSet*` large block).
- Synchronization2 (`vkCmdSetEvent2`, `vkCmdWaitEvents2`, `vkCmdPipelineBarrier2`, `vkQueueSubmit2`).
- Ray tracing + acceleration structures (KHR/NV), deferred ops, micromaps.
- Video encode/decode session lifecycle and command recording.
- Vendor/tooling extensions (INTEL performance, AMD timing/antilag, NV CUDA interop, decompression, etc.).

### Dependencies and integration role
- Depends on a very wide Vulkan type universe (`Vk*`) plus platform-native types (`HANDLE`, `Display`, `xcb_connection_t`, `AHardwareBuffer`, etc.).
- Integrates with registry consumers that generate:
  - function declarations and dispatch tables,
  - extension/core feature maps,
  - validation/synchronization rule databases,
  - command capability gating by queue/pass/video context.
- Alias entries are key for maintaining backward compatibility while promoting extension APIs to core.

### Risks / gotchas
- Parser complexity: mixed metadata styles (`len` formulas, array syntax like `combinerOps[2]`, optional dual forms).
- API variants with same command name but different `api` contracts (notably `vulkan` vs `vulkansc`) can cause generation mismatches.
- Synchronization annotations (`externsync="true/maybe"`) are easy to mis-handle if tools simplify them.
- Platform-handle commands are high-risk for portability if consumers don’t gate by platform/extension.
- Chunk begins/ends mid-stream (start is clipped; end truncates at `vkDestroyMicromapEXT`), so complete semantic context requires adjacent chunks.

### Study notes
- Read commands by prefix (`vkCmd*` recording vs `vkGet*` query vs `vkCreate*/vkDestroy*` lifecycle).
- Track promotion chains via `alias` to avoid treating extension/core variants as separate semantics.
- For capability reasoning, prioritize `queues` + `renderpass` + `videocoding` + `cmdbufferlevel` together, not individually.
- For validation/tooling research, focus on commands with rich `successcodes/errorcodes` and complex `len/optional/externsync` metadata first.

### Chunk 8: `chunk-bb8768a0eab1-00008-of-00013`

### CHUNK: `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes `1835008-2097152`)

**Purpose**
- This chunk is a registry-definition segment that does two major jobs:
- It enumerates a large block of Vulkan command signatures (many vendor/extension commands, plus aliases to core forms).
- It defines core API composition for Vulkan 1.0→1.4 using internal staged features (`VK_BASE_VERSION_*`, `VK_COMPUTE_VERSION_*`, `VK_GRAPHICS_VERSION_*`) and then starts the `<extensions>` catalog (`VK_KHR_surface`, `VK_KHR_swapchain`, etc.).

**Important symbols / configuration patterns**
- Command metadata fields are critical: `queues`, `renderpass`, `cmdbufferlevel`, `tasks`, `conditionalrendering`, `externsync`, `successcodes`, `errorcodes`, `optional`, `len`, `alias`, `export="vulkan"`, `allownoqueues`.
- High-volume command families in this slice include:
- Micromap / acceleration-structure-adjacent (`vkCmdCopyMicromapEXT`, `vkGetMicromapBuildSizesEXT`, etc.).
- Shader object and binary paths (`vkCreateShadersEXT`, `vkCmdBindShadersEXT`, `vkGetShaderBinaryDataEXT`).
- Descriptor/push modernization (`vkCmdBindDescriptorSets2`, `vkCmdPushConstants2`, `vkCmdPushDescriptorSet2`).
- Vendor compute/graph/tensor blocks (AMDX execution graph, ARM data graph/tensor/instrumentation, NV optical flow/latency, QCOM tile/perf, OHOS native buffer).
- Core version decomposition is explicit and layered:
- Internal feature nodes (`VK_BASE/COMPUTE/GRAPHICS_VERSION_X_Y`) define types/enums/commands.
- Public `VK_VERSION_X_Y` nodes mostly express required feature bits and dependency wiring.
- Promotion/deprecation mapping is encoded in-place via `<require comment="Promoted from ...">` and `<deprecate ... supersededby=...>`.

**Dependencies and relationships**
- Dependency chains are explicit (`depends="VK_GRAPHICS_VERSION_1_0"`, `VK_VERSION_1_4 depends on VK_GRAPHICS_VERSION_1_4`, etc.).
- Many core capabilities are tied to extension provenance (e.g., sync2, dynamic rendering, maintenance5/6, map_memory2).
- Vulkan SC (`VKSC_VERSION_1_0`) inherits then removes unsupported Vulkan pieces via `<remove>` blocks, which is a major compatibility branch in this schema.

**Integration role**
- Downstream generators (headers, dispatch tables, validation metadata, docs) rely on these exact XML attributes.
- Mesa/Vulkan tooling uses this file as normative input for command prototypes, aliasing, feature availability, and promotion/deprecation behavior.
- The internal base/compute/graphics split is a key normalization layer before emitting final public API surfaces.

**Risks**
- Alias/supersession drift can cause duplicate or missing entrypoints in generated code.
- Misreading `depends` and feature requirements can enable APIs without required feature bits.
- Vendor-heavy command blocks increase parser fragility if tooling assumes only core/KHR patterns.
- `externsync`, `optional`, and `len` metadata are easy to mishandle and can propagate into incorrect validation behavior.

**Study notes**
- Treat this chunk as schema, not implementation: semantics live in tag attributes.
- Build a crosswalk table while studying:
- `command -> extension/core version -> alias -> queue/renderpass/task constraints -> success/error codes`.
- Separately track promotion timelines (`KHR/EXT -> VK_VERSION_1.x`) and deprecations; this is where most compatibility logic originates.
- This chunk is partial (starts/ends mid-stream), so avoid concluding full extension coverage from it alone.

### Chunk 9: `chunk-bb8768a0eab1-00009-of-00013`

### `sources/graphics/mesa/src/vulkan/registry/vk.xml` (chunk `bb8768a0...00009/00013`)

**Purpose**
- This chunk is the Vulkan extension registry segment defining extension IDs roughly `19` through `166` (plus KHR ray-tracing IDs `348/349`).
- It declares extension metadata and machine-readable API deltas used by code generators/loaders: constants, enum/value additions, struct/handle types, commands, feature bits, promotion/deprecation lineage, and dependency gates.

**Important symbols/configuration patterns**
- Extension metadata attributes heavily used here:
  - `type` (`instance`/`device`)
  - `depends` (boolean-like dependency expressions)
  - lifecycle flags: `promotedto`, `deprecatedby`, `obsoletedby`
  - status/scope: `supported`, `ratified`, `provisional`, `platform`, `specialuse`, `nofeatures`
- Core XML blocks:
  - `<require>`: adds enums/types/commands/features under conditions
  - `<deprecate>` / `<remove>`: migration and portability adjustments
- Common generated identifiers:
  - `*_SPEC_VERSION`, `*_EXTENSION_NAME`
  - `VK_STRUCTURE_TYPE_*`, `VK_OBJECT_TYPE_*`, `VK_*_BIT*`, `VK_*_FEATURE*`
- Notable large extension families in this slice:
  - Video: `VK_KHR_video_queue`, decode/encode H264/H265 extensions
  - External resource sharing: `VK_KHR_external_memory/*`, `external_semaphore/*`, `external_fence/*`, plus Win32/FD variants
  - Modern rendering/pipeline: `VK_KHR_dynamic_rendering`, `VK_EXT_descriptor_indexing`, `VK_EXT_descriptor_heap`
  - Ray tracing: `VK_KHR_acceleration_structure`, `VK_KHR_ray_tracing_pipeline`, `VK_KHR_ray_query`, legacy `VK_NV_ray_tracing`
  - Platform surfaces/presentation: GGP, NN, MVK iOS/macOS, display/control extensions

**Dependencies and integration role**
- This section is dependency-dense and acts as a compatibility contract between extensions and core versions (`VK_VERSION_1_1/1_2/1_3/1_4`) and between peer extensions (`VK_KHR_get_physical_device_properties2`, `VK_KHR_synchronization2`, etc.).
- Alias mapping is pervasive to unify extension names with promoted core symbols; generators must preserve aliases to support old/new API names.
- Platform-guarded entries (`platform="win32"`, `android`, `macos`, `ios`, `xlib_xrandr`) define conditional API surface for loader/runtime build targets.

**Risks / gotchas**
- Dependency expressions are complex; incorrect parser logic can enable invalid symbol sets.
- Alias + deprecated symbol coexistence can cause duplicate-definition or wrong-feature gating bugs in bindings.
- Reserved/disabled extensions and placeholder enums exist; treating them as active can pollute generated APIs.
- Provisional/beta (`protect="VK_ENABLE_BETA_EXTENSIONS"`, `platform="provisional"`) must be compile-time gated.
- Mixed lifecycle states (promoted/deprecated/obsoleted) require careful feature-resolution order in tooling.

**Study notes**
- Best studied as thematic clusters: video, external handles/sync, rendering modernization, ray tracing.
- For each extension, track:
  1. enable condition (`depends`, platform, API version),
  2. new commands/types,
  3. promoted/deprecated aliases,
  4. required feature struct fields.
- Pay extra attention to `VK_EXT_descriptor_heap` and ray-tracing extensions: they include broad API surface and many cross-extension hooks.

### Chunk 10: `chunk-bb8768a0eab1-00010-of-00013`

### Chunk Notes: `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes 2359296–2621440)

**Purpose**
- This chunk is part of Vulkan registry extension declarations, covering a dense range of device/instance extensions (roughly `VK_NV_representative_fragment_test` through `VK_EXT_mesh_shader` and into its tail).
- It defines API surface metadata used for codegen/spec tooling: extension identity, dependency logic, enums, structs, commands, feature bits, promotion/deprecation lineage, and platform/provisional guards.

**Important Symbols / Configuration**
- Core extension metadata fields heavily used here: `name`, `number`, `type`, `depends`, `supported`, `promotedto`, `deprecatedby`, `ratified`, `provisional`, `platform`, `specialuse`, `nofeatures`.
- `require` blocks bind extension contents:
  - `enum` additions and aliases (many EXT/NV/KHR/core alias bridges).
  - `type` declarations for feature/property/create-info structs.
  - `command` declarations (entry points).
  - `feature` declarations mapping feature names to carrier structs.
- Lifecycle and migration machinery is explicit:
  - Alias-based promotion from vendor/EXT to KHR/core.
  - `deprecate` blocks with `supersededby` mappings (notably in `VK_KHR_synchronization2` and `VK_KHR_device_address_commands`).
- Complex dependency expressions appear frequently (`+`, `,`, nested parentheses), including feature-conditional requires and extension-conditional enum injection.

**Key Extension Clusters in This Chunk**
- Ray tracing / acceleration structure lineage (`VK_NV_ray_tracing` remnants, motion blur, descriptor-buffer AS capture hooks).
- Dynamic rendering / fragment density / shading rate / mesh shading ecosystems.
- Synchronization and command model modernization (`VK_KHR_synchronization2`, `VK_KHR_device_address_commands`).
- Memory/addressing evolution (`VK_EXT_buffer_device_address` → `VK_KHR_buffer_device_address`, host image copy, map_memory2/placed mapping).
- Video pipeline growth (`VK_KHR_video_encode_queue` and related flags/layouts).
- Tooling/devtools/debug-oriented extensions (`pipeline executable properties`, `tooling info`, `device memory report`, Intel/NV diagnostics/perf).

**Dependencies**
- Strong reliance on baseline capability chains such as `VK_KHR_get_physical_device_properties2` + Vulkan 1.1+.
- Many extensions require other extensions’ symbols conditionally (e.g., mesh/device-generated commands, synchronization2 add-ons, format feature flags2 interactions).
- Platform-specific branches are embedded (`win32`, `metal`, `fuchsia`, `ggp`, provisional beta-protected NV CUDA kernel launch).

**Integration Role**
- Acts as canonical registry input for generated Vulkan headers, dispatch tables, extension capability maps, and validation/spec cross-references in Mesa’s Vulkan stack.
- Alias and deprecate data here is critical for preserving backward compatibility while exposing promoted/core names.

**Risks / Pitfalls**
- Mis-parsing dependency expressions can silently drop required symbols.
- Alias/deprecate handling mistakes can cause duplicate/missing enums or wrong command exposure.
- Conditional `require` blocks tied to other extensions/features can create subtle generation-order bugs.
- Provisional/beta-protected items (`VK_ENABLE_BETA_EXTENSIONS`) can leak if guards are mishandled.
- Disabled placeholder extensions reserve numbers/bits; generators must ignore safely without shifting numbering assumptions.

**Study Notes**
- Read this chunk as a transition map: vendor extension → KHR → core, with alias and supersession breadcrumbs.
- For implementation work, prioritize understanding `VK_KHR_synchronization2`, `VK_EXT_descriptor_buffer`, and `VK_KHR_device_address_commands`; they reshape broad API usage patterns.
- Track feature enablement flow carefully: extension presence alone is insufficient when explicit `feature` structs are required in `pNext` chains.

### Chunk 11: `chunk-bb8768a0eab1-00011-of-00013`

### `sources/graphics/mesa/src/vulkan/registry/vk.xml` (chunk `bb8768a0eab1-00011-of-00013`)

**Purpose (in this chunk)**
- This slice is the Vulkan extension registry block covering roughly extension IDs `330` through `508`.
- It declaratively defines extension metadata and API surface additions: enums, struct types, commands, feature bits, aliases, promotions, deprecations, and platform guards.

**Important symbols/configuration patterns**
- Core extension metadata fields used heavily:
  - `name`, `number`, `type` (`instance`/`device`), `depends`, `supported`, `platform`
  - lifecycle/status tags: `promotedto`, `deprecatedby`, `provisional`, `ratified`, `nofeatures`, `specialuse`
- `require` blocks add:
  - `enum` entries (new tokens, bit positions, aliases)
  - `type` declarations (feature/property structs and object/flag types)
  - `command` declarations (new Vulkan entry points)
  - `feature` gates mapping boolean features to specific structs.
- Frequent aliasing/promotion bridges:
  - Vendor/EXT/KHR aliases to core (`VK_VERSION_1_3`/`1_4`) and cross-vendor promoted replacements.
- `deprecate` blocks appear for legacy flag families (e.g., migration to `*FlagBits2`/64-bit flag models).

**Dependency and gating behavior**
- Dependency expressions are complex and compositional (`+`, `,`, parentheses), combining extension and core-version requirements.
- Several extensions add secondary `require depends="..."` blocks, making symbol availability conditional by additional features/extensions.
- Platform-specific APIs are present (`win32`, `directfb`, `fuchsia`, `sci`, `ohos`, `android`, `screen`), plus beta/provisional protection (`VK_ENABLE_BETA_EXTENSIONS`).

**Integration role**
- This chunk is a schema source for Vulkan code generation in Mesa’s Vulkan stack:
  - token/header generation,
  - dispatch/prototype inclusion,
  - feature/property struct wiring,
  - extension enablement logic and conditional compilation.
- It is the canonical place where new extension capabilities first become machine-readable for downstream tooling.

**Risks / maintenance concerns**
- High alias density increases risk of duplicate/legacy name handling bugs.
- Promotion/deprecation chains can drift if downstream generators don’t normalize correctly.
- Conditional `depends` and per-feature gates can cause subtle missing-symbol or wrongly-exposed API issues.
- Disabled/reserved extension placeholders still carry enum reservations; careless filtering can leak non-usable symbols.
- Provisional/platform-scoped items require strict guard handling to avoid build/runtime mismatches.

**Study notes**
- Treat each extension as: metadata → `require` symbols → feature gate(s) → lifecycle links.
- Prioritize reading for high-impact clusters in this chunk:
  - dynamic state/shader object evolution (`EXT_extended_dynamic_state2/3`, `EXT_shader_object`),
  - maintenance waves (`KHR_maintenance4/5`),
  - ray tracing/micromap family (`EXT_opacity_micromap`, related NV/KHR items),
  - swapchain/present maintenance (`KHR_present_id2`, `present_wait2`, `swapchain_maintenance1`).
- For implementation tracing, map `command` names and `feature` struct members from this XML to generated Mesa Vulkan headers/dispatch tables.

### Chunk 12: `chunk-bb8768a0eab1-00012-of-00013`

## CHUNK Notes — `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes `2883584-3145728`)

### Purpose
This chunk is a high-density registry segment defining:
- Vulkan extension metadata and API surface for extension numbers `509` through `693`.
- The transition from `<extensions>` into the beginning of `<formats>`, where core `VkFormat` records are declared (component layout, numeric format, compression class, SPIR-V image format mapping).

It is declarative schema input used by Vulkan/Mesa codegen, not runtime logic.

### Important Symbols / Configuration
Key XML fields and patterns in this chunk:
- Extension control: `name`, `number`, `type` (`device`/`instance`), `supported` (`vulkan`, `vulkansc`, `disabled`), `depends`, `promotedto`, `deprecatedby`, `ratified`, `platform`, `specialuse`, `nofeatures`.
- API payload under `<require>`:  
  - Constants: `*_SPEC_VERSION`, `*_EXTENSION_NAME`.  
  - Enum injections into existing enums via `extends`, `offset`, `bitpos`, `alias`.  
  - New types via `<type name=...>`.  
  - New commands via `<command name=...>`.  
  - Feature toggles via `<feature name=... struct=...>`.
- Many “placeholder/reserved” disabled extensions exist to reserve IDs/bit positions.
- Formats section schema uses: `class`, `blockSize`, `texelsPerBlock`, `packed`, `blockExtent`, `compressed`, component entries, optional `spirvimageformat`.

### Dependencies and Coupling
Strong dependency graph usage:
- Common baseline: `VK_KHR_get_physical_device_properties2` + `VK_VERSION_1_1`.
- Cross-extension gating via `depends` expressions with `+` and `,` groupings.
- Conditional `<require depends="...">` blocks add extra enums/types/commands only when parent capability is present.
- Heavy coupling clusters in this chunk:
  - Video stack (`video_decode_*`, `video_encode_*`, maintenance/intra-refresh/quantization map).
  - Ray tracing / micromap / acceleration structure (`VK_KHR_opacity_micromap`, NV cluster/partitioned AS).
  - Maintenance rollups (`VK_KHR_maintenance6`..`11`) with aliases/promotions.
  - Vendor data-graph track (ARM/QCOM).
  - Platform-specific instance/device extensions (QNX, OHOS, SEC UBM, Metal interop).

### Integration Role
This portion likely feeds generated:
- Vulkan headers and enum/type/command declarations.
- Loader/ICD extension tables and feature/property chain structs.
- Validation and capability checks tied to `depends`, `feature`, and `supported`.
- Format capability tables and SPIR-V image-format compatibility metadata.

The formats subsection is foundational for format introspection paths (channel order, bit widths, compressed block geometry, depth/stencil classes).

### Risks / Edge Cases
- Dependency-expression parsing is non-trivial; wrong precedence handling can enable invalid APIs.
- Alias/promotion consistency risk (e.g., KHR extensions promoted to core 1.4 with alias enums/types).
- Disabled placeholder extensions still reserve bits/enums; generators must avoid exposing them as supported features.
- Duplicate command reference appears across extensions (`vkGetPhysicalDeviceQueueFamilyDataGraphEngineOperationPropertiesARM`), so de-duplication in codegen matters.
- Mixed vendor/ratified/provisional-like breadth increases chance of registry drift impacts.
- Chunk ends mid-format list (`ASTC` entries), so format analysis is partial.

### Study Notes
- Track this chunk as “late extension namespace + early format catalog.”
- For deeper understanding, cross-check:
  - Type definitions for listed structs/enums in `<types>`.
  - Command prototypes in `<commands>`.
  - Any generator scripts consuming `depends`, `alias`, and `supported="disabled"`.
- Useful thematic groupings for later review: maintenance extensions, video extensions, ray tracing extensions, data graph extensions, and platform surface/memory interop.

### Chunk 13: `chunk-bb8768a0eab1-00013-of-00013`

## `sources/graphics/mesa/src/vulkan/registry/vk.xml` (chunk `bb8768a0eab1-00013-of-00013`)

### Purpose
This chunk is a large declarative ruleset near the end of Vulkan registry data. It defines:
1. Additional `VkFormat` entries (compressed, YCbCr multi-plane, packed/bit-extended, vendor formats).
2. SPIR-V extension and capability allowlists with Vulkan version/feature/extension gating.
3. Machine-readable synchronization taxonomy (`syncstage`, `syncaccess`, `syncpipeline`).
4. Vulkan video codec/profile/capability/format metadata for decode/encode pipelines.

### Important symbols/configuration
- **Format metadata (`<format>`)**
  - Key attributes: `blockSize`, `texelsPerBlock`, `blockExtent`, `compressed`, `chroma`, `packed`, `planeIndex`.
  - Notable families: ASTC LDR/HDR (2D + 3D block variants), PVRTC, YCbCr 420/422/444 multi-plane formats, ARM packed formats (`R10X6*`, `R12X4*`, `R14X2*`, bool/float8/bfloat16 encodings).
  - Multi-plane definitions link per-plane compatibility via `<plane ... compatible="VK_FORMAT_*">`.
- **SPIR-V extension gating (`<spirvextensions>`)**
  - Each `spirvextension` maps to one or more Vulkan enablers: core version and/or extension.
  - Includes core/KHR plus many vendor namespaces (NV, EXT, ARM, QCOM, HUAWEI, VALVE, etc.).
- **SPIR-V capability gating (`<spirvcapabilities>`)**
  - Fine-grained enables against feature structs (`struct` + `feature`), properties (`property` + `member` + `value`), versions, or extensions.
  - Captures aliasing/back-compat paths (e.g., Vulkan 1.2+ feature structs vs extension feature structs).
- **Synchronization model (`<sync>`)**
  - `syncstage`: stage -> supported queues + optional aliases/equivalences.
  - `syncaccess`: access -> legal stages + equivalence groups.
  - `syncpipeline`: canonical stage orderings for graphics/compute/transfer/ray/video/etc., with extension-dependent pipelines.
- **Video codec schema (`<videocodecs>`)**
  - Base codec classes (`Decode`, `Encode`) extended by concrete codecs (H.264/H.265/VP9/AV1).
  - Profiles and optional capability-gated format variants (e.g., quantization delta/emphasis maps).

### Dependencies
- Depends heavily on Vulkan core version progression (`VK_VERSION_1_0`..`1_4`), extension names, and feature/property struct names.
- Cross-links between sections:
  - Format names reused as compatible plane formats.
  - SPIR-V capability/extension names tied to Vulkan feature bits.
  - Sync enums aligned with pipeline stage/access enums.
  - Video codec entries depend on `VkVideo*` capability/profile structs and codec operation enums.

### Integration role
- Acts as **single-source registry data** consumed by generators/validators/docs in Mesa/Vulkan tooling.
- Drives correctness of:
  - format support tables and image-plane rules,
  - shader capability validation and feature negotiation,
  - synchronization validation logic,
  - video queue/profile capability negotiation paths.

### Risks
- **High maintenance coupling:** many repeated stage/access lists and feature gates; updates can drift.
- **Version/extension dual-path complexity:** core promotion + extension fallback paths are easy to mis-specify.
- **Vendor expansion pressure:** rapid growth of vendor-specific entries increases chance of stale aliases/gates.
- **Known duplication concern is explicit:** inline TODO comment suggests current sync representation is duplication-prone.

### Study notes
- Read this as schema-driven policy, not executable logic.
- For any Vulkan enum/feature issue, trace in this order:
  1. exact symbol in `spirvextensions`/`spirvcapabilities` or `sync*`,
  2. enabling condition (`version`, `extension`, `struct.feature`, `property.member`),
  3. alias/equivalent paths.
- For YCbCr formats, pay attention to `planeIndex`, `widthDivisor`/`heightDivisor`, and compatible per-plane formats; that is where most interpretation mistakes happen.
