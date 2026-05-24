# Research: sources/gaming/dxvk/src/dxvk/dxvk_extension_provider.h

Source group: `group-017813-bfdd1f11af7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_device_info.cpp`
- **Purpose:** Implements `DxvkDeviceCapabilities` discovery/selection pipeline: enumerate device extensions/features/properties/queues/memory, filter/disable unsafe features, enable final Vulkan feature chain and queue create infos.
- **Important symbols/config:** `CORE_VERSIONS`, `EXTENSIONS_WITH_FEATURES`, `EXTENSIONS_WITH_PROPERTIES`, `getFeatureList()`, `disableUnusedFeatures()`, `checkDeviceCompatibility()`, `enableFeaturesAndExtensions()`, `enableQueues()`, `decodeDriverVersion()`.
- **Dependencies:** Vulkan physical-device queries, `DxvkInstance` options (`enableDescriptorHeap`, `enableDescriptorBuffer`, `enableUnifiedImageLayout`), platform checks (`env::is32BitHostPlatform`), DXVK limits (`MaxTotalPushDataSize`), extension helpers in `vk::*`.
- **Integration role:** Central gatekeeper before device creation; determines required+optional behavior (descriptor model, present extensions, sparse support, queue mapping), and exports data for external-device interop paths (`queryDeviceExtensions/Queues/Features`).
- **Risks:** Heuristic driver gating can age poorly; macro-maintained extension lists must stay consistent with feature structs; alias-removal logic assumes preferred extension ordering; feature dependencies are manual and easy to regress when adding new extensions.
- **Study notes:** Trace constructor flow first, then `getFeatureList()` required flags, then `disableUnusedFeatures()` dependency pruning to understand why an extension appears/disappears for a given GPU.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_device_info.h`
- **Purpose:** Defines capability data model (`DxvkDeviceInfo`, `DxvkDeviceFeatures`, `DxvkDeviceExtensionInfo`, queue/memory structs) plus `DxvkDeviceCapabilities` interface.
- **Important symbols/config:** `FeatureEntry`, `queryDeviceExtensions/Queues/Features`, `isSuitable`, helper templates `copyFeature`, `chainFeature`, `chainProperties`.
- **Dependencies:** Vulkan typed structs (`VkPhysicalDevice*Features*`, `*Properties*`), DXVK `Version`, `vk::scanChain`.
- **Integration role:** Contract used by device init and any external Vulkan device import path to align enabled features/extensions with DXVK assumptions.
- **Risks:** Strong coupling between struct members and `.cpp` macro lists; bool-only extension members (`VkBool32`) versus typed feature structs require careful handling in helper overloads.
- **Study notes:** The helper overload set is the key abstraction: same code path handles full structs and `VkBool32` pseudo-features.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_extension_provider.h`
- **Purpose:** Abstract provider interface for extra instance/device extension sets.
- **Important symbols/config:** `DxvkExtensionProvider` virtual API (`getInstanceExtensions`, `getDeviceExtensions`, `init*Extensions`), `DxvkExtensionList`.
- **Dependencies:** `DxvkInstance`, Vulkan extension property structs.
- **Integration role:** Pluggable extension source used during instance/device capability assembly.
- **Risks:** `adapterId` stability is assumed across Vulkan instances; provider implementations must keep deterministic adapter mapping.
- **Study notes:** Review concrete providers to see which layers/features are injected and at what lifecycle point.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_fence.cpp`
- **Purpose:** Timeline-semaphore fence wrapper with optional Win32 shared-handle import/export and callback-based async waits.
- **Important symbols/config:** `DxvkFence` ctor/dtor, `enqueueWait`, `run`, `wait`, `sharedHandle`, `initKmtHandles`; uses `VkSemaphoreTypeCreateInfo` (timeline), optional `VkExportSemaphoreCreateInfo`.
- **Dependencies:** `DxvkDevice`, Vulkan semaphore external-handle APIs, Windows `D3DKMT*` interop.
- **Integration role:** Synchronization primitive bridging GPU timeline values with CPU waits/events and cross-process/driver-sharing paths.
- **Risks:** Wait queue ordering uses `std::priority_queue` semantics and should be reviewed against intended “next value first” behavior; background thread polls with timeout (latency/CPU tradeoff); Windows interop path is feature- and platform-sensitive.
- **Study notes:** Map lifecycle: create/import semaphore -> optional KMT extraction -> enqueue callbacks -> worker thread waits and dispatches.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_fence.h`
- **Purpose:** Fence API/types (`DxvkFenceCreateInfo`, `DxvkFenceValuePair`, `DxvkFence`).
- **Important symbols/config:** shared-handle config (`sharedType`, `sharedHandle`), `QueueItem` ordering operators, event callback type `DxvkFenceEvent`.
- **Dependencies:** Vulkan semaphore handle types, DXVK threading primitives (`mutex`, `condition_variable`, `thread`), `DxvkAdapter`/Windows handle types.
- **Integration role:** Public synchronization object used by higher-level command submission/scheduling code.
- **Risks:** Queue comparator semantics directly affect callback dispatch correctness; API is currently Windows-centric for shared handles.
- **Study notes:** Pair with `.cpp` to verify how queue ordering operators interact with `std::priority_queue` default comparator.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_format.cpp`
- **Purpose:** Static Vulkan format metadata table (`g_formatInfos`) and lookup helpers.
- **Important symbols/config:** `DxvkFormatCount=157`, grouped range table `g_formatGroups`, `lookupFormatInfoSlow`, `getLinearFormat`.
- **Dependencies:** Vulkan format enums, `DxvkFormatInfo`/flags definitions.
- **Integration role:** Core utility for render-target setup, swizzle/write-mask decisions, resolve behavior, and format capability decisions throughout graphics code.
- **Risks:** Table/index correctness depends on enum-range assumptions; extending Vulkan formats requires synchronized updates to count/groups/table ordering.
- **Study notes:** Fast path handles contiguous legacy range up to `VK_FORMAT_BC7_SRGB_BLOCK`; newer/non-contiguous formats route through group lookup.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_format.h`
- **Purpose:** Format metadata types and lookup API.
- **Important symbols/config:** `DxvkFormatFlag`, `DxvkFormatInfo`, `DxvkFormatFeatures`, `DxvkFormatLimits`, `lookupFormatInfo`, `getDefaultResolveMode`, `getLinearFormat`.
- **Dependencies:** Vulkan format/aspect/feature types and DXVK `Flags<>`.
- **Integration role:** Shared type contract for format-dependent pipeline/renderpass/image logic.
- **Risks:** `lookupFormatInfoSlow` may return `nullptr` for unsupported/unknown formats; callers must avoid unchecked dereference.
- **Study notes:** `getDefaultResolveMode` intentionally forces `SAMPLE_ZERO` for depth/stencil and integer formats.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_framebuffer.cpp`
- **Purpose:** Computes framebuffer metadata from attached image views without creating a Vulkan framebuffer object.
- **Important symbols/config:** `DxvkFramebufferInfo` ctor, `computeRenderSize`, `findAttachment`, `isWritable`, `getRtInfo`.
- **Dependencies:** `DxvkImageView`, render-target container types, layout-aspect helpers (`vk::getWritableAspectsForLayout`).
- **Integration role:** Feeds pipeline/rendering decisions (formats, size, writable aspects, sample count) for dynamic rendering and clear/optimization paths.
- **Risks:** Mixed-size attachments collapse to min extent/layers (intentional compatibility behavior but can hide app inconsistencies); sample count is taken from attached views with no explicit mismatch check here.
- **Study notes:** Attachment index array stores color slot or `-1` for depth, simplifying generic attachment iteration.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_framebuffer.h`
- **Purpose:** Declares framebuffer/attachment/render-target metadata structures and attachment-access tracker.
- **Important symbols/config:** `DxvkRenderTargets`, `DxvkRenderingInfo`, `DxvkFramebufferInfo`, `DxvkAttachmentMask`.
- **Dependencies:** Image/view, graphics state, renderpass/pipeline layout headers.
- **Integration role:** Shared representation of active render targets and access intent used by command recording and pipeline selection.
- **Risks:** `DxvkAttachmentMask` bit packing assumes bounded RT count and consistent bit allocation across read/write/depth/stencil domains.
- **Study notes:** `DxvkAttachmentMask::unifyDepthStencilAccess()` is important for combined depth-stencil hazards.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_gpu_event.cpp`
- **Purpose:** Implements Vulkan event pooling and user-facing event status object.
- **Important symbols/config:** `DxvkGpuEventPool::allocEvent/freeEvent`, `DxvkEvent::assignGpuEvent/test`.
- **Dependencies:** Vulkan `VkEvent` APIs, `DxvkDevice`, DXVK `Rc` refcounted objects and locks.
- **Integration role:** Lightweight GPU completion checks for command-level synchronization without full fence waits.
- **Risks:** `DxvkEvent::test()` transitions status and releases GPU event on signal; callers must treat status as consumable state; non-success event status maps to `Invalid`.
- **Study notes:** Pool always resets recycled events on allocation, so assignment path can assume clean unsignaled GPU event.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_gpu_event.h`
- **Purpose:** Declares pooled GPU-event handle, high-level event wrapper, and thread-safe pool.
- **Important symbols/config:** `DxvkGpuEventStatus`, manual atomic refcount in `DxvkGpuEvent` and `DxvkEvent`, friend relationships with pool/context.
- **Dependencies:** Vulkan `VkEvent`, DXVK synchronization primitives.
- **Integration role:** Shared async completion primitive used by context/command logic.
- **Risks:** Correctness depends on disciplined refcount usage and pool ownership invariants.
- **Study notes:** `DxvkEvent` is not copyable/shared_ptr-based; lifetime is custom intrusive refcount.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_gpu_query.cpp`
- **Purpose:** Implements query handles, virtual-query aggregation, per-type query allocators/pool, and active-query manager for command recording.
- **Important symbols/config:** `DxvkQuery::getData/begin/end`, `accumulateQueryData*`, `DxvkGpuQueryAllocator::createQueryPool`, `DxvkGpuQueryManager::restartQueries`.
- **Dependencies:** Vulkan query APIs, `DxvkCommandList`, `DxvkDevice`, custom `small_vector`.
- **Integration role:** Bridges app-level query lifetimes to many underlying Vulkan query slots, including overlap/restart behavior across command list boundaries.
- **Risks:** Allocator error path after `vkCreateQueryPool` failure should be checked (caller expects a non-null free list); unknown query types collapse to default index/bit path in helpers; manager assumes controlled call order/thread context.
- **Study notes:** Key design is “virtual query = list of GPU queries”; results are accumulated and completed queries are recycled aggressively.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_gpu_query.h`
- **Purpose:** Declares query data unions/types and classes for allocation, pooling, virtual aggregation, and runtime management.
- **Important symbols/config:** `DxvkGpuQueryStatus`, `DxvkQueryData` union, `DxvkGpuQueryAllocator`, `DxvkGpuQueryManager::MaxQueryTypes`.
- **Dependencies:** Vulkan query enums/flags, DXVK containers and sync types.
- **Integration role:** API contract for query creation and command-path enable/disable/write-timestamp orchestration.
- **Risks:** `DxvkQueryData` is raw union; consumers must branch strictly by query type to avoid misinterpretation.
- **Study notes:** Indexed transform-feedback queries reserve multiple manager slots (`2u + index` mapping).

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_graphics.cpp`
- **Purpose:** Core graphics pipeline compilation/runtime logic, including state decomposition/hashing, GPL library paths, monolithic optimized pipeline creation, validation, and logging.
- **Important symbols/config:** topology helpers (`determine*Topology`), state structs `eq/hash`, `DxvkGraphicsPipeline::{getPipelineHandle,compilePipeline,canCreateBasePipeline,create*Pipeline}`, specialization constants and shader linkage generation.
- **Dependencies:** `DxvkDevice`, `DxvkPipelineManager/Workers`, shader metadata/linkage, format helpers, Vulkan graphics pipeline APIs including GPL and dynamic state extensions.
- **Integration role:** Main bridge from DXVK pipeline state vector to concrete Vulkan pipeline handles (base GPL or fast monolithic), with caching and async compilation.
- **Risks:** Large feature-gating matrix in `canCreateBasePipeline` and validation logic is regression-prone; heavy reliance on extension support consistency; cache keys must stay aligned with all behaviorally relevant state fields.
- **Study notes:** Read in this order: state struct constructors -> `canCreateBasePipeline` criteria -> `createBasePipeline` vs `createOptimizedPipeline` -> lifetime management (`acquire/release`).

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_graphics.h`
- **Purpose:** Declarations for graphics pipeline state shards, cache keys, pipeline instance handles, and `DxvkGraphicsPipeline` class API.
- **Important symbols/config:** `DxvkGraphicsPipelineFlag`, `DxvkGraphicsPipeline*State` structs, `DxvkGraphicsPipelineFastInstanceKey`, `DxvkGraphicsPipelineInstance`, `DxvkGraphicsPipelineHandle`.
- **Dependencies:** graphics state, shader/pipeline layout types, renderpass/format helpers, DXVK hash/variant table infra.
- **Integration role:** Defines the structural decomposition used for pipeline cacheing and selective recompilation in `.cpp`.
- **Risks:** Any new pipeline-affecting state must be added consistently to ctor/`eq`/`hash` in the corresponding state structs and keys.
- **Study notes:** `FastInstanceKey` composition is the canonical “what defines an optimized pipeline variant” checklist.

