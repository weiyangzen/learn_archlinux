# Research: sources/graphics/mesa/src/gallium/drivers/iris/iris_border_color.c

Source group: `group-021048-7244f7c08791`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/iris/driinfo_iris.h`
- **Purpose:** Declares Iris-specific DRI config options exposed to users/debug tooling, grouped by `DEBUG`, `PERFORMANCE`, and `QUALITY`.
- **Important symbols/config:** Debug toggles like `sync_compile`, throttling/cache controls, Intel workaround toggles (`WA_14018912822`, `WA_14024015672_MSAA`), threaded-context disable, and sampler routing. Performance knobs include `ADAPTIVE_SYNC`, prefetch forcing, TBIMR/VF/TE distribution, BO reuse, and `generated_indirect_threshold`.
- **Dependencies:** DRI config macro system (`DRI_CONF_*`, `DRI_CONFIG_*`) defined elsewhere in Mesa.
- **Integration role:** Runtime behavior policy surface for Iris; values are consumed by screen/context initialization paths (e.g., `screen->driconf` usage in other files).
- **Risks:** Debug/workaround flags can hide bugs, hurt perf, or alter synchronization behavior; some options are hardware/workaround specific.
- **Study notes:** Map each option to its consumption site to understand real effect and default safety assumptions.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_batch.c`
- **Purpose:** Core batchbuffer lifecycle and submission logic (record commands, track BOs/fences/syncobjs, submit to i915/Xe, recover on failure).
- **Important symbols/config:** `iris_init_batches`, `iris_use_pinned_bo`, `flush_for_cross_batch_dependencies`, `_iris_batch_flush`, `iris_batch_update_syncobjs`, batch decode helpers, context-ban detection (`iris_batch_is_banned`), noop mode (`iris_batch_prepare_noop`).
- **Dependencies:** `iris_bufmgr`, `iris_context`, `iris_fence`/`iris_syncobj`, per-KMD backends (`i915/xe`), `u_trace`, Intel batch decode/trace infra, DRM syncobj ioctls.
- **Integration role:** Central synchronization boundary between higher-level rendering/blorp code and kernel submission; all GPU work correctness depends on BO validation and fence dependency handling here.
- **Risks:** Subtle cross-batch read/write hazard bugs, syncobj dependency drift, error-recovery path signaling failed syncobjs (explicitly “dubious”) possibly weakening correctness after faults, backend divergence i915 vs Xe.
- **Study notes:** Trace `iris_use_pinned_bo` → `flush_for_cross_batch_dependencies` → submission; then inspect reset/ban path and how `next_seqno` and sync regions interact with cache barriers.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_batch.h`
- **Purpose:** Batch data model and inline command emission/sync helpers.
- **Important symbols/config:** `struct iris_batch` (BO list, bitset writes, syncobjs/fences, coherency matrices, tracing, per-KMD IDs), sizing constants (`MAX_BATCH_SIZE`, `BATCH_SZ`, `BATCH_RESERVED`), inline APIs (`iris_get_command_space`, `iris_batch_sync_boundary`, coherency markers).
- **Dependencies:** Mesa utility containers, Intel decoder/ds tracing, Iris fence/syncobj/bufmgr domain model.
- **Integration role:** Contract used by draw/compute/blorp/clear/blit code to emit commands safely while preserving sync/coherency state.
- **Risks:** Incorrect use of sync-region depth or coherency marker helpers can silently cause stale-cache reads or unnecessary flushes.
- **Study notes:** Understand `coherent_seqnos`/`l3_coherent_seqnos` semantics first; many barrier decisions rely on these invariants.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_binder.c`
- **Purpose:** Manages binding-table storage (“binder” BO) and allocation of per-stage binding table offsets.
- **Important symbols/config:** `binder_realloc`, `iris_binder_reserve`, `iris_binder_reserve_3d`, `iris_binder_reserve_compute`, generation-dependent alignment/size policy in `iris_init_binder`.
- **Dependencies:** `iris_context`, `iris_bufmgr`, shader metadata (`bt.size_bytes`), dirty-bit system (`IRIS_DIRTY_*`, `IRIS_STAGE_DIRTY_*`).
- **Integration role:** Supplies binding table memory required before emitting 3D/compute state packets; reallocation forces rebind/dirty re-emit behavior.
- **Risks:** 16-bit pointer-window constraints and base-address coupling; realloc invalidates old tables and can trigger broad state dirtiness.
- **Study notes:** Follow how `bt_offset[]` is consumed in state upload; confirm per-gen pointer encoding constraints (`15:5`, `18:8`, `20:5`) against hardware docs.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_binder.h`
- **Purpose:** Public binder structure/API declarations.
- **Important symbols/config:** `struct iris_binder` fields (`alignment`, `size`, `insert_point`, `bt_offset[]`), reserve/init/destroy entry points.
- **Dependencies:** Shader stage enum (`MESA_SHADER_STAGES`) and Iris context/BO types.
- **Integration role:** Shared state container used by render/compute state programming and BLORP binding-table allocation flows.
- **Risks:** `bt_offset` uses zero as invalid sentinel; callers must treat `0` carefully.
- **Study notes:** Cross-read with `iris_blorp.c::blorp_alloc_binding_table` and state upload code for full lifecycle.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_blit.c`
- **Purpose:** Implements blit/copy hooks (`pipe->blit`, `pipe->resource_copy_region`) using BLORP and optional hardware blitter path.
- **Important symbols/config:** Coordinate/mirror/scissor helpers (`apply_mirror`, `apply_blit_scissor`), `tex_cache_flush_hack`, `iris_blorp_surf_for_resource`, `try_hw_blitter_copy`, `copy_region_aux_usage`, `prepare_copy_region`.
- **Dependencies:** BLORP API, Iris resource aux-state helpers, cache-barrier helpers, pipe formats/scissor/blit structs.
- **Integration role:** Data-movement path between resources for rendering, resolves, PRIME blits, and raw copies; bridges format/aux compatibility to execution engine choice.
- **Risks:** Format reinterpretation cache hazard workaround correctness (`WaSamplerCacheFlushBetweenRedescribedSurfaceReads`), aux-usage misselection, depth/stencil aspect handling edge cases.
- **Study notes:** Compare render-batch vs blitter-batch flows; verify when barriers/flushes are emitted before and after copy/blit loops.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_blorp.c`
- **Purpose:** GenX Iris backend hooks for BLORP command emission/state allocation/execution.
- **Important symbols/config:** State streaming (`stream_state`), relocation/address pinning (`combine_and_pin_address`), binding-table allocation, render vs blitter execution split (`iris_blorp_exec_render` / `iris_blorp_exec_blitter`), post-BLORP dirtying and seqno bumping.
- **Dependencies:** BLORP core, Iris batch/binder/resource/context, genxml generation hooks, compiler backend (brw/elk), hardware workarounds.
- **Integration role:** Converts BLORP generic ops into Iris batch commands with proper BO pinning, cache controls, and state invalidation tracking.
- **Risks:** Workaround-sensitive PIPE_CONTROL sequencing, state dirtiness over/under-invalidation after BLORP, generation-specific assumptions in pointer encoding and cache behavior.
- **Study notes:** Focus on `iris_blorp_exec_render` pre/post conditions and why large dirty masks are applied after BLORP.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_border_color.c`
- **Purpose:** Manages shared SAMPLER_BORDER_COLOR_STATE pool under Dynamic Base Address pointer limits.
- **Important symbols/config:** `IRIS_BORDER_COLOR_POOL_SIZE`, `BC_ALIGNMENT`, reserved black entry (`BC_BLACK`), hash-based dedup (`color_hash`, `color_equals`), thread-safe upload (`iris_upload_border_color`).
- **Dependencies:** Bufmgr BO allocation/mapping, Mesa hash table, mutex primitives.
- **Integration role:** Centralized border-color storage reused across contexts/resources to minimize limited pool consumption.
- **Risks:** Pool exhaustion falls back to black (functional degradation); correctness depends on stable hash-key storage and lock discipline.
- **Study notes:** Trace where returned offsets are written into sampler state; verify pool sizing assumptions for real workloads.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_bufmgr.c`
- **Purpose:** Full Iris buffer manager: BO allocation/reuse/import/export/mapping, VMA zoning, sync waits, slab allocator, cache buckets, global bufmgr lifetime.
- **Important symbols/config:** Memory-zone VMA layout (`vma_alloc`, `iris_memzone_for_address`), allocation paths (`alloc_bo_from_slabs`, cache, fresh), heap selection (`flags_to_heap`), BO lifecycle (`bo_free`, `bo_close`, cache/zombie cleanup), syncobj-based busy/wait logic, dmabuf/flink/export APIs, global VM init per KMD.
- **Dependencies:** DRM ioctls, KMD backend abstraction (`iris_kmd_backend`), util_vma/pb_slab/hash/list/dynarray, aux-map, border-color pool, device-info/PAT.
- **Integration role:** Foundational resource/memory/synchronization substrate for all Iris components; every BO path funnels through here.
- **Risks:** High complexity around concurrency and cross-process sharing; subtle bugs possible in BO reuse with stale aux/deps, external implicit sync import/export, and KMD-specific behavior differences.
- **Study notes:** Study in layers: (1) heap+zone policy, (2) allocation fast paths, (3) BO lifetime/cache/zombie, (4) sync semantics for external vs internal BOs.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_bufmgr.h`
- **Purpose:** Public types/constants/APIs for Iris BO and bufmgr subsystems.
- **Important symbols/config:** `enum iris_memory_zone` layout constants, cache domains (`enum iris_domain`), heap taxonomy (`enum iris_heap`), BO struct (`struct iris_bo`), allocation flags (`enum bo_alloc_flags`), core APIs (alloc/map/wait/import/export/sync-state).
- **Dependencies:** Mesa utility/threading types, Intel device info and PAT model, pipe format/types.
- **Integration role:** Defines correctness contracts used across driver modules: addressability constraints, cache domain tracking, BO sharing and mapping behavior.
- **Risks:** Misusing flags/domains can break coherency or placement expectations; suballocated vs real BO distinction is critical for export and mmap logic.
- **Study notes:** Keep this header as reference while reading implementation files; many invariants are documented here more clearly than in call sites.

## `sources/graphics/mesa/src/gallium/drivers/iris/iris_clear.c`
- **Purpose:** Implements clear paths for color/depth/stencil (framebuffer clears, texture clears, RT/DS surface clears), including fast-clear decision and execution.
- **Important symbols/config:** Fast-clear predicates (`can_fast_clear_color`, `can_fast_clear_depth`), fast-clear implementations (`fast_clear_color`, `fast_clear_depth`), generic clear paths (`clear_color`, `clear_depth_stencil`), API hooks (`iris_clear`, `iris_clear_texture`, etc.).
- **Dependencies:** BLORP, Iris resource aux-state/prepare/finish helpers, batch/barrier/sync helpers, format pack/unpack utilities, device workaround checks.
- **Integration role:** Performance-critical clear path coordinating aux compression metadata, clear colors, and required PIPE_CONTROL synchronization across generations.
- **Risks:** Hardware-workaround-heavy logic is fragile; incorrect aux-state transitions or missing pre/post flushes can cause corruption, especially with conditional rendering and mixed level/layer clear colors.
- **Study notes:** Build a decision table for when fast clear is allowed/denied by format/tiling/gen/workaround; then trace aux-state transitions after each clear path.

