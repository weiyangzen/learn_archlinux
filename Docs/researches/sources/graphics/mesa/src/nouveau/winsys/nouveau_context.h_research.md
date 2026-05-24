# Research: sources/graphics/mesa/src/nouveau/winsys/nouveau_context.h

Source group: `group-021712-33ca4d5e92e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/winsys/meson.build`
- Purpose: Builds `libnouveau_ws` as a static winsys library for Nouveau in Mesa, then exports it as `idep_nouveau_ws`.
- Important symbols/configuration: `static_library('nouveau_ws', ...)`, `gnu_symbol_visibility : 'hidden'`, warning suppression `-Wno-gnu-variable-sized-type-not-at-end`.
- Dependencies: `dep_libdrm`, `dep_valgrind`, `idep_nvidia_headers`; include dirs `inc_include`, `inc_src`, `inc_nouveau_drm`.
- Integration role: Central build aggregation point for BO/device/context code plus generated class headers (`cl_generated`).
- Risks: Hidden symbol visibility can break external linkage if consumers expect non-exported internals; warning suppression may mask layout issues on some compilers.
- Study notes: Track where `idep_nouveau_ws` is consumed to understand driver linkage boundaries.

### `sources/graphics/mesa/src/nouveau/winsys/nouveau_bo.c`
- Purpose: Implements Nouveau winsys buffer object (BO) lifecycle, mapping, dma-buf import/export, CPU wait, and VM bind/unbind.
- Important symbols/configuration: `nouveau_ws_bo_new[_tiled|_mapped]`, `nouveau_ws_bo_from_dma_buf`, `nouveau_ws_bo_destroy`, `nouveau_ws_bo_map/unmap`, `nouveau_ws_bo_wait`, `nouveau_ws_bo_bind_vma/unbind_vma`; BOs are tracked in `dev->bos` hash table under `bos_lock`.
- Dependencies: DRM ioctls (`DRM_NOUVEAU_GEM_NEW`, `...GEM_INFO`, `...VM_BIND`, `...GEM_CPU_PREP`), PRIME fd/handle conversion, Mesa util hash table and memory helpers, POSIX `mmap/munmap`.
- Integration role: Memory backbone for higher-level NVK/Nouveau command submission paths; provides shared object identity across imports and internal allocations.
- Risks: Strong reliance on `assert` for ioctl success in VM bind paths and some refcount assumptions; `atomic_dec_not_one` + final locked decrement pattern is subtle and concurrency-sensitive; mmap uses `bo->map_handle` and assumes BO was created/imported mappable.
- Study notes: Follow BO flags ↔ `NOUVEAU_GEM_DOMAIN_*` mapping and handle ownership paths (`drmCloseBufferHandle`) to reason about leaks/double-close safety.

### `sources/graphics/mesa/src/nouveau/winsys/nouveau_bo.h`
- Purpose: Public BO API/types for the winsys layer.
- Important symbols/configuration: `enum nouveau_ws_bo_flags`, `enum nouveau_ws_bo_map_flags`, `struct nouveau_ws_bo` fields (`handle`, `map_handle`, `refcnt`, `pte_kind`), inline `nouveau_ws_bo_ref`.
- Dependencies: `nouveau_private.h`, `nouveau_device.h`, C/C++ atomic compatibility (`stdatomic.h` vs `std::atomic` typedef).
- Integration role: Contract used by device/context/upper driver layers for memory allocation, CPU mapping, synchronization, and dma-buf interop.
- Risks: `nouveau_ws_bo_ref` is plain increment (`bo->refcnt++`) with no explicit memory ordering annotations; API caller must pair map/unmap and destroy correctly.
- Study notes: BO flag semantics are key to understanding allocation placement and CPU visibility behavior.

### `sources/graphics/mesa/src/nouveau/winsys/nouveau_context.c`
- Purpose: Creates/destroys Nouveau channels and subchannel engine objects (copy/2D/3D/M2MF/compute), and probes channel liveness.
- Important symbols/configuration: `nouveau_ws_context_create/destroy`, `nouveau_ws_3d_context_init`, `nouveau_ws_context_query_classes`, `nouveau_ws_context_find_class`, `nouveau_ws_context_killed`; max queried classes fixed at `16`.
- Dependencies: NVIF ioctl structs (`NVIF_IOCTL_V0_*`), Nouveau DRM channel alloc/free and pushbuf ioctls.
- Integration role: Execution-context provisioning used by device init (to discover class IDs) and runtime command submission paths.
- Risks: Class discovery is capped; unknown/newer hardware class layouts may truncate availability. Some deallocation ioctl errors are ignored (`TODO returns -ENOENT`), which may hide teardown mismatches.
- Study notes: The `type` byte matching in `nouveau_ws_context_find_class` and “highest class wins” policy is central to hardware generation selection behavior.

### `sources/graphics/mesa/src/nouveau/winsys/nouveau_context.h`
- Purpose: Declares context engine bitmask, context object layout, and context lifecycle API.
- Important symbols/configuration: `enum nouveau_ws_engines` flags, `struct nouveau_ws_object { uint16_t cls; }`, `struct nouveau_ws_context` channel + per-engine objects.
- Dependencies: `nouveau_private.h`; forward-declared `struct nouveau_ws_device`.
- Integration role: Shared ABI between context implementation and consumers needing specific engine support.
- Risks: Engine enablement is caller-driven; requesting unsupported combinations depends on runtime class probing/error handling.
- Study notes: Useful entry point for understanding which engine classes are expected downstream (`copy`, `eng2d`, `eng3d`, `m2mf`, `compute`).

### `sources/graphics/mesa/src/nouveau/winsys/nouveau_device.c`
- Purpose: Opens/validates Nouveau render node, initializes VM/device objects, queries hardware/kernel capabilities, and populates `nv_device_info`.
- Important symbols/configuration: `nouveau_ws_device_new/destroy`, `nouveau_ws_param`, `nouveau_ws_device_info`, `nouveau_ws_device_zcull_info`, chipset→SM mapping (`sm_for_chipset`), occupancy/shared-memory helpers, transfer-queue gate (`nouveau_version >= 0x01000401` and class check).
- Dependencies: libdrm device/version APIs, Nouveau DRM/NVIF ioctls, generated NVIDIA chip-name table (`g_nv_name_released.h`), Mesa util/hash/mutex helpers.
- Integration role: Root winsys object; owns DRM fd, BO table lock/hash, kernel feature detection (`has_vm_bind`, `max_push`, tiling/VRAM/timestamp queries), and context class discovery bootstrap.
- Risks: Many capability decisions are hardcoded by chipset/class/version heuristics; kernel/firmware drift can invalidate assumptions. `out_open` path calls `close(fd)` even if open failed (fd may be negative; harmless but noisy pattern). Failure handling during staged init depends on correct early exits.
- Study notes: Device init sequence is critical: driver-name/version check → VM init probe → NVIF device alloc/info → class discovery via temporary context → BO subsystem setup.

### `sources/graphics/mesa/src/nouveau/winsys/nouveau_device.h`
- Purpose: Declares device struct and device-level winsys API.
- Important symbols/configuration: `struct nouveau_ws_device` fields (`fd`, `info`, `max_push`, `bos_lock`, `bos`, `has_vm_bind`, `nouveau_version`), kernel reservation constant `1ull << 39`.
- Dependencies: `nv_device_info.h`, Nouveau DRM UAPI, Mesa `simple_mtx`.
- Integration role: Shared state container used by BO/context modules and upper layers.
- Risks: Exposes mutable internals to C callers; correctness depends on disciplined lock usage around `bos`.
- Study notes: `has_vm_bind` and `nouveau_version` are key feature switches for modern bind-based memory management and queue behavior.

### `sources/graphics/mesa/src/nouveau/winsys/nouveau_private.h`
- Purpose: Minimal common private include for winsys sources.
- Important symbols/configuration: Includes `assert.h`, `stdint.h`, and Mesa memory utilities (`util/u_memory.h`).
- Dependencies: Mesa util memory layer.
- Integration role: Normalizes basic types/assert/allocation macros across winsys implementation files.
- Risks: Very thin abstraction; does not enforce stronger local invariants by itself.
- Study notes: Mainly a convenience header; most behavior comes from downstream headers/sources.

