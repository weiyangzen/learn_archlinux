# Research: sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nouveau/nvkmd_nouveau_pdev.c

Source group: `group-021711-8d4a452dfcee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nouveau/nvkmd_nouveau.h`
- **Purpose**: Backend interface/state definitions for NVKMD’s Nouveau implementation (physical device, logical device, memory, VA, exec/bind contexts).
- **Important symbols/configuration**:
  - `NVKMD_NOUVEAU_HEAP_START/END` and `NVKMD_NOUVEAU_REPLAY_HEAP_START/END`: VA allocator ranges, with replay allocations separated from normal heap.
  - `NVKMD_NOUVEAU_MAX_SYNCS=256`, `NVKMD_NOUVEAU_MAX_BINDS=4096`: batching limits for syncs and VM bind ops.
  - `NVKMD_DECL_SUBCLASS(...)`: typed downcast/helpers tying Nouveau structs to generic `nvkmd_*` bases.
- **Dependencies**: Vulkan syncobj abstraction (`vk_drm_syncobj.h`), Mesa utilities (`u_dynarray`, `vma`), Nouveau DRM UAPI (`nouveau_drm.h`), Nouveau winsys types.
- **Integration role**: Contract surface for `.c` files implementing pdev/device creation, memory/VA operations, and command/bind contexts.
- **Risks**: Hard caps (`MAX_SYNCS`, `MAX_BINDS`) require robust flush logic everywhere; heap boundary constants must match kernel reservation semantics.
- **Study notes**: Start here to map ownership/lifetimes: `pdev -> dev -> {mem, va, ctx}` and which ops tables each struct installs.

## `sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nouveau/nvkmd_nouveau_ctx.c`
- **Purpose**: Implements two context types:
  - Exec context for `DRM_NOUVEAU_EXEC` push submission.
  - Bind context for `DRM_NOUVEAU_VM_BIND` map/unmap batching.
- **Important symbols/configuration**:
  - `nvkmd_nouveau_ctx_add_sync`: appends syncobj/timeline sync entries; auto-flushes when sync array is full.
  - `nvkmd_nouveau_exec_ctx_sync`: injects internal syncobj signal, waits CPU-side, then submits empty exec as a health check.
  - Bind path coalesces adjacent compatible bind ops to reduce ioctl count.
- **Dependencies**: `nouveau_ws_context_*`, `drmCommandWriteRead`, `drmSyncobj*`, `util_dynarray`, Vulkan sync structs.
- **Integration role**: Runtime submission layer connecting generic `nvkmd_ctx_ops` calls (`wait/exec/bind/signal/flush/sync`) to Nouveau DRM ioctls.
- **Risks**:
  - Error mapping is broad (`VK_ERROR_UNKNOWN` default); limited errno-specific handling besides `-ENODEV`.
  - Batch-pressure behavior relies on pre-flush in multiple paths; correctness depends on all call sites respecting counters.
- **Study notes**: Compare exec vs bind flush/reset paths; both follow similar wait/signal accumulation patterns but different payload arrays.

## `sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nouveau/nvkmd_nouveau_dev.c`
- **Purpose**: Creates/destroys Nouveau logical device wrapper and wires device ops table.
- **Important symbols/configuration**:
  - `dev->base.va_end = NOUVEAU_WS_DEVICE_KERNEL_RESERVATION_START`.
  - Initializes two VMA heaps (`heap`, `replay_heap`) using constants from header.
  - `nvkmd_nouveau_dev_ops` binds function pointers for mem/VA/context operations.
- **Dependencies**: `drmGetDeviceFromDevId`, `nouveau_ws_device_new/destroy`, Mesa `util_vma_heap`, mutex/list helpers.
- **Integration role**: Bridge from pdev-level discovery to a per-device execution/memory manager instance.
- **Risks**: Cleanup is minimal in destroy (no explicit heap fini shown); assumes subordinate objects are already gone.
- **Study notes**: Key for lifecycle sequencing: pdev discovery happens elsewhere, but `create_dev` instantiates the winsys device actually used by mem/ctx/va modules.

## `sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nouveau/nvkmd_nouveau_mem.c`
- **Purpose**: Implements BO-backed memory allocation/import/mapping/export and ties each memory object to an allocated VA and initial bind.
- **Important symbols/configuration**:
  - `force_mem_to_gart(...)`: debug and legacy-chip workaround routing mappable allocations away from VRAM.
  - Placement flag handling (`LOCAL/GART/VRAM`) enforces exactly one placement class.
  - Tegra (`SOC`) coherence handling via `NOUVEAU_WS_BO_COHERENT`; discrete path assumes coherent mappings.
  - `create_mem_or_close_bo(...)`: common constructor with failure unwinding and mandatory VA allocation/bind.
- **Dependencies**: Nouveau BO APIs (`new_tiled`, `from_dma_buf`, `dma_buf`), mmap/munmap, generic `nvkmd_dev_alloc_va` and `nvkmd_va_bind_mem`.
- **Integration role**: Central memory backend used by higher Vulkan memory/resource paths, including external dma-buf interop.
- **Risks**:
  - Alignment normalization occurs in multiple layers (mem + va); future edits can introduce mismatches.
  - Coherency assumptions differ by platform and may hide subtle cache behavior issues.
- **Study notes**: Follow flags evolution from caller flags -> Nouveau BO flags -> resulting `nvkmd_mem` flags; this is crucial for diagnosing mapping/interoperability issues.

## `sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nouveau/nvkmd_nouveau_pdev.c`
- **Purpose**: Probes DRM device compatibility and builds Nouveau physical-device abstraction with capabilities/sync types.
- **Important symbols/configuration**:
  - Validates render node presence, NVIDIA vendor/platform compatible string, and Nouveau driver identity.
  - Requires `ws_dev->has_vm_bind` (comment notes Linux 6.6+ requirement).
  - Populates `kmd_info` feature bits (`has_dma_buf`, `has_alloc_tiled`, `has_overmap`, compression gating by version/class).
  - Sets `bind_align_B` from OS page size.
- **Dependencies**: DRM device discovery/stat/open APIs, Nouveau winsys device creation, cache/page-size utilities, syncobj type query.
- **Integration role**: Entry gate for selecting Nouveau backend and exposing kernel-driver capabilities to the rest of NVKMD.
- **Risks**:
  - In platform-device compatible loop, comparison uses `compatible[0]` inside loop body; likely intended `compatible[i]` and may miss valid matches.
  - Primary node FD usability is marked TODO; cached FD could be invalid for some operations.
- **Study notes**: Capability derivation here directly affects feature exposure upstream; this file is first stop when diagnosing “incompatible driver” failures.

## `sources/graphics/mesa/src/nouveau/vulkan/nvkmd/nouveau/nvkmd_nouveau_va.c`
- **Purpose**: Virtual address allocation/free and bind/unbind operations using Nouveau VM bind ioctl; manages normal vs replay VA heaps.
- **Important symbols/configuration**:
  - `alloc_heap_addr_locked`: fixed-address replay validation and allocation collision checks.
  - `NVKMD_VA_SPARSE` path pre-maps sparse range via `DRM_NOUVEAU_VM_BIND_SPARSE`.
  - `free_heap_addr`: mutex-protected heap free with boundary assertions by heap type.
  - `vm_bind(...)`: single-op ioctl helper used by bind/unbind/free paths.
- **Dependencies**: Mesa `util_vma_heap`, mutexing, `drmCommandWriteRead`, Nouveau VM bind UAPI.
- **Integration role**: Address-space manager beneath memory creation and explicit bind/unbind context operations.
- **Risks**:
  - `nvkmd_nouveau_va_unbind` sets `.op = DRM_NOUVEAU_VM_BIND_OP_MAP` (not `UNMAP`), which looks like a correctness bug.
  - On unbind failure during `va_free`, code intentionally leaks VA range; safe for consistency but can accumulate address-space loss under repeated failures.
- **Study notes**: Replay-address constraints and sparse handling are the most nontrivial logic; verify caller flag combinations when debugging capture/replay or sparse resource issues.

