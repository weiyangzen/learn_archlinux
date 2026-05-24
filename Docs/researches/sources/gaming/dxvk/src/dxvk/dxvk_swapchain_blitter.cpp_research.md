# Research: sources/gaming/dxvk/src/dxvk/dxvk_swapchain_blitter.cpp

Source group: `group-017818-f52cca46b368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/dxvk/src/dxvk/dxvk_shader_spirv.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_shader_spirv.cpp)
- Purpose: Implements `DxvkSpirvShader` analysis and patching pipeline for precompiled SPIR-V, including metadata extraction, layout construction, and late patch passes before pipeline use.
- Important symbols/configuration: `gatherIdOffsets`, `gatherMetadata`, `patchResourceBindingsAndIoLocations`, `eliminateInput`, `emitOutputSwizzles`, `emitFlatShadingDeclarations`, `patchInputTopology`, `getShaderStage`.
- Dependencies: SPIR-V instruction walkers (`SpirvCodeBuffer`, `SpirvInstruction`), Vulkan shader/topology enums, DXVK shader linkage/binding structures, pipeline layout builder.
- Integration role: Bridge between shader module data and runtime pipeline compatibility needs (descriptor remap, FS dual-source rewrites, undefined input zeroing, topology compatibility, FS output swizzle/hardening).
- Risks: Heavy in-place SPIR-V mutation is fragile; many paths assume expected opcode/type patterns. `specConstantMask |= 1u << specId` implies 32-bit mask limit. `bindings`/`linkage` validity is caller-critical.
- Study notes: This file is central for “runtime shader patching” behavior; tracing `getCode()` is the best way to understand all dynamic shader transformations.

## [sources/gaming/dxvk/src/dxvk/dxvk_shader_spirv.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_shader_spirv.h)
- Purpose: Declares SPIR-V shader wrapper interface and per-module decoration/create-info structures.
- Important symbols/configuration: `DxvkSpirvShaderCreateInfo`, `DxvkSpirvDecorations`, `DxvkSpirvShader` private patch/analysis helpers, `m_decorations`, `m_idToOffset`, `m_metadata`.
- Dependencies: `dxvk_shader.h` base class and related shader binding/layout metadata types.
- Integration role: Defines contracts for code consumers that request patched SPIR-V and derived pipeline layout metadata.
- Risks: API exposes pointer-based inputs (`bindings`) and optional runtime remapping context; misuse can surface later in patch code.
- Study notes: Read together with the `.cpp`; header names map very directly to implementation phases.

## [sources/gaming/dxvk/src/dxvk/dxvk_signal.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_signal.cpp)
- Purpose: Minimal implementation of a signal fan-out helper.
- Important symbols/configuration: `DxvkSignalTracker::add`, `notify`, `reset`.
- Dependencies: `sync::Signal` and `Rc<>`.
- Integration role: Batches signal/value pairs and emits them together at synchronization points.
- Risks: No internal locking; caller must ensure thread-safe usage.
- Study notes: Straightforward utility; behavior is append-order notification.

## [sources/gaming/dxvk/src/dxvk/dxvk_signal.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_signal.h)
- Purpose: Declares signal tracker storage and API.
- Important symbols/configuration: `m_signals` as `vector<pair<Rc<sync::Signal>, uint64_t>>`.
- Dependencies: `dxvk_include.h` for common container/types.
- Integration role: Lightweight deferred signaling container used by queue/submission code.
- Risks: Unbounded growth unless `reset()` is called by owner lifecycle.
- Study notes: Semantics are deliberately simple; no dedup/coalescing.

## [sources/gaming/dxvk/src/dxvk/dxvk_sparse.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_sparse.cpp)
- Purpose: Implements sparse residency subsystem primitives: paged resource refs, sparse page allocator/table, and sparse bind submission synthesis.
- Important symbols/configuration: `DxvkPagedResource`, `DxvkResourceRef`, `DxvkSparseMapping`, `DxvkSparsePageAllocator::setCapacity`, `DxvkSparsePageTable` constructors, `DxvkSparseBindSubmission::submit/process*Binds`.
- Dependencies: Device/memory/buffer/image subsystems, Vulkan sparse binding API (`vkQueueBindSparse`), timeline semaphore submit info, logging.
- Integration role: Converts high-level page mappings into Vulkan sparse bind structures and tracks residency/use lifetimes across command lists.
- Risks: Correctness depends on ordering and disjoint-range assumptions (documented in header). Complex merge logic for image regions is easy to regress. Debug logging has a label/count inconsistency in image-bind logging path.
- Study notes: Follow flow: page table metadata generation -> mapping updates -> bind map accumulation -> merge -> `populateOutputArrays` -> `submit`.

## [sources/gaming/dxvk/src/dxvk/dxvk_sparse.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_sparse.h)
- Purpose: Declares all sparse memory data models and lifecycle classes.
- Important symbols/configuration: `SparseMemoryPageSize`, page info unions, bind key ordering structs, `DxvkPagedResource` residency/tracking API, `DxvkSparseBindSubmission` contract.
- Dependencies: `dxvk_access.h`, `dxvk_memory.h`, Vulkan sparse structures.
- Integration role: Defines stable interfaces across allocator/resource/queue code for sparse virtualization and residency control.
- Risks: `DxvkPagedResource` reference/use counter packs access classes via bit shifts; logic is compact and nontrivial to validate under concurrency.
- Study notes: The ordering operators in bind keys are essential for merge behavior in `.cpp`; they are not incidental.

## [sources/gaming/dxvk/src/dxvk/dxvk_staging.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_staging.cpp)
- Purpose: Implements a linear staging-buffer allocator for uploads.
- Important symbols/configuration: `alloc`, `reset`, `m_allocationCounter`, 256-byte alignment, fallback path for large allocations (`2 * alignedSize > m_size`).
- Dependencies: Device/buffer creation APIs and transfer/compute/fragment usage flags.
- Integration role: Provides transient host-visible upload memory with low overhead for common small/medium uploads.
- Risks: Recreates backing buffer when exhausted; frequent size mismatches can cause allocation churn.
- Study notes: The heuristic splits “suballocate in ring-like chunk” vs “standalone buffer per request.”

## [sources/gaming/dxvk/src/dxvk/dxvk_staging.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_staging.h)
- Purpose: Declares staging allocator and lightweight allocation statistics.
- Important symbols/configuration: `DxvkStagingBufferStats`, `getStatistics()`, private buffer/offset/counter fields.
- Dependencies: Buffer and device abstractions.
- Integration role: Shared utility for upload-heavy paths to throttle or inspect staging pressure.
- Risks: No explicit thread-safety primitives; expected single-owner usage.
- Study notes: Stats are monotonic total plus delta since last reset.

## [sources/gaming/dxvk/src/dxvk/dxvk_stats.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_stats.cpp)
- Purpose: Implements numeric operations over fixed stat counter arrays.
- Important symbols/configuration: `diff`, `merge`, `reset`.
- Dependencies: Array size tied to enum count in header.
- Integration role: Used for periodic HUD/telemetry snapshots and accumulation.
- Risks: No atomics/locking; concurrent mutation must be externally synchronized.
- Study notes: `diff` subtracts raw `uint64_t` values; negative logical deltas will wrap.

## [sources/gaming/dxvk/src/dxvk/dxvk_stats.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_stats.h)
- Purpose: Defines named performance/behavior counters and container API.
- Important symbols/configuration: `DxvkStatCounter` enum (draw/dispatch/pipeline/sync/descriptors), `DxvkStatCounters` accessor/mutator methods.
- Dependencies: Common include/types.
- Integration role: Canonical stat taxonomy used by profiling and HUD paths.
- Risks: Enum growth must stay in sync with array sizing via `NumCounters`.
- Study notes: Some counters are documented as boolean-like activity flags (`PipeTasksDone`, `PipeTasksTotal`) despite `uint64_t` storage.

## [sources/gaming/dxvk/src/dxvk/dxvk_swapchain_blitter.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_swapchain_blitter.cpp)
- Purpose: Implements present-time compositing pipeline: source blit/resolve, color-space conversion, optional gamma ramp, HUD, and software cursor.
- Important symbols/configuration: `present`, `performDraw`, `renderHudImage`, `uploadTexture`, `createBlitPipeline`, `createCursorPipeline`, pipeline caches keyed by swapchain/cursor keys.
- Dependencies: Built-in shader blobs (`dxvk_present_*`, `dxvk_cursor_*`), `DxvkCommandList`, image/buffer/sampler abstractions, HUD subsystem.
- Integration role: Final graphics step before present, including resource transitions and shader specialization based on color space/sample count/composition requirements.
- Risks: Single mutex around present/state updates can serialize callers; pipeline cache growth depends on key variability. Correct barrier/layout tracking is critical and subtle.
- Study notes: Read in three passes: state setup (`present`), draw-path specialization (`performDraw` + pipeline creation), and upload/composition helpers.

## [sources/gaming/dxvk/src/dxvk/dxvk_swapchain_blitter.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_swapchain_blitter.h)
- Purpose: Declares blitter external API plus pipeline keys and push/spec constant payloads.
- Important symbols/configuration: `DxvkSwapchainPipelineKey`, `DxvkCursorPipelineKey`, `SpecConstants`, `PushConstants`, cached pipeline maps.
- Dependencies: HUD, threading mutex, device/context/image/sampler classes.
- Integration role: Encodes all variability dimensions that define present pipeline permutations.
- Risks: Key expansion directly increases pipeline cache cardinality and compile pressure.
- Study notes: `hash()`/`eq()` are performance-critical; any added key field must be reflected in both.

## [sources/gaming/dxvk/src/dxvk/dxvk_unbound.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_unbound.cpp)
- Purpose: Lazily creates fallback “unbound” resources (dummy buffer and sampler).
- Important symbols/configuration: `bufferInfo`, `samplerInfo`, double-checked creation via atomics + mutex, `createBuffer`, `createSampler`.
- Dependencies: Device buffer/sampler factories, shader pipeline stage query.
- Integration role: Prevents undefined behavior when client API leaves descriptor slots unbound.
- Risks: Dummy buffer is large (`MaxUniformBufferSize`) and host-mapped zeroed; memory footprint is fixed once created.
- Study notes: Creation is one-time and cached; callsites pay almost nothing after first access.

## [sources/gaming/dxvk/src/dxvk/dxvk_unbound.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_unbound.h)
- Purpose: Declares unbound resource provider interface and state.
- Important symbols/configuration: `m_bufferCreated`, `m_samplerCreated`, `m_mutex`, cached `m_buffer`/`m_sampler`.
- Dependencies: buffer/image/sampler headers and `DxvkDevice`.
- Integration role: Shared fallback provider for descriptor binding code paths.
- Risks: Thread-safety relies on the explicit atomic/mutex pattern; future fields must preserve this init discipline.
- Study notes: API intentionally returns descriptors/slices, not owning wrappers, matching descriptor write needs.

## [sources/gaming/dxvk/src/dxvk/dxvk_util.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_util.cpp)
- Purpose: Implements miscellaneous Vulkan utility logic for mip math, image repacking, component mapping/swizzle, blend-factor remap, and sample location presets.
- Important symbols/configuration: `packImageData` overloads, `computeImageDataSize`, `remapComponentMask`, `invertComponentMapping`, `resolveSrcComponentMapping`, `setupSampleLocations`.
- Dependencies: `dxvk_format` metadata (`DxvkFormatInfo`) and Vulkan enums/structs.
- Integration role: Core helper layer reused by copy/clear/image/blit code across DXVK.
- Risks: Mapping inversion/resolution assumes valid swizzle semantics; unusual mappings can degrade to zero/identity defaults. Copy pitch logic has many branch combinations and is sensitive to format/plane assumptions.
- Study notes: The overload taking `DxvkFormatInfo` is the one to audit first for planar/multiaspect correctness.

## [sources/gaming/dxvk/src/dxvk/dxvk_util.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/dxvk_util.h)
- Purpose: Declares utility API plus many inline geometry/layout/component helpers.
- Important symbols/configuration: `DxvkDebugLabel`, `DxvkBuiltInShaderStage`, `DxvkBuiltInGraphicsState`, conversion helpers (`pipelineStages`, `shaderStages`), block/mip helpers, clear block encoding helpers.
- Dependencies: Vulkan core types, DXVK limits/include/format lookup.
- Integration role: Shared foundational API used by shader/pipeline/image paths and built-in pipeline construction.
- Risks: Inline helpers are widely depended upon; semantic changes can cause broad behavior shifts. Some helpers encode assumptions about format/layout coverage that must track Vulkan feature growth.
- Study notes: This header is a “utility surface area map”; grep callsites of specific helpers before modifying them.

## [sources/gaming/dxvk/src/dxvk/meson.build](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/dxvk/meson.build)
- Purpose: Build manifest for DXVK static library sources and built-in shader generation.
- Important symbols/configuration: `dxvk_shaders`, `dxvk_src`, platform-conditional source additions (`windows`), extra deps (`threads`, optional `dl` on linux), `static_library('dxvk', ...)`.
- Dependencies: `glsl_generator.process(...)`, linked libs (`util_lib`, `spirv_lib`, `wsi_lib`), deps (`dxbc_spirv_dep`, `vkcommon_dep`).
- Integration role: Single source of truth for compilation unit inclusion and built-in shader embedding.
- Risks: Source list drift or missing shader entry breaks feature linkage at build time; platform blocks can hide missing symbols until CI on that OS.
- Study notes: For repository-wide archaeology, this file is the canonical index of “what is part of dxvk core” in this subtree.

