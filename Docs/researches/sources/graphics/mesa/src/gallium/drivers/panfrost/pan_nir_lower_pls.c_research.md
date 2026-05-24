# Research: sources/graphics/mesa/src/gallium/drivers/panfrost/pan_nir_lower_pls.c

Source group: `group-021093-7ce64e566ce4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_csf.c`
- **Purpose**: CSF (Command Stream Frontend, `PAN_ARCH >= 10`) implementation for batch lifecycle, command stream emission, submission/sync, tiler OOM incremental rendering, draw/compute launch, and context init/teardown against Panthor DRM.
- **Important symbols/configuration**:
  - `TILER_OOM_CTX_REG` (`r76`) reserved for `pan_csf_tiler_oom_ctx`.
  - `csf_oom_handler_init()` builds exception handler CS to recover from tiler OOM by running incremental fragment passes.
  - `init_fragment_state()` + `cs_emit_fragment_state()` (`PAN_ARCH >= 14`) serialize/restore fragment SR state via `struct pan_fb_state`.
  - `GENX(csf_init_batch/submit_batch/cleanup_batch)`, `GENX(csf_init_context/cleanup_context)`, draw/compute launchers.
  - Submission uses VM timeline sync (`panthor_kmod_vm_sync_*`, sync ops), plus optional tracing/sync debug paths.
- **Dependencies**:
  - Panthor DRM UAPI (`drm-uapi/panthor_drm.h`), kmod helpers (`pan_kmod_ioctl`, VM sync APIs), libdrm syncobj APIs.
  - CS builder/genxml command helpers (`cs_builder`, `cs_*` ops).
  - Panfrost pools/BOs, framebuffer preload, batch/resource tracking.
- **Integration role**:
  - Backend selected by screen vtable for Valhall+ flow; pairs with `pan_job.c` generic batch logic and `pan_csf.h` state structs.
  - Bridges Gallium draw/dispatch to low-level CS packets and Panthor group/queue submission.
- **Risks/edge cases**:
  - OOM handler correctness depends on register conventions/offset layout (`FBD_OFFSET`, ctx struct packing).
  - Complex sync path (VM sync + per-BO sync + imported fences) is failure-prone under driver/kernel mismatches.
  - Reset handling relies on `GROUP_GET_STATE` semantics; older panthor versions degrade innocence detection.
  - Debug paths can abort on incomplete jobs (`PAN_DBG_SYNC`).
- **Study notes**:
  - Read with `pan_csf.h`, `pan_job.c`, and `pan_fb_preload.c` together.
  - Track arch forks (`>=14`, `>=12`, `<14`) first; then follow OOM context lifecycle (`emit_tiler_oom_context` → `csf_emit_fbds` alt FBDs → exception handler).

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_csf.h`
- **Purpose**: CSF-facing data model and API declarations shared across driver.
- **Important symbols/configuration**:
  - `enum pan_rendering_pass` for incremental rendering (`FIRST/MIDDLE/LAST`).
  - `struct pan_csf_tiler_oom_ctx`: counter, alt FBD pointers, bbox, tiler desc, register dump address.
  - `struct panfrost_csf_batch` and `struct panfrost_csf_context` hold per-batch/per-context CSF state.
  - `struct pan_fb_state` (`PAN_ARCH >= 14`, 64-byte aligned) maps fragment SR payload.
- **Dependencies**:
  - `pan_bo.h`, `pan_desc.h`, `pan_mempool.h`, shader enums, gen macros.
- **Integration role**:
  - Contract between `pan_job`/context code and `pan_csf.c`.
- **Risks/edge cases**:
  - Struct layout/packing is ABI-critical for CS loads/stores and exception handler offsets.
- **Study notes**:
  - Validate offset-sensitive users (`FIELD_OFFSET/FBD_OFFSET`) whenever editing members.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_device.c`
- **Purpose**: Device open/close and capability/bootstrap initialization.
- **Important symbols/configuration**:
  - `panfrost_open_device()`: create `pan_kmod_dev`, VM (`AUTO_VA|TRACK_ACTIVITY`), query GPU properties/features, init BO cache/maps, optional decode context, heap/sample-position BO setup.
  - `panfrost_supports_compressed_format()` checks bitmask.
  - `panfrost_close_device()` tears down in reverse order.
- **Dependencies**:
  - kmod abstraction (`pan_kmod_*`), property query helpers, BO subsystem, pandecode.
- **Integration role**:
  - Global hardware/runtime capability root used by all contexts/batches.
- **Risks/edge cases**:
  - Early exits on unknown model or allocation failures; cleanup paths must remain symmetric.
  - Split behavior for JM (`arch < 10` tiler heap BO allocated) vs CSF.
- **Study notes**:
  - Start here to understand per-device lifetime and feature flags used elsewhere.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_device.h`
- **Purpose**: Core device struct and inline helpers/constants.
- **Important symbols/configuration**:
  - VA bounds (`PAN_VA_USER_START/END`), BO cache bucket parameters, driver limits.
  - `struct panfrost_device`: kmod handles, GPU properties, caches, shared BOs (`tiler_heap`, `sample_positions`), locks (`submit_lock`, BO cache).
  - Inline helpers for fd/gpu id/kmod version, BO lookup, arch checks, timestamp conversion.
- **Dependencies**:
  - Gallium/util infra, renderonly, kmod headers, panfrost internal modules.
- **Integration role**:
  - Central state carried into context, batch, memory, and submission code.
- **Risks/edge cases**:
  - Concurrency-sensitive fields (`bo_map_lock`, `submit_lock`) must be respected by submit/resource code.
- **Study notes**:
  - Useful map for where global caches/resources live and why JM uses submit serialization.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_disk_cache.c`
- **Purpose**: Shader binary disk cache keying/store/retrieve/init.
- **Important symbols/configuration**:
  - Key = `nir_blake3 + panfrost_shader_key`.
  - Blob payload includes binary bytes + `info` + `sysvals`.
  - `panfrost_disk_cache_init()` seeds cache with renderer name, build-id timestamp, and debug flags.
  - Compiled only with `ENABLE_SHADER_CACHE`.
- **Dependencies**:
  - Mesa disk cache/blob/build-id, shader structs from pan context.
- **Integration role**:
  - Reduces shader compile cost by persisting backend binaries.
- **Risks/edge cases**:
  - Cache validity tied to build-id and debug flags; missing other compile-affecting state could cause stale reuse.
- **Study notes**:
  - Cross-check with shader compile key contents when debugging mismatches.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_fb_preload.c`
- **Purpose**: Framebuffer preload infrastructure (Z/S and color), including generated preload shaders and descriptor/job emission across Midgard/Bifrost/Valhall.
- **Important symbols/configuration**:
  - Dynamic NIR preload shader generation keyed by surface type/dim/samples (`pan_preload_shader_key`).
  - Resource-table mapping on Valhall (`PAN_BLIT_TABLE_*`).
  - `GENX(pan_preload_fb)` decides if preloads needed and emits pre-frame DCDs (`PAN_ARCH >= 6`) or tiler preload jobs (`<6`).
  - Cache layers: shader cache + RSD cache with mutex-protected hash tables.
- **Dependencies**:
  - NIR builder/compiler pipeline (`pan_preprocess_nir`, `pan_shader_compile`), descriptor emit helpers, texture/sampler emission, blend shader cache.
- **Integration role**:
  - Supports load ops/partial updates and incremental rendering correctness/perf before main draws.
- **Risks/edge cases**:
  - Many arch-specific behavioral workarounds (shader mode selection, AFBC swizzles, stencil format patching).
  - Incorrect preload flags can corrupt preserved contents or waste bandwidth.
- **Study notes**:
  - Follow data flow: `pan_preload_get_views/key` → shader lookup/compile → DCD/RSD emission.
  - Pay attention to comments documenting hardware quirks (v6/v7/v13 mode differences).

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_fb_preload.h`
- **Purpose**: Public API/state for preload cache and preload emission.
- **Important symbols/configuration**:
  - `struct pan_fb_preload_cache` with separate shader/RSD hash tables + locks + pools.
  - `GENX(pan_fb_preload_cache_init/cleanup)` and `GENX(pan_preload_fb)`.
- **Dependencies**:
  - `pan_desc`, `pan_pool`, format/util types.
- **Integration role**:
  - Shared by JM/CSF backends when preparing framebuffer pre/post behavior.
- **Risks/edge cases**:
  - Thread-safe cache usage relies on lock discipline in implementation.
- **Study notes**:
  - Header is small; main logic is entirely in `.c`.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_fence.c`
- **Purpose**: Gallium fence implementation over DRM syncobj/sync_file.
- **Important symbols/configuration**:
  - `panfrost_fence_reference/finish/get_fd/from_fd/create`.
  - Uses `drmSyncobjWait`, `ExportSyncFile`, `ImportSyncFile`, `FDToHandle`.
- **Dependencies**:
  - `pan_context/screen/device`, libdrm syncobj APIs, Gallium fence interfaces.
- **Integration role**:
  - External sync interop and CPU wait semantics for rendering completion.
- **Risks/edge cases**:
  - `panfrost_fence_reference` assumes non-null `old`/`fence` references from caller context.
  - Sync-file import/export failures propagate as NULL/false paths.
- **Study notes**:
  - Snapshot behavior in `panfrost_fence_create` is important: it captures current `ctx->syncobj` state via sync-file roundtrip.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_fence.h`
- **Purpose**: Fence handle type and function declarations.
- **Important symbols/configuration**:
  - `struct pipe_fence_handle { reference, syncobj, signaled }`.
- **Dependencies**:
  - Gallium `pipe/p_state.h`.
- **Integration role**:
  - Interface contract between context/screen and fence ops.
- **Risks/edge cases**:
  - Minimal wrapper; lifetime correctness depends on refcount API use.
- **Study notes**:
  - Pair with `.c` for semantics; header is straightforward.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_helpers.c`
- **Purpose**: Misc helpers for sysval dirty tracking, index buffer handling, vertex-buffer compaction, batch mask updates, and image access tracking.
- **Important symbols/configuration**:
  - `panfrost_analyze_sysvals()` computes `dirty_3d` and `dirty_shader`.
  - `panfrost_get_index_buffer[_bounded]()` handles user vs BO-backed indices and min/max cache.
  - `pan_assign_vertex_buffer()` compacts `(vbi, divisor)` pairs.
  - Batch mask helpers for blend/depth-stencil; `panfrost_track_image_access()` updates resource validity/access.
- **Dependencies**:
  - Context/resource/batch APIs, `u_vbuf` minmax helpers.
- **Integration role**:
  - Shared utility logic feeding state emission and hazard/resource tracking.
- **Risks/edge cases**:
  - Bad `index_bounds_valid` from clients can lead to GPU faults (explicitly noted).
- **Study notes**:
  - Good entry point for understanding state dirtiness and draw-input plumbing.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_jm.c`
- **Purpose**: JM backend (`PAN_ARCH < 10`) for job descriptor emission, submission, draw/compute launch, and context lifecycle.
- **Important symbols/configuration**:
  - `GENX(jm_init_batch/submit_batch/preload_fb/emit_fbds/emit_fragment_job/launch_* )`.
  - `jm_submit_jc()` composes `drm_panfrost_submit`, collects BO handles, handles in-sync/out-sync, optional decode/sync debug.
  - Tiler-heap serialization via `dev->submit_lock` to avoid cross-context corruption.
  - Extensive arch forks (`<=7`, `==9`, etc.) for job formats.
- **Dependencies**:
  - Panfrost DRM UAPI (`drm-uapi/panfrost_drm.h`), job chain helpers (`pan_jc`), framebuffer preload, shader/env emit helpers.
- **Integration role**:
  - Legacy backend parallel to CSF, wired via screen vtable in generic job path.
- **Risks/edge cases**:
  - Indirect draw unimplemented (`UNREACHABLE`).
  - Correct BO handle collection and syncobj handling are submission-critical.
- **Study notes**:
  - Compare with `pan_csf.c` to understand backend divergence while sharing higher-level batch model.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_jm.h`
- **Purpose**: JM state structs and backend API declarations.
- **Important symbols/configuration**:
  - `struct panfrost_jm_context { handle }`.
  - `struct panfrost_jm_batch` holds VTC job chain + single fragment job pointer.
- **Dependencies**:
  - `pan_jc.h`, gen macros.
- **Integration role**:
  - Compile-time JM-only interface (`PAN_ARCH < 10`) consumed by `pan_job` vtable path.
- **Risks/edge cases**:
  - Several no-op inline stubs (`cleanup_batch`, `prepare_tiler`) indicate behavior is backend-specific.
- **Study notes**:
  - Serves as mirror of `pan_csf.h` for older hardware path.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_job.c`
- **Purpose**: Backend-agnostic batch manager: creation/LRU reuse, resource hazard tracking, BO tracking, FB→`pan_fb_info` translation, and submission orchestration via backend vtable.
- **Important symbols/configuration**:
  - Batch slot/LRU logic (`seqnum`, `PAN_MAX_BATCHES`), active bitset iteration.
  - Read/write hazard handling with writer hash table + flushing (`panfrost_batch_update_access`).
  - BO tracking via dynamic array indexed by GEM handle.
  - `panfrost_batch_to_fb_info()` computes clear/preload/discard/damage-clamped extents.
  - `panfrost_batch_submit()` delegates to `screen->vtbl.submit_batch`.
- **Dependencies**:
  - Context/screen/device/resource/pool APIs, util framebuffer/format helpers.
- **Integration role**:
  - Central scheduler/hazard layer above JM/CSF backends.
- **Risks/edge cases**:
  - Incorrect resource hazard tracking causes ordering bugs or unnecessary flushes.
  - Damage/preload/discard interactions are correctness-sensitive for partial updates.
- **Study notes**:
  - Read this first to understand when backend hooks are called and why batch flushes happen.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_job.h`
- **Purpose**: Definition of `struct panfrost_batch` and batch-management API.
- **Important symbols/configuration**:
  - Batch captures framebuffer key, clear/draw/read/resolve masks, BO/pool ownership, descriptors, cached state pointers, draw/compute counts, and backend-specific union (`jm`/`csf`).
  - Inline `panfrost_has_fragment_job()`.
- **Dependencies**:
  - Pulls in CSF/JM headers, resource/pool/descriptors.
- **Integration role**:
  - Shared state contract for command emission and submission code.
- **Risks/edge cases**:
  - Large mutable struct; cross-module assumptions on fields can drift without strict discipline.
- **Study notes**:
  - Keep alongside `pan_job.c` and backend headers for field ownership mapping.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_mempool.c`
- **Purpose**: Grow-only allocation pools for transient GPU descriptors/data, with owned/unowned lifetime modes.
- **Important symbols/configuration**:
  - `panfrost_pool_init/cleanup/get_bo_handles`.
  - Internal allocator `panfrost_pool_alloc_aligned()` wired via `PAN_POOL_ALLOCATOR`.
  - Optional overflow-debug guard page path (`PAN_DBG_OVERFLOW`) and optional fault injection address substitution.
- **Dependencies**:
  - Device/BO subsystem, generic `pan_pool`, tracing.
- **Integration role**:
  - Core allocator used heavily by batches, CS builders, descriptor emission.
- **Risks/edge cases**:
  - Owned vs unowned semantics are easy to misuse (reference accounting differs).
  - Overflow/fault-injection debug modes intentionally alter allocation behavior.
- **Study notes**:
  - Understand this before touching descriptor allocation lifetimes.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_mempool.h`
- **Purpose**: Pool struct, mode semantics, and API declarations.
- **Important symbols/configuration**:
  - `struct panfrost_pool` (base pool + BO tracking/transient state + `owned` flag).
  - `panfrost_pool_take_ref()` for unowned mode retention.
- **Dependencies**:
  - `pan_bo.h`, `pan_pool.h`.
- **Integration role**:
  - Public contract for all transient allocation users.
- **Risks/edge cases**:
  - Unowned-mode consumers must explicitly retain/release backing BO refs.
- **Study notes**:
  - Header comments explain lifetime model clearly; follow them strictly.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_mod_conv_cso.c`
- **Purpose**: Builds/caches compute CSOs for modifier conversion paths: AFBC payload sizing/packing and MediaTek tiled detile.
- **Important symbols/configuration**:
  - NIR builders for:
    - `panfrost_create_afbc_size_shader()`
    - `panfrost_create_afbc_pack_shader()`
    - `panfrost_create_mtk_tiled_detile_shader()`
  - Shader cache keyed by `pan_mod_convert_shader_key` under mutex.
  - Public fetchers: `panfrost_get_afbc_pack_shaders()`, `panfrost_get_mtk_detile_shader()`.
- **Dependencies**:
  - NIR/pipe_nir, pan compiler, AFBC helpers, resource/context/screen state, DRM modifier helpers.
- **Integration role**:
  - Enables format/modifier emulation and AFBC repacking workflows through reusable compute shaders.
- **Risks/edge cases**:
  - Bitfield decoding/copy logic for AFBC headers is intricate; alignment assumptions are critical.
  - Modifier-conditional paths and debug tint logic can diverge behavior.
- **Study notes**:
  - Verify UBO layout structs in header against NIR load offsets when changing fields.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_mod_conv_cso.h`
- **Purpose**: Keys/data structs and API for modifier-conversion shader cache.
- **Important symbols/configuration**:
  - `pan_mod_convert_shader_key` union (`afbc` vs `mtk_tiled`) and cached CSO container.
  - UBO payload structs: `panfrost_afbc_size_info`, `panfrost_afbc_pack_info`, `panfrost_mtk_detile_info`.
  - Helpers/macros: `drm_is_mtk_tiled`, format support predicate, emulated modifier set.
- **Dependencies**:
  - util hash table, compiler headers, DRM fourcc.
- **Integration role**:
  - Shared ABI between shader builders and runtime dispatch setup.
- **Risks/edge cases**:
  - Packed struct layout must stay synchronized with shader-side UBO loads.
- **Study notes**:
  - Good checklist file for supported emulated modifiers/features.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_nir_lower_pls.c`
- **Purpose**: NIR lowering pass translating pixel-local-storage intrinsics to Pan tile load/store intrinsics.
- **Important symbols/configuration**:
  - `lower_pls_intr()` handles `nir_intrinsic_load_pixel_local` and `store_pixel_local`.
  - Computes byte offsets per `EXT_shader_pixel_local_storage` rules (`4 bytes per variable`, location-based packing).
  - Uses conversion descriptor from `screen->vtbl.get_conv_desc`.
- **Dependencies**:
  - NIR builder/intrinsics, pan context/screen vtable.
- **Integration role**:
  - Backend-specific shader lowering enabling PLS on supported paths.
- **Risks/edge cases**:
  - Assumes mega-sample mode constant (`pixel=128`) and precise io semantics mapping.
  - Wrong offset/conversion mapping breaks PLS data correctness.
- **Study notes**:
  - Keep spec comment and offset math aligned if extending PLS layout behavior.

