# Research: sources/gaming/dxvk/src/dxvk/dxvk_meta_mipgen.cpp

Source group: `group-017815-2f6bee5fd0d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_memory.cpp`
- **Purpose:** Core DXVK Vulkan memory manager implementation: suballocation, dedicated allocation, resource/view ownership, caching, defrag/eviction, sparse support, and memory stats/budget handling.
- **Important symbols/config:**
  - `DxvkMemoryAllocator` major flows: `allocateMemory`, `allocateDedicatedMemory`, `createBufferResource`, `createImageResource`, `performTimedTasksLocked`.
  - Cache stack: `DxvkLocalAllocationCache` (thread-local-ish) + `DxvkSharedAllocationCache` (cross-thread pools/lists).
  - Movement/pressure logic: `pickDefragChunk`, `moveDefragChunk`, `evictResources`, `enableDefrag`.
  - Descriptor/view backends in `DxvkResourceBufferViewMap` and `DxvkResourceImageViewMap`: legacy Vulkan views vs `VK_EXT_descriptor_buffer` vs descriptor heap path (`vkWriteResourceDescriptorsEXT`).
  - Flags and heuristics: `NoFallback`, `NoAllocation`, `NoDedicated`, `NoDeviceMemory`, plus memory budget reservation and chunk growth/shrink behavior.
- **Dependencies:** `DxvkDevice`, Vulkan core + EXT/KHR descriptor/memory-budget APIs, bit utilities, sparse page table (`DxvkSparsePageTable`), D3DKMT on Windows for shared-handle/KMT interop.
- **Integration role:** Sits underneath almost all resource creation; feeds relocation requests to paged-resource logic via `m_relocations`, updates adapter memory stats, and provides descriptor objects used by command submission paths.
- **Risks:**
  - High lock complexity (`m_mutex`, `m_resourceMutex`, cache mutexes) plus periodic worker tasks can cause subtle contention/order issues.
  - Budget/eviction heuristics are driver- and workload-sensitive; wrong thresholds can cause stutter or thrash.
  - Descriptor path divergence (legacy/descriptor-buffer/heap) multiplies compatibility surface.
  - Windows external-handle path has many failure branches; cleanup correctness is critical.
- **Study notes:** Trace one end-to-end path first (e.g., `createBufferResource` with cache hit/miss), then timed maintenance (`performTimedTasksLocked`), then relocation lifecycle (`registerResource` → `m_relocations.poll`).

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_memory.h`
- **Purpose:** Public/private allocator contracts and data layout for DXVK memory management.
- **Important symbols/config:**
  - Core structs: `DxvkDeviceMemory`, `DxvkMemoryChunk`, `DxvkMemoryPool`, `DxvkMemoryHeap`, `DxvkMemoryType`.
  - Resource wrapper: `DxvkResourceAllocation` (refcounted, owns memory/buffer/image/views/sparse table, move/cache flags).
  - Caches: `DxvkLocalAllocationCache`, `DxvkSharedAllocationCache`.
  - Relocation queue: `DxvkRelocationList` with deterministic ordering by memory/offset.
  - Allocator constants: chunk sizes, global buffer alignment, descriptor usage bits, min allocations per heap.
- **Dependencies:** Vulkan types/flags, internal page/pool allocators, hash/equality infra, timing utilities, Windows handle types for shared interop.
- **Integration role:** Defines the interfaces consumed by resource/image/buffer codepaths and by worker/timed maintenance loops.
- **Risks:**
  - Many lifetime/ownership flags in one object (`DxvkResourceAllocation`) make invariant drift easy.
  - Cache APIs rely on power-of-two assumptions and size bucketing; misuse can fragment or misroute allocations.
- **Study notes:** Keep a map of which fields are valid for suballocated vs dedicated vs imported vs sparse allocations.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_meta_blit.cpp`
- **Purpose:** Builds and caches “meta blit” graphics pipelines (runtime SPIR-V generation) for nontrivial blits/resolves, especially multisample cases.
- **Important symbols/config:**
  - `DxvkMetaBlitObjects::getPipeline` cache by `DxvkMetaBlit::Key`.
  - Shader generators: `createVs`, `createPsSimple`, `createPsResolve`, `createPsSampleMs`.
  - Push constants (`DxvkMetaBlit::Args`) loaded via `loadBlitPushArgs`.
  - MS sampling map (`SampleProperties`) in `createPsSampleMs` for sample-position-aware filtering.
- **Dependencies:** `DxvkBuiltInShader` IR builder stack, format metadata (`lookupFormatInfo`), pipeline creation APIs on `DxvkDevice`.
- **Integration role:** Fallback/specialized blit path used when fixed-function copies/blits are insufficient.
- **Risks:**
  - Complex generated control flow in `createPsSampleMs` and format-dependent behavior increases shader correctness risk.
  - Multisample resolve/filter behavior is subtle; off-by-one/sample-map bugs can produce visual artifacts.
- **Study notes:** Compare `createPsResolve` (average resolve) vs `createPsSampleMs` (filtering interpretation of MS data); they solve different semantics.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_meta_blit.h`
- **Purpose:** Declares meta blit pipeline keys, push-constant layout, resolve modes, and object cache interface.
- **Important symbols/config:**
  - `DxvkMetaBlitResolveMode`: `FilterNearest`, `FilterLinear`, `ResolveAverage`.
  - `DxvkMetaBlit::Key` dimensions: source view type, destination format/sample count, source sample count, resolve mode.
  - `DxvkMetaBlitObjects` pipeline cache keyed by `DxvkMetaBlit::Key`.
- **Dependencies:** hash/equality helpers, image/pipeline abstractions, SPIR-V buffer types.
- **Integration role:** Contract used by command/meta-op paths to request the correct blit variant.
- **Risks:** Key completeness is critical; any omitted dimension would cause wrong pipeline reuse.
- **Study notes:** Cross-check that every shader branch condition in `.cpp` is represented in `Key` fields.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_meta_clear.cpp`
- **Purpose:** Builds/caches compute pipelines to clear storage images or texel buffers.
- **Important symbols/config:**
  - `determineWorkgroupSize` selects 1D/2D/3D group shapes from `VkImageViewType`.
  - `createShader` emits typed UAV writes with bounds checks and format-aware value packing.
  - Buffer clear mode is encoded by `viewType == VK_IMAGE_VIEW_TYPE_MAX_ENUM`.
- **Dependencies:** Built-in shader IR helper, pipeline layout creation, Vulkan descriptor typing.
- **Integration role:** GPU-side clear path for resources that need shader-based clearing instead of transfer/render-pass clear ops.
- **Risks:**
  - Special sentinel use of `VK_IMAGE_VIEW_TYPE_MAX_ENUM` for buffer mode is compact but easy to misuse.
  - Workgroup shape heuristics may be suboptimal on some architectures.
- **Study notes:** Validate callsites always pass correct `Key.viewType` sentinel for buffer clears.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_meta_clear.h`
- **Purpose:** API/types for meta clear pipelines.
- **Important symbols/config:**
  - `DxvkMetaClear::Args` (`clearValue`, `offset`, `extent`).
  - `DxvkMetaClear::Key` (`viewType`, `format`) with `MAX_ENUM` sentinel for buffer path.
  - `DxvkMetaClearObjects` pipeline cache and shader/pipeline creation methods.
- **Dependencies:** format/pipeline includes, hash helpers.
- **Integration role:** Lightweight interface for render/transfer subsystems to retrieve clear pipelines.
- **Risks:** Minimal key dimensions may require careful caller-side constraints (e.g., assumptions around aspect/component handling).
- **Study notes:** Pair with `.cpp` to understand descriptor type selection from key.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_meta_copy.cpp`
- **Purpose:** Runtime generation and caching of multiple shader-based copy pipelines: image↔image, buffer→image, image→buffer, input attachment→image, and packed buffer-image copies.
- **Important symbols/config:**
  - Unified cache API overloads: `getPipeline(...)` for each copy struct key type.
  - Push-arg loaders per pipeline family and shared helpers (`flattenBufferImageCoord`, `exportCopyToImagePs`, `createCopyToImageVs`).
  - Extensive format-specialized packing/unpacking for depth/stencil and packed color formats.
  - `createCopyToImagePipeline` configures depth/stencil state and optional dynamic stencil write mask for bitwise stencil paths.
- **Dependencies:** built-in shader IR, format database (`lookupFormatInfo`), device pipeline/layout creation.
- **Integration role:** Compatibility/optimization path when native Vulkan copy paths are unavailable, incorrect, or inefficient for specific format/aspect/sample combinations.
- **Risks:**
  - Large format switch blocks are brittle; adding formats requires bidirectional pack/unpack consistency.
  - Depth/stencil bitwise behavior is subtle and easy to regress.
  - Multiple pipeline families and descriptor layouts increase binding mismatch risk.
- **Study notes:** Study format handling in pairs (`createPsCopyBufferToImage` vs `createCsCopyImageToBuffer`) to ensure reversible conversions.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_meta_copy.h`
- **Purpose:** Declares all meta copy pipeline key/arg structs and object cache interface.
- **Important symbols/config:**
  - Pipeline families: `DxvkMetaImageCopy`, `DxvkMetaInputAttachmentImageCopy`, `DxvkMetaBufferToImageCopy`, `DxvkMetaImageToBufferCopy`, `DxvkMetaPackedBufferImageCopy`.
  - Each `Key` captures variant dimensions (view type, formats, aspects, samples, stencil mode, attachment formats).
  - Utility return type `DxvkMetaCopyFormats` for depth/color cross-aspect mapping decisions.
- **Dependencies:** barrier/cmdlist/hash infra and SPIR-V types.
- **Integration role:** Typed dispatch surface for all shader-copy fallbacks in DXVK.
- **Risks:** Key structs are dense; missing or incorrect caller-populated fields can select wrong cached pipeline silently.
- **Study notes:** Build a matrix of which key fields affect VS generation, PS/CS generation, and pipeline fixed state.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_meta_mipgen.cpp`
- **Purpose:** Mipmap generation support: per-view pass view construction and compute pipeline creation/caching for supported formats.
- **Important symbols/config:**
  - `DxvkMetaMipGenViews` builds per-pass src/dst image views, with special handling for 3D images and compute-vs-graphics bind points.
  - `DxvkMetaMipGenObjects` caches format support decisions and per-format compute pipelines.
  - Compute shader specialization constants (`DxvkMetaMipGenSpecConstants`) carry format and dword width.
  - `queryFormatSupport` gates by perf hint, fixed format allowlist, feature requirements, and format feature bits.
- **Dependencies:** `DxvkImageView`/image view creation, format info lookup, device features/perf hints, precompiled `dxvk_mipgen` shader blob.
- **Integration role:** Chooses and prepares compute mip-gen path where supported; otherwise higher-level code can fall back to other mipgen methods.
- **Risks:**
  - Strict allowlist means unsupported formats silently require fallback paths.
  - Feature gating (`shaderFloat16`, subgroup control flow) is essential; incorrect detection would cause runtime failures.
- **Study notes:** Trace how `bindPoint` changes destination view usage/layout (`COLOR_ATTACHMENT` vs `STORAGE_IMAGE`/`GENERAL`).

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_meta_mipgen.h`
- **Purpose:** Declares mipgen pass-view builder and compute mipgen pipeline cache interfaces/types.
- **Important symbols/config:**
  - `DxvkMetaMipGenViews` pass-wise source/destination view accessors and subresource-range helpers (`getTopSubresource`, `getAllTargetSubresources`, etc.).
  - Push/spec structs: `DxvkMetaMipGenPushConstants`, `DxvkMetaMipGenSpecConstants`.
  - `DxvkMetaMipGenObjects::MipCount = 6` defines per-step mip fanout for compute pipeline design.
- **Dependencies:** image view abstractions, small vector utility, meta blit header linkage.
- **Integration role:** Provides orchestration primitives for command code that performs multi-pass mip generation and barriers.
- **Risks:** Subresource helper correctness is crucial for synchronization; off-by-one in mip ranges would cause hazards.
- **Study notes:** Verify how `MipCount` in objects maps to descriptor layout capacity (`MipCount + MipCount` storage bindings) in implementation.

