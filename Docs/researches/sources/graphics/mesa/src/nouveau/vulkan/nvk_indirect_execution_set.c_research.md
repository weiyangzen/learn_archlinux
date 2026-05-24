# Research: sources/graphics/mesa/src/nouveau/vulkan/nvk_indirect_execution_set.c

Source group: `group-021706-1ef3d4b1777b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_image.c`
- **Purpose:** Core NVK image implementation: format feature queries, image creation/destruction, memory requirements, sparse requirements, subresource layout, and memory binding paths.
- **Important symbols/config:** `nvk_get_image_format_features`, `nvk_GetPhysicalDeviceImageFormatProperties2`, `nvk_image_init`, `nvk_image_can_compress`, `nvk_get_image_memory_requirements`, sparse bind helpers (`nvk_queue_image_bind`, `nvk_queue_image_opaque_bind`). Heavy policy gating by GPU class (`MAXWELL_*`, `TURING_A`, `BLACKWELL_A`), tiling (`LINEAR/OPTIMAL/DRM_MOD`), and usage flags.
- **Dependencies:** Vulkan helper layers (`vk_*`), NIL image layout library (`nil_*`), NVKMD memory/VA APIs (`nvkmd_*`), format mapping (`nvk_format_to_pipe_format`), Android ANB helpers, WSI swapchain image hooks.
- **Integration role:** This is the authoritative image backend for the driver; many public Vulkan entrypoints here define what image combinations are accepted and how they map to low-level memory/layout.
- **Risks:** Many behavior branches are extension/arch-specific; regressions can appear in edge combinations (YCbCr + video + disjoint + DRM modifiers + sparse). Compression logic depends on dedicated-allocation heuristics and bind-time conditions. Sparse opaque/miptail remapping uses nontrivial offset translation that is easy to break.
- **Study notes:** Read in flow order: feature query -> format properties validation -> `nvk_image_init` layout construction -> memory requirements -> bind paths. Pay special attention to comments documenting spec VUID-driven restrictions and video/YCbCr caveats.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_image.h`
- **Purpose:** Image data structures and inline helpers shared across image code.
- **Important symbols/config:** `NVK_MIP_TAIL_START_OFFSET` (virtualized sparse miptail offset), `struct nvk_image`, `struct nvk_image_plane`, `nvk_image_aspects_to_plane`, `nvk_image_memory_aspects_to_plane`.
- **Dependencies:** `vk_image` base object model, NIL image structs, NVK memory objects.
- **Integration role:** Defines core invariants used by creation, requirements, view setup, and sparse bind code.
- **Risks:** Aspect-to-plane helpers rely on strict assertions; misuse with unexpected aspect masks can hard-fail in debug builds. Memory-plane handling currently assumes restricted modifier support.
- **Study notes:** Understand `disjoint`, `separate_zs`, and plane offset/alignment fields before reading bind and layout code.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_image_view.c`
- **Purpose:** Creates image-view descriptors and hardware view metadata for sampled/storage/image ops.
- **Important symbols/config:** `nvk_image_view_init`, per-plane mapping logic, helpers transforming image/view shape (`image_uncompressed_view`, `image_3d_view_as_2d_array`), descriptor-table insertion/removal, NVX handle/address entrypoints.
- **Dependencies:** `nvk_image`, `nvk_sampler`, descriptor table management, NIL view descriptor builders.
- **Integration role:** Bridges Vulkan `VkImageViewCreateInfo` to NVK descriptor-table indices consumed by shaders and command emission.
- **Risks:** Descriptor capture/restore paths depend on stable descriptor indices. Pre-Maxwell storage path diverges (`su_info`) and needs separate validation. Plane/aspect mapping for depth/stencil and YCbCr is subtle.
- **Study notes:** Track how `view->vk.usage` controls sampled vs storage descriptor creation; cleanup symmetry in `nvk_image_view_finish` is important.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_image_view.h`
- **Purpose:** Declares image-view object layout and capture payload format.
- **Important symbols/config:** `struct nvk_image_view`, per-plane descriptor indices, `struct nvk_image_view_capture` union used by opaque capture descriptor APIs.
- **Dependencies:** `vk_image_view`, NIL sample layout/surface info.
- **Integration role:** Shared contract between image-view creation and descriptor capture/replay entrypoints.
- **Risks:** Assumes small fixed plane count and specific capture packing; changes must stay ABI-compatible with corresponding `.c` logic.
- **Study notes:** Keep plane index semantics aligned with `nvk_image` plane mapping rules.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_indirect_execution_set.c`
- **Purpose:** Implements `VK_EXT` indirect execution set objects for pipeline/shader-driven indirect execution data blobs.
- **Important symbols/config:** `nvk_CreateIndirectExecutionSetEXT`, `nvk_UpdateIndirectExecutionSetPipelineEXT`, `nvk_UpdateIndirectExecutionSetShaderEXT`; stride calculators for CS/GFX; payload writers `nvk_ies_set_cs`, `nvk_ies_set_gfx_pipeline`, `nvk_ies_set_gfx_shader`.
- **Dependencies:** NVK shader metadata/push data, `nak` QMD helpers, pipeline stage helpers, NVKMD mapped memory + map-to-GPU sync.
- **Integration role:** Precomputes GPU-consumable records used by command execution paths for indirect pipeline/shader selection.
- **Risks:** Strong stage-type assertions; mixed/invalid stage sets can fail hard in debug. Correct stride/alignment is critical to avoid corrupted records.
- **Study notes:** Distinguish object modes: pipeline sets vs shader-object sets; CS uses QMD blobs, graphics uses packed push-dword arrays.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_indirect_execution_set.h`
- **Purpose:** Type declarations for indirect execution set payload formats and object state.
- **Important symbols/config:** `enum nvk_ies_type`, payload structs (`nvk_ies_cs_qmd`, `nvk_ies_gfx_shader`, `nvk_ies_gfx_pipeline`), max-dword query helpers.
- **Dependencies:** `nak` constants, Vulkan object base.
- **Integration role:** Defines memory layout contracts written in `.c` and consumed by execution code.
- **Risks:** Packed-struct assumptions enforced with `-Wpadded` + `static_assert`; accidental layout change is high impact.
- **Study notes:** Header size is intentionally minimal (4 bytes) for gfx payload headers; variable tail follows.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_instance.c`
- **Purpose:** Vulkan instance lifecycle and instance-level capability/config plumbing.
- **Important symbols/config:** `nvk_EnumerateInstanceVersion`, static `instance_extensions`, `nvk_CreateInstance`, debug env parsing (`NVK_DEBUG`), DRI option parsing (`nvk_dri_options`), build-id hashing into `driver_build_sha`.
- **Dependencies:** Vulkan instance framework, WSI instance entrypoints, Mesa util config/build-id helpers.
- **Integration role:** Entry root for driver initialization; wires physical-device creation callbacks and runtime options.
- **Risks:** Platform-guarded extension table correctness is critical. Build-id lookup failure aborts instance creation.
- **Study notes:** Runtime behavior is shaped by both env vars and DRI config; review both when debugging user reports.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_instance.h`
- **Purpose:** Instance object definition.
- **Important symbols/config:** `struct nvk_instance` fields for debug flags, DRI option caches, app-layer string, build SHA, vendor override.
- **Dependencies:** NVK debug enums, Vulkan instance base, xmlconfig.
- **Integration role:** Shared state container for instance-level policy and config lookup.
- **Risks:** Lifetime management of DRI caches/string must match destroy path.
- **Study notes:** Useful anchor when tracing config propagation into device/WSI behavior.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_mem_arena.c`
- **Purpose:** Growable GPU-memory arena allocator backend (optionally contiguous VA, optionally CPU-mapped).
- **Important symbols/config:** `nvk_mem_arena_init/finish`, `nvk_mem_arena_grow_locked`, `nvk_mem_arena_map`, `nvk_mem_arena_flush_map`, `nvk_mem_arena_copy_to_gpu`.
- **Dependencies:** NVKMD mem/VA alloc/bind, atomics, mutex utilities.
- **Integration role:** Provides reusable low-level memory growth primitive for higher-level allocators needing expanding pools.
- **Risks:** Concurrency correctness relies on lock discipline and atomic `mem_count` publish ordering. Flush currently syncs full chunks, which may over-flush.
- **Study notes:** Growth pattern is geometric via indexed chunk sizes; contiguous mode uses reserved VA + per-chunk binds.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_mem_arena.h`
- **Purpose:** Arena API and inline math for chunk sizing/indexing/mapping.
- **Important symbols/config:** size constants (`MIN/MAX_SIZE_LOG2`), `nvk_mem_arena_mem_size_B`, contiguous offset/index helpers, dirty-map protocol.
- **Dependencies:** NVK private types, atomics, mutex, NVKMD interfaces.
- **Integration role:** Defines the contract and invariants `.c` enforces.
- **Risks:** Offset/index math is assertion-heavy; callers must respect alignment/range guarantees for safe map usage.
- **Study notes:** `nvk_mem_arena_map()` guarantees are limited for large or unaligned ranges; `copy_to_gpu()` is the safe fallback path.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_mem_stream.c`
- **Purpose:** Streaming upload allocator for push/command data with chunk recycling and timeline-based reuse.
- **Important symbols/config:** `nvk_mem_stream_alloc`, `nvk_mem_stream_flush`, `nvk_mem_stream_push`, `nvk_mem_stream_sync`; chunk idle tracking via timeline sync values.
- **Dependencies:** NVKMD mapped GART memory, `vk_sync` timeline primitives, list utilities.
- **Integration role:** Provides transient CPU-write/GPU-read staging memory, minimizing allocation churn.
- **Risks:** Correctness depends on flush/sync sequencing before CPU reuse. `next_time_point` overflow abort path is explicit. Not obviously multi-thread synchronized.
- **Study notes:** Recycle list reuse is gated by observed timeline progress; flush syncs only chunks touched at current time point.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_mem_stream.h`
- **Purpose:** Public interface/state for memory stream allocator.
- **Important symbols/config:** `NVK_MEM_STREAM_MAX_ALLOC_SIZE` (64 KiB chunk), stream state fields (`sync`, time points, active chunk, recycle list), alloc/flush/push/sync API.
- **Dependencies:** NVK core + list utilities.
- **Integration role:** Contract used by command submission code for transient uploads.
- **Risks:** API docs require caller to ensure stream idle before finish; violating this risks use-after-free on GPU.
- **Study notes:** `nvk_mem_stream_push` is convenience path combining alloc+copy+exec+flush.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_mme.c`
- **Purpose:** MME microcode program registry, builder dispatch, and simulator-backed unit test harness.
- **Important symbols/config:** `mme_builders[]`, `mme_tests[]`, `nvk_build_mme`, `nvk_test_all_mmes`, simulator callbacks (`load/state/mthd`).
- **Dependencies:** `mme_builder`, `mme_sim`, per-program builder/test symbols.
- **Integration role:** Central glue tying many specialized MME routines into a uniform build/test path.
- **Risks:** Test result buffer is fixed-size (`results[32]`); relies on test definitions staying within bounds.
- **Study notes:** Test state deliberately reads back prior expected writes first, modeling state mutation effects during simulation.

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_mme.h`
- **Purpose:** Declares MME program IDs, scratch register map, helper macros/utilities for MME codegen, and test interfaces.
- **Important symbols/config:** `enum nvk_mme`, `enum nvk_mme_scratch`, `NVK_SET_MME_SCRATCH`, mask helpers (`nvk_mme_val_mask`, `nvk_mme_set_masked`), spill/unspill helpers.
- **Dependencies:** MME builder API, NVK private constants, `nak` enums.
- **Integration role:** Shared low-level vocabulary used by all MME builder implementations.
- **Risks:** Scratch index ordering is semantically important (compute limitations, Falcon-reserved slots); reorder can break firmware/hardware assumptions.
- **Study notes:** Comments document key hardware constraints (compute scratch register limits, non-shared scratch domains).

## FILE: `sources/graphics/mesa/src/nouveau/vulkan/nvk_nir_lower_descriptors.c`
- **Purpose:** NIR lowering pass set that rewrites Vulkan descriptor/sysval operations into NVK-specific root-table, cbuf, bindless, and address-based forms.
- **Important symbols/config:** `lower_descriptors_ctx` feature flags, `build_cbuf_map`, `ubo_deref_to_cbuf`, descriptor load helpers, EDB buffer-view lowering, SSBO fallback lowering, top-level `nvk_nir_lower_descriptors` 4-pass pipeline.
- **Dependencies:** NIR IR/builder APIs, NVK descriptor set layout metadata, shader/cbuf map types, hardware feature predicates (`nvk_use_bindless_cbuf*`, `nvk_use_edb_buffer_views`).
- **Integration role:** Critical compiler stage bridging API-level descriptor semantics to hardware-ready accesses; affects correctness and performance of most shaders.
- **Risks:** Many architecture/robustness-dependent branches; incorrect lowering can silently misaddress resources. Some paths assume prior canonicalization and use `UNREACHABLE` on unexpected IR forms.
- **Study notes:** Study by pass order: cbuf-use analysis -> UBO-to-cbuf lowering -> main descriptor lowering -> SSBO variable-pointer-safe cleanup. EDB buffer-view handling is a specialized, high-complexity subpath.

