# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_knl_drm_virtio.cc

Source group: `group-020958-886163194b7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_image.cc`

- **Purpose**: Core Turnip image/image-view implementation for Vulkan: format-plane handling, tiling/UBWC policy, layout generation, memory requirements, bind/unbind, sparse image mapping, Android/WSI paths, and image-view setup.
- **Important symbols/configuration**:
  - Plane/aspect helpers: `tu6_plane_count`, `tu6_plane_format`, `tu6_plane_index`, `tu_format_for_aspect`.
  - Layout policy: `tiling_possible`, `ubwc_possible`, `tu_image_init`, `tu_image_update_layout<CHIP>`.
  - View init: `tu_image_view_init` (YCbCr conversion, sample-weight QCOM extension, swizzle composition).
  - Vulkan entrypoints: `tu_CreateImage`, `tu_DestroyImage`, `tu_CreateImageView`, memory requirement/subresource-layout queries.
  - Sparse: `tu_bind_sparse_image` (64K sparse tile emulation on 4K macrotiles + bank-swizzle-aware mapping).
- **Dependencies**: Vulkan common helpers (`vk_*`), freedreno layout/format/LRZ modules (`fdl6_*`, `fd6_*`), kernel-facing helpers via `tu_sparse_vma_*` and `tu_submit_add_bind`, Android helpers, WSI common.
- **Integration role**: Sits between Vulkan object lifecycle and backend kernel abstractions; computes image memory geometry consumed by descriptor setup, render passes, sparse binding submission, and host transfer paths.
- **Risks / edge cases**:
  - Many hardware/format quirks (A630/A690/A702, D24/D32S8, R8G8 reinterpretation, mutable formats) can regress if feature bits drift.
  - UBWC enable/disable decisions are spread across multiple checks; behavior depends on usage, format-list, debug flags, modifiers.
  - Sparse bind swizzle math is correctness-critical; verify coalescing logic in `tu_bind_sparse_image` (uses `bo_offset` in continuity check) during audits.
- **Study notes**: Trace these flows first: `tu_CreateImage -> tu_image_init -> tu_image_update_layout`, then `tu_image_bind`, then sparse path (`tu_BindImageMemory2` + queue sparse binds). Keep a matrix of format/usage/modifier outcomes for UBWC+tiling.

---

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_image.h`

- **Purpose**: Public/internal declarations for Turnip image and image-view state plus utility APIs used across Vulkan driver modules.
- **Important symbols/configuration**:
  - `struct tu_image`: per-plane `fdl_layout`, `total_size`, `iova`, bound memory/sparse-vma union, LRZ layout, UBWC/tiling/mutable flags.
  - `struct tu_image_view`: `fdl6_view`, swizzle, split depth/stencil addresses for D32S8 emulation.
  - API surface: `tu_image_init`, `tu_image_update_layout`, `tu_image_view_init`, sparse bind helper, format-plane/aspect helpers.
  - Macros for encoding depth/stencil view format fields (`tu_image_view_stencil/depth`).
- **Dependencies**: `tu_common.h`, LRZ layout headers, kernel layer header (`tu_knl.h`), Vulkan/core pipe format types.
- **Integration role**: Type/ABI contract between image logic (`tu_image.cc`) and command emission/descriptor/kernel code.
- **Risks / edge cases**: State flags (`force_linear_tile`, `force_disable_linear_fallback`, `is_mutable`) are subtle and heavily coupled to layout decisions.
- **Study notes**: Read this header before following any `tu_image.cc` flow; it defines what survives image creation into runtime submission.

---

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_knl.cc`

- **Purpose**: Backend-agnostic kernel interface wrappers (BO, sparse VMA, submit queue, device status/timestamp, device enumeration/probing).
- **Important symbols/configuration**:
  - BO lifecycle wrappers: `tu_bo_init_new_explicit_iova`, `tu_bo_init_dmabuf`, `tu_bo_map/unmap`, `tu_bo_finish`, cache sync helpers.
  - Sparse VMA wrappers: `tu_sparse_vma_init/finish`.
  - Submit wrappers: `tu_submit_create/add_entries/add_bind/finish`, `tu_queue_submit`, `tu_queue_wait_fence`.
  - Probe paths: `tu_enumerate_devices` (KGSL), `tu_physical_device_try_create` (DRM msm/virtio).
- **Dependencies**: Per-backend function table `instance->knl` (from msm/virtio/kgsl loaders), DRM discovery helpers, device/queue structures.
- **Integration role**: Dispatch layer isolating common Vulkan code from backend-specific ioctl/transport details.
- **Risks / edge cases**:
  - Memory property replacement logic (uncached->cached coherent override) impacts correctness/perf.
  - Probe path complexity (driver name routing, vtest mode, master/render node handling).
- **Study notes**: Treat as jump table glue; real behavior is in `tu_knl_drm_msm.cc`, `tu_knl_drm_virtio.cc`, `tu_knl_kgsl.cc`.

---

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_knl.h`

- **Purpose**: Kernel-abstraction interface definition and shared BO/sparse-VMA data model.
- **Important symbols/configuration**:
  - Flags: `tu_bo_alloc_flags`, `tu_sparse_vma_flags`, `tu_mem_sync_op`.
  - Core structs: `tu_bo`, `tu_sparse_vma`, `tu_knl` (function-pointer vtable), `tu_zombie_vma`.
  - Declared wrappers and backend loaders (`tu_knl_drm_msm_load`, `tu_knl_drm_virtio_load`, `tu_knl_kgsl_load`).
- **Dependencies**: Vulkan core types, atomics, queue/sync forward declarations.
- **Integration role**: Stable contract used by common code and all backend implementations.
- **Risks / edge cases**: Cross-backend semantics must match this abstraction (especially sparse-VMA lifecycle and BO identity/`unique_id` expectations).
- **Study notes**: Use this as the authoritative map of which operations backends must implement and how common code calls them.

---

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_knl_drm.cc`

- **Purpose**: Shared DRM backend utilities (IOVA allocation policy, BO list/zombie handling, MSM submit object assembly helpers).
- **Important symbols/configuration**:
  - IOVA allocator policy: `tu_allocate_userspace_iova` (replayable allocations from high VA range).
  - BO list/zombie ops: `tu_bo_list_del`, `tu_bo_make_zombie`.
  - Submit container helpers: `msm_submit_create/finish/add_entries/add_bind`.
- **Dependencies**: DRM MSM submit structs, `util_vma_heap`, device mutexes/locks and BO lookup.
- **Integration role**: Common primitives reused by msm and virtio DRM backends.
- **Risks / edge cases**:
  - Concurrency correctness around BO list compaction and zombie creation.
  - Bind op choice for sparse null-mapping depends on `TU_SPARSE_VMA_MAP_ZERO`.
- **Study notes**: Read with backend files to understand why zombie VMA exists (address replay + delayed kernel release).

---

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_knl_drm.h`

- **Purpose**: Header for DRM-common helpers and MSM submit container types.
- **Important symbols/configuration**:
  - Decls: `tu_allocate_userspace_iova`, `tu_drm_export_dmabuf`, zombie helpers, MSM submit helpers.
  - `struct tu_msm_queue_submit`: dynarrays for command buffers/BO refs/bind ops.
  - Inline helpers: `get_abs_timeout`, `fence_before`.
- **Dependencies**: MSM DRM uapi, dynarray utilities, `tu_knl.h`.
- **Integration role**: Shared include for `tu_knl_drm*.cc` implementations.
- **Risks / edge cases**: Timeout and fence-order helpers are foundational; wraparound behavior (`fence_before`) must stay consistent with kernel fence semantics.
- **Study notes**: Small file, but defines submit packet staging shape consumed by both msm and virtio queue-submit code.

---

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_knl_drm_msm.cc`

- **Purpose**: Native DRM/MSM backend implementation for Turnip: device probing params, BO alloc/map/import, VM_BIND and legacy IOVA paths, queue submit/sync, sparse VMA operations.
- **Important symbols/configuration**:
  - Param/ioctl accessors: `tu_drm_get_param`, `tu_drm_set_param`, capability fetchers.
  - BO path: `msm_bo_init`, `msm_bo_init_dmabuf`, `msm_bo_finish`, `msm_bo_map`, metadata APIs.
  - Addressing modes: `has_vm_bind` vs `has_set_iova` vs kernel-assigned IOVA, zombie VMA reclaim logic.
  - Submit path: `msm_queue_submit` handling syncobjs, sparse bind ops, VM_BIND OOM fallback, bo-list index patching under lock.
  - Loader: `tu_knl_drm_msm_load` sets physical-device capabilities and sync types.
- **Dependencies**: libdrm MSM ioctls, syncobj APIs, util locks/dynarray, Turnip device/queue debug & tracing hooks.
- **Integration role**: Main Linux render-node backend for actual msm kernel driver.
- **Risks / edge cases**:
  - Complex lock ordering (`bo_mutex`, `vma_mutex`, `vm_bind_fence_lock`, dma locks).
  - VM_BIND ENOMEM fallback loops one-op submissions; correctness/perf sensitive.
  - Zombie VMA reclaim timing affects replayable capture addresses and reuse safety.
- **Study notes**: Build a state table for three memory-mapping modes (VM_BIND / SET_IOVA / GET_IOVA) and follow BO lifetime transitions through each.

---

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_knl_drm_virtio.cc`

- **Purpose**: Virtio-gpu (vdrm) backend implementing msm-like semantics over command tunneling/capsets.
- **Important symbols/configuration**:
  - Virtio transport helpers: `virtio_simple_ioctl`, `set_iova`, `query_faults`, debuginfo ccmd.
  - BO path: `virtio_bo_init`, dmabuf import/export, map/unmap, zombie VMA reclaim adapted for virtqueue batching.
  - Queue submit: `virtio_queue_submit` builds tunneled `GEM_SUBMIT`, injects userspace fence commands (`setup_fence_cmds`).
  - Loader: `tu_knl_drm_virtio_load` validates protocol/capset versions, extracts caps, installs backend vtable.
- **Dependencies**: `vdrm` transport, virtgpu uapi, msm protocol ccmd headers, shared DRM helpers from `tu_knl_drm.cc`.
- **Integration role**: Enables Turnip in VM/virtualized contexts while preserving msm-style driver behavior.
- **Risks / edge cases**:
  - Protocol/version/caps mismatch can silently alter feature behavior.
  - Zombie reclaim is two-stage to reduce virtqueue churn; failure paths can leak/reorder cleanup.
  - Userspace fence command ring (`64` slots) relies on modulo reuse; synchronization assumptions must hold.
- **Study notes**: Compare side-by-side with MSM backend: similar high-level flow, different transport and fencing mechanics.

---

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_knl_kgsl.cc`

- **Purpose**: Android KGSL backend: BO/sparse allocation via KGSL + DMA-heap/ION, KGSL-specific queue submit paths, custom sync implementation (`vk_kgsl_sync_type`), device capability probing.
- **Important symbols/configuration**:
  - Allocation paths: `kgsl_bo_init`, `kgsl_bo_init_dmabuf`, shareable-memory alloc via DMA-heap/ION variants.
  - Sparse path: `kgsl_sparse_vma_init/finish`, bind commands in queue submit (`kgsl_submit_add_bind`, `kgsl_bind_finalize`).
  - Sync model: `kgsl_syncobj` state machine (UNSIGNALED/SIGNALED/TS/FD), wait-any merge logic, Vulkan sync type glue.
  - Submit path: `kgsl_queue_submit` handles command vs aux-bind submission and semaphore mapping.
  - Loader: `tu_knl_kgsl_load` probes KGSL properties, UBWC config derivation/overrides, sync types, sparse support.
- **Dependencies**: KGSL ioctl uapi, ion/dma-heap interfaces, libsync/poll, Vulkan sync framework.
- **Integration role**: Non-DRM backend for Android stacks where KGSL is the kernel interface.
- **Risks / edge cases**:
  - Multiple allocation backends (DMA-heap, ION modern/legacy) and ioctl differences.
  - Sync state transitions are intricate; wait-before-signal emulation uses condition variable and can deadlock if misused.
  - UBWC config partly inferred/hardcoded by GPU IDs; maintenance risk with new SoCs.
- **Study notes**: Study sync path first (`kgsl_syncobj_*` + `vk_kgsl_sync_type`), then memory paths; KGSL diverges most from DRM backends.

