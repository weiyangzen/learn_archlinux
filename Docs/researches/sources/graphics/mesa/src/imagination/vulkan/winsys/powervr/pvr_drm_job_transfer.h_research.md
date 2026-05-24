# Research: sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_transfer.h

Source group: `group-021453-5172ff549984`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm.c`
- **Purpose:** Core DRM-backed winsys bootstrap/teardown for PowerVR Vulkan: VM context lifecycle, heap discovery/setup, runtime/device query plumbing, and ops table wiring.
- **Important symbols/config:** `pvr_drm_winsys_create()`, `pvr_drm_winsys_destroy()`, `pvr_drm_setup_heaps()`, `pvr_drm_override_quirks()`, `pvr_drm_override_enhancements()`, `drm_winsys_ops`; heap IDs from `DRM_PVR_HEAP_*`; static area usages (`EOT/FENCE/VDM_SYNC/YUV_CSC`).
- **Dependencies:** Heavy use of DRM ioctls (`DRM_IOCTL_PVR_*`), Mesa helpers (`pvr_winsys_helper_*`, `util_vma_heap_*`, sparse array/rwlock), Vulkan alloc/log/error helpers, and `pvr_device_info` feature/quirk model.
- **Integration role:** This is the top-level adapter that binds all BO/VMA/job modules into `pvr_winsys_ops`, exposing one concrete backend (`pvr_drm_winsys_create`) to higher Vulkan driver layers.
- **Risks:** Heap loop assumes kernel heap ordering/count aligns with `DRM_PVR_HEAP_COUNT`; assert-based page-size constraints can hard-fail on unexpected kernels; cleanup paths ignore some ioctl failures by design; quirk “musthave” validation depends on exact kernel query semantics.
- **Study notes:** Trace init order: alloc winsys -> query GPU id/BVNC -> create VM context -> query heaps/static carveouts -> allocate/fill static memory; mirror with teardown and error labels.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm.h`
- **Purpose:** Private winsys state layout for DRM backend.
- **Important symbols/config:** `struct pvr_drm_winsys` fields (`bvnc`, `dmabuf_bo_lock`, `bo_map`, required/optional heaps, static carveout VMAs, `vm_context`), `to_pvr_drm_winsys()` helpers.
- **Dependencies:** `pvr_winsys.h`, Mesa rwlock/sparse-array utilities.
- **Integration role:** Shared internal contract used by all `.c` units to access backend-global resources.
- **Risks:** `bo_map` + locking discipline is correctness-critical for imported BO lifetime/refcount behavior.
- **Study notes:** Read this first to understand cross-file state ownership.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_bo.c`
- **Purpose:** BO/VMA management layer: create/import/export/map/unmap GEM BOs, heap virtual allocations, and VM map/unmap ioctls.
- **Important symbols/config:** `pvr_drm_winsys_buffer_create*`, `pvr_drm_buffer_release()`, `pvr_drm_winsys_vma_map/unmap()`, `pvr_drm_heap_alloc_carveout()`; flag translation `PVR_WINSYS_BO_FLAG_* -> DRM_PVR_BO_*`.
- **Dependencies:** DRM PRIME (`drmPrimeFDToHandle`, `drmPrimeHandleToFD`), GEM close, mmap offset ioctl, Mesa heap helpers and atomics, Valgrind annotations.
- **Integration role:** Provides all buffer and address-space ops referenced from `drm_winsys_ops`.
- **Risks:** Concurrency around self-imported dma-bufs is subtle (rwlock + atomic refcount + sparse-array slot reuse); `vma_unmap` logs ioctl failure but still clears local mapping/refcount; relies on lseek(fd) for imported size validity.
- **Study notes:** Verify BO lifecycle invariants: every map acquires extra BO ref; unmap/release symmetry; sparse-array slot zeroing-before-GEM-close avoids handle reuse races.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_bo.h`
- **Purpose:** BO/VMA structure and API declarations for DRM winsys.
- **Important symbols/config:** `struct pvr_drm_winsys_bo` (`ref_count`, `handle`, `flags`), `struct pvr_drm_winsys_vma`, converter macros.
- **Dependencies:** `pvr_drm.h`, `pvr_winsys.h`.
- **Integration role:** Public-to-winsys-internal interface boundary for memory ops used in core and job code.
- **Risks:** `ref_count` is plain `uint32_t` used atomically; implementation must consistently use atomic helpers.
- **Study notes:** Pair each prototype with implementation in `pvr_drm_bo.c` to understand ownership rules.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_common.h`
- **Purpose:** Shared tiny helper for mapping winsys context priorities to DRM/KMD priorities.
- **Important symbols/config:** `pvr_drm_from_winsys_priority()`, `UNREACHABLE()` default.
- **Dependencies:** UAPI enum `drm_pvr_ctx_priority`, winsys priority enum.
- **Integration role:** Used by compute/render/transfer context creation paths.
- **Risks:** Invalid enum reaching default is fatal.
- **Study notes:** Confirms explicit policy mapping: HIGH->HIGH, MEDIUM->NORMAL, LOW->LOW.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_compute.c`
- **Purpose:** Compute context creation/destruction and compute job submission.
- **Important symbols/config:** `pvr_drm_compute_ctx_static_state_init()` firmware stream packing; `pvr_drm_winsys_compute_submit()` builds one `DRM_PVR_JOB_TYPE_COMPUTE` job with optional wait/signal syncobj ops.
- **Dependencies:** DRM context/job ioctls, syncobj wrapper (`vk_sync_as_drm_syncobj`), device arch check (`ROGUE` only path).
- **Integration role:** Backs winsys `compute_ctx_*` and `compute_submit` ops.
- **Risks:** Static stream packing is architecture-specific and fixed-layout sensitive; timeline sync unsupported via asserts.
- **Study notes:** Cross-check field order against kernel firmware stream expectations when debugging compute startup failures.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_compute.h`
- **Purpose:** API declarations for compute context and submit operations.
- **Important symbols/config:** `pvr_drm_winsys_compute_ctx_create/destroy/submit`.
- **Dependencies:** Forward declarations of winsys/device/sync types.
- **Integration role:** Header used by core ops table wiring in `pvr_drm.c`.
- **Risks:** No additional policy; correctness lives in `.c`.
- **Study notes:** Minimal interface surface, good entrypoint map for compute call chain.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_null.c`
- **Purpose:** “Null job” sync composition path (no GPU work), implemented via syncobj transfers.
- **Important symbols/config:** `pvr_drm_winsys_null_job_submit()` fast path for single wait; temporary syncobj fan-in path for 0/N waits; uses transfer values for timeline-like composition.
- **Dependencies:** libdrm syncobj APIs (`drmSyncobjCreate/Transfer/Destroy`), vk sync wrappers.
- **Integration role:** Implements winsys `null_job_submit` op for dependency chaining without real command submission.
- **Risks:** Error handling relies on syncobj ops only; temporary syncobj cleanup required on partial failure; timeline semantics are implicit in transfer values.
- **Study notes:** Useful to study synchronization behavior independent of render/compute/transfer job payloads.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_null.h`
- **Purpose:** Declaration of null-job submit API.
- **Important symbols/config:** `pvr_drm_winsys_null_job_submit()`.
- **Dependencies:** `vk_sync_wait` / `vk_sync_signal`.
- **Integration role:** Called through winsys ops table as a synchronization utility.
- **Risks:** Interface accepts arrays/values; caller must pass coherent wait/signal data.
- **Study notes:** Read together with `vk_sync` abstractions to understand value propagation.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_render.c`
- **Purpose:** Render pipeline KMD integration: free-list management, HWRT dataset lifecycle, render context lifecycle, and multi-job render submission (geometry + PR + optional fragment).
- **Important symbols/config:** `pvr_drm_winsys_free_list_create/destroy`, `pvr_drm_render_target_dataset_create/destroy`, `pvr_drm_winsys_render_ctx_create/destroy`, `pvr_drm_winsys_render_submit`; geom/frag flag translators; internal `geom_to_pr_syncobj`.
- **Dependencies:** DRM ioctls for context/free-list/HWRT/job submit, syncobj APIs, device arch-specific static-state packing (`ROGUE`).
- **Integration role:** Most complex execution path; orchestrates tile-based render phases and inter-phase synchronization expected by PowerVR HW/KMD.
- **Risks:** Submission ordering/sync correctness is delicate (geom->PR->frag assumptions); fixed-size sync-op arrays assume max 2/1/3 ops; assert-only guards for non-timeline sync and struct sizing.
- **Study notes:** Follow `jobs_args` construction carefully; PR is encoded as fragment-type partial-render job and always sequenced after geometry.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_render.h`
- **Purpose:** Render-side API declarations (free lists, render ctx, RT dataset, submit).
- **Important symbols/config:** Prototypes matching render `.c` entry points.
- **Dependencies:** Forward-declared winsys/device/sync structs.
- **Integration role:** Interface consumed by core winsys ops setup.
- **Risks:** None intrinsic; signature stability matters for backend wiring.
- **Study notes:** Good checklist for all render-related backend capabilities.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_transfer.c`
- **Purpose:** Transfer-frag context lifecycle and transfer job submission.
- **Important symbols/config:** `pvr_drm_winsys_transfer_ctx_create/destroy/submit`, `pvr_winsys_transfer_flags_to_drm()`, single-command assert (`cmd_count == 1`).
- **Dependencies:** DRM create/destroy context + submit ioctls, syncobj wrappers, priority mapper.
- **Integration role:** Implements winsys transfer queue operations.
- **Risks:** Current path only supports one transfer command per submit; timeline sync disallowed by assert.
- **Study notes:** Compare with compute submit path; logic is nearly parallel except command source struct and flags.

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_job_transfer.h`
- **Purpose:** Transfer API declarations.
- **Important symbols/config:** `transfer_ctx_create/destroy`, `transfer_submit`.
- **Dependencies:** Forward declarations for winsys/device/sync types.
- **Integration role:** Hook target for `drm_winsys_ops.transfer_*`.
- **Risks:** Caller must respect single-command assumption enforced in implementation.
- **Study notes:** Minimal but completes queue-family coverage (compute/render/transfer/null).

## `sources/graphics/mesa/src/imagination/vulkan/winsys/powervr/pvr_drm_public.h`
- **Purpose:** Public entrypoint declaration for constructing DRM winsys backend.
- **Important symbols/config:** `pvr_drm_winsys_create(render_fd, display_fd, alloc, ws_out)`.
- **Dependencies:** Vulkan alloc callbacks and `pvr_winsys` abstraction.
- **Integration role:** External factory used by higher-level driver/platform glue to instantiate this backend.
- **Risks:** fd ownership/lifetime expectations are external; misuse here propagates across all backend operations.
- **Study notes:** This is the single public constructor; everything else in this group is internal plumbing behind it.

