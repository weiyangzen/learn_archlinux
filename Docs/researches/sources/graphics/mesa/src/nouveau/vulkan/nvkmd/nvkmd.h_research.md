# Research: sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nvkmd.h

Source group: `group-021710-7458873cfeb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nvkmd.c`

**Purpose**
- Core NVKMD implementation layer for common memory/VA/context behaviors shared across backend-specific KMD ops (currently delegated via `nvkmd_nouveau_try_create_pdev`).
- Provides safety checks, bookkeeping, debug logging/dumping, and map/sync helpers around backend vtables.

**Important symbols / configuration**
- Device memory tracking:
  - `nvkmd_dev_add_mem`, `nvkmd_dev_remove_mem`, `nvkmd_dev_lookup_mem_by_va(_locked)`
  - Uses `dev->mems` + `dev->mems_mutex` and reference bumps via `nvkmd_mem_ref`.
- Allocation/import wrappers:
  - `nvkmd_dev_alloc_mem`, `nvkmd_dev_alloc_tiled_mem`, `nvkmd_dev_import_dma_buf` add successful allocations to device memory list.
  - `nvkmd_dev_alloc_mapped_mem` enforces `NVKMD_MEM_CAN_MAP`, maps immediately, rejects fixed map path (`assert(!(map_flags & NVKMD_MEM_MAP_FIXED))`).
- VA lifecycle/binding:
  - `nvkmd_dev_alloc_va`, `nvkmd_va_free`, `nvkmd_va_bind_mem`, `nvkmd_va_unbind`
  - Alignment and bounds asserts are strict and central.
- Context submission/binding:
  - `nvkmd_ctx_exec`: optional sync on `NVK_DEBUG_PUSH_SYNC`; command dump on sync failure or `NVK_DEBUG_PUSH_DUMP`.
  - `nvkmd_ctx_exec_dump`: lookup VA-backed memory, map/sync, decode push stream with `vk_push_print`.
  - `nvkmd_ctx_bind`: validates bind/unbind descriptors and logs under `NVK_DEBUG_VM`.
- Mapping/synchronization/refcount:
  - `nvkmd_mem_map` / `nvkmd_mem_unmap` split client map (`client_map`) from internal refcounted map (`map`, `map_cnt`, `map_mutex`).
  - `nvkmd_mem_sync_to_gpu` / `from_gpu` use CPU cache ops when available, else backend ops; enforce non-coherent atom alignment.
  - `nvkmd_mem_unref` handles final teardown (unmap client/internal, remove from device list, backend free).

**Dependencies**
- Internal APIs: `nvkmd.h`, `nouveau/nvkmd_nouveau.h`, `nv_push.h`.
- Mesa utils: `util/cache_ops.h`, `util/u_math.h`, atomic/mutex/list via header-defined types.
- Vulkan helper: `vk_push_print` for pushbuffer decode.

**Integration role**
- Sits between NVK Vulkan driver logic and backend-specific kernel interactions (`ops` tables on `pdev/dev/mem/va/ctx`).
- Centralizes invariants so backends can focus on kernel/object specifics.

**Risks / edge cases**
- Heavy reliance on `assert` for bounds/alignment; release builds may not enforce these checks if assertions are disabled.
- `nvkmd_ctx_exec_dump` maps memory and reads command buffers during failure/debug paths; potential side effects/perf cost when debug flags enabled.
- Correctness depends on backend maintaining `mem->va` and alignment fields consistently with this core logic.
- Cache sync assumes caller-provided ranges are atom-size aligned for non-coherent memory.

**Study notes**
- Trace debug flags flow: `NVK_DEBUG_VM`, `NVK_DEBUG_PUSH_SYNC`, `NVK_DEBUG_PUSH_DUMP`.
- Follow lifecycle: alloc/import -> tracked list -> map/unmap/sync -> unref/free.
- For command submission debugging, start at `nvkmd_ctx_exec` then `nvkmd_ctx_exec_dump`.

---

## `sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nvkmd.h`

**Purpose**
- Public core interface/contract for NVKMD objects and operations: physical device (`pdev`), logical device (`dev`), memory (`mem`), VA (`va`), and execution context (`ctx`).
- Defines flags, capabilities, object layouts, vtables, and wrappers used by backend implementations and higher NVK layers.

**Important symbols / configuration**
- Flags/enums:
  - Memory placement/behavior: `enum nvkmd_mem_flags` (`LOCAL/GART/VRAM/CAN_MAP/SHARED/COHERENT`), `NVKMD_MEM_PLACEMENT_FLAGS`.
  - Mapping semantics: `enum nvkmd_mem_map_flags` (`RD/WR/RDWR/CLIENT/FIXED`).
  - VA semantics: `enum nvkmd_va_flags` (`SPARSE/REPLAY/ALLOC_FIXED/GART`).
  - Engine mask: `enum nvkmd_engines`.
  - Bind operation: `enum nvkmd_bind_op`.
- Capability surface:
  - `struct nvkmd_info` advertises feature support (`has_dma_buf`, `has_map_fixed`, `has_overmap`, etc.).
- Vtable contracts:
  - `nvkmd_pdev_ops`, `nvkmd_dev_ops`, `nvkmd_mem_ops`, `nvkmd_va_ops`, `nvkmd_ctx_ops`.
- Core object fields:
  - `nvkmd_pdev`: debug flags, `nv_device_info`, DRM dev ids, sync types, bind alignment.
  - `nvkmd_dev`: VA range + tracked memory list/mutex.
  - `nvkmd_mem`: refcount, flags, bind alignment, size, optional linked `va`, map state.
- Wrapper helpers:
  - Inline wrappers for all major ops (`nvkmd_*`) plus map sync convenience APIs and DMA-BUF export helper.
- Subclass macro:
  - `NVKMD_DECL_SUBCLASS` enforces runtime ops-table identity before `container_of` cast.

**Dependencies**
- Mesa infrastructure: `util/list.h`, `util/simple_mtx.h`, `util/u_atomic.h`.
- Device metadata: `nv_device_info.h`.
- Vulkan types: `vulkan_core.h`.
- NVK debug flags: `../nvk_debug.h`.

**Integration role**
- Acts as the abstraction boundary between generic NVKMD logic (`nvkmd.c`) and backend-specific implementations (e.g., nouveau path).
- Used upward by NVK Vulkan code for alloc/map/bind/submit/sync workflows without kernel-backend coupling.

**Risks / edge cases**
- Interface correctness depends on backend honoring invariants documented implicitly by asserts in `nvkmd.c` (alignment, map ownership, lifecycle).
- Comment typo risk: in `struct nvkmd_ctx_bind`, comment says `NVK_BIND_OP_UNBIND` while enum is `NVKMD_BIND_OP_UNBIND`; potential confusion for maintainers.
- Duplicate include of `<stdbool.h>` is harmless but indicates minor header hygiene issue.

**Study notes**
- Read this header together with `nvkmd.c`: header defines contract, C file shows enforcement and expected sequencing.
- Focus first on vtable shapes and object ownership model (`ref/unref`, map/client_map split), then debug/capability surfaces.

