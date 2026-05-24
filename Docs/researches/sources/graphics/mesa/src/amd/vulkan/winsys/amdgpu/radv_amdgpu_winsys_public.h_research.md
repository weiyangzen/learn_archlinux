# Research: sources/graphics/mesa/src/amd/vulkan/winsys/amdgpu/radv_amdgpu_winsys_public.h

Source group: `group-020787-53c6bf9b5e07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vulkan/winsys/amdgpu/radv_amdgpu_bo.c`

- **Purpose**
  - Core RADV AMDGPU buffer-object (BO) implementation: allocation/import/export, VA map/unmap, CPU mapping, metadata, residency tracking, and debug BO logging.
  - Handles both **physical BOs** and **virtual/sparse BOs**.

- **Important symbols / configuration**
  - VA ops wrapper: `radv_amdgpu_bo_va_op` (supports syncobj timeline wait path via `RADEON_FLAG_VM_UPDATE_WAIT`).
  - Virtual BO lifecycle: `radv_amdgpu_winsys_virtual_bo_create`, `radv_amdgpu_virtual_bo_init_mapping`, `radv_amdgpu_virtual_bo_map/unmap/clear_mapping`.
  - Sparse emulation workaround: `RADEON_FLAG_EMULATE_SPARSE_RESIDENCY` plus LOW-address mapping helpers (`radv_amdgpu_virtual_bo_bind_low_null_prt`).
  - BO create/destroy/map paths: `radv_amdgpu_winsys_bo_create/destroy/map/unmap`, import paths `..._from_ptr`, `..._from_fd`, export `..._get_fd`.
  - Metadata encode/decode across gfx generations: `..._bo_set_metadata`, `..._bo_get_metadata`.
  - Debug flags effects: `debug_all_bos`, `debug_log_bos`, `bo_history_logfile`, `debug_vm`.

- **Dependencies**
  - DRM/AMDGPU helpers in `ac_linux_drm.h` (`ac_drm_bo_*`, `ac_drm_va_range_*`, syncobj waits).
  - Mesa util infra: locks, atomics, list, timing, memory.
  - Data types from winsys headers (`radv_amdgpu_winsys`, `radv_amdgpu_winsys_bo`).

- **Integration role**
  - Populates `radeon_winsys` BO function table in `radv_amdgpu_bo_init_functions`.
  - Supplies BO handles/VA used later by CS submission (`radv_amdgpu_cs.c`).
  - Maintains global BO list used by submission BO-list building and debug dumps.

- **Risks / edge cases**
  - VM op ordering races mitigated but not fully eliminated (commented UB window in VM update wait path).
  - Virtual sparse emulation relies on hardware-specific workaround bit (`address_prt_wa_control_bit`).
  - Error unwinding is complex across VA alloc, BO alloc, map; regression risk if paths diverge.
  - CPU map/unmap has special virtio path and “replace mapping” behavior; misuse could leak or alias mappings.

- **Study notes**
  - Trace flags-to-kernel-create-flags mapping in `radv_amdgpu_winsys_bo_create` for behavior tuning.
  - Follow VA size logic (`RADEON_FLAG_VM_PAD_1PAGE`) to understand guard-page semantics.
  - Review `radv_amdgpu_log_bo` + `radv_amdgpu_log_va_op` for hang/debug workflows.

---

## FILE: `sources/graphics/mesa/src/amd/vulkan/winsys/amdgpu/radv_amdgpu_bo.h`

- **Purpose**
  - BO-side private structs and BO init entrypoint declaration.

- **Important symbols / configuration**
  - `struct radv_amdgpu_winsys_bo_log`: captures VA-range events (create/destroy/virtual remap) with timestamps.
  - `struct radv_amdgpu_winsys_bo`: extends `radeon_winsys_bo` with AMDGPU handles, VA handle, flags, priority, CPU map pointer, sparse-emulation marker.
  - Cast helper: `radv_amdgpu_winsys_bo()`.

- **Dependencies**
  - Includes `radv_amdgpu_winsys.h` for shared winsys and BO references.

- **Integration role**
  - Shared contract between BO implementation (`bo.c`) and CS/winsys layers consuming BO internals.

- **Risks**
  - Bitfield/log structure changes impact debug tooling and address-resolution logic in CS dump paths.

- **Study notes**
  - Keep this header aligned with any changes in `radeon_winsys_bo` base struct layout/semantics.

---

## FILE: `sources/graphics/mesa/src/amd/vulkan/winsys/amdgpu/radv_amdgpu_cs.c`

- **Purpose**
  - Command stream (CS) management and submission backend for AMDGPU: IB allocation/chaining, BO list assembly, syncobj waits/signals, context lifecycle, and IB debugging/dumping.

- **Important symbols / configuration**
  - CS object: `struct radv_amdgpu_cs` (IB buffers, BO handles list, chain state, annotations).
  - Submit cap: `RADV_MAX_IBS_PER_SUBMIT`.
  - CS creation/growth/finalize/reset: `radv_amdgpu_cs_create/grow/finalize/reset`.
  - Secondary execution: `radv_amdgpu_cs_execute_secondary`, IB2 emission path.
  - Submit entrypoints: `radv_amdgpu_winsys_cs_submit` → `..._submit_internal` → `radv_amdgpu_cs_submit`.
  - Sync chunk builders: `radv_amdgpu_cs_alloc_syncobj_chunk`, `..._timeline_syncobj_chunk`.
  - Context APIs: `radv_amdgpu_ctx_create/destroy/wait_idle/set_pstate`.
  - Debug parsing: `radv_amdgpu_winsys_cs_dump`, annotation hooks.

- **Dependencies**
  - AMD packet helpers (`ac_cmdbuf_cp.h`, `sid.h`), DRM submission helpers (`ac_linux_drm.h`), Vulkan sync types (`vk_drm_syncobj`, `vk_sync`).
  - BO internals from `radv_amdgpu_bo.h` for handle/VA access.
  - Winsys global BO list and debug BO log.

- **Integration role**
  - Implements most `radeon_winsys` CS/ctx callbacks in `radv_amdgpu_cs_init_functions`.
  - Consumes BO subsystem for IB storage and mapping.
  - Cooperates with winsys sync type setup (timeline/native/emulated).

- **Risks / edge cases**
  - Submission packing logic is intricate (gang submissions, preamble/postamble, per-IP IB limits); off-by-one/ordering bugs are high-impact.
  - Mixed syncobj/timeline fallback paths are compatibility-sensitive.
  - Retry loop on `-ENOMEM` hides transient pressure but can add latency; error mapping influences Vulkan-visible device-lost behavior.
  - Chaining/IB2 assumptions vary by IP/gfx generation; unsupported combinations can silently change execution strategy.

- **Study notes**
  - Start with `radv_amdgpu_winsys_cs_submit_internal` control flow, then dive into `radv_amdgpu_cs_submit` chunk construction.
  - Verify how `debug_all_bos` changes BO list building and dump address resolution.
  - Compare chain vs non-chain IB behavior for secondary command buffers.

---

## FILE: `sources/graphics/mesa/src/amd/vulkan/winsys/amdgpu/radv_amdgpu_cs.h`

- **Purpose**
  - Declares AMDGPU context/fence structures and CS init API.

- **Important symbols / configuration**
  - `MAX_RINGS_PER_TYPE = 8` hard limit for queue arrays.
  - `struct radv_amdgpu_ctx`: owns kernel ctx handle, per-IP/ring last submissions, fence BO, per-queue syncobjs and pending-wait flags.
  - Cast helper: `radv_amdgpu_ctx()`.

- **Dependencies**
  - Uses winsys and generic radeon winsys types (`radv_amdgpu_winsys.h`, `radv_radeon_winsys.h`).

- **Integration role**
  - Shared state contract for CS submission/control code.

- **Risks**
  - Array bounds tied to AMDGPU IP enum + ring count assumptions; changes upstream require coordinated updates.

- **Study notes**
  - Map this header to `ctx_create/destroy/submit_zero/submit` implementations in `cs.c`.

---

## FILE: `sources/graphics/mesa/src/amd/vulkan/winsys/amdgpu/radv_amdgpu_winsys.c`

- **Purpose**
  - Winsys creation/destruction and top-level device services: GPU info/query hooks, sync type exposure, VMID reserve hooks, global winsys cache/refcounting, debug/perftest option handling.

- **Important symbols / configuration**
  - Singleton-ish cache per DRM device cookie: `winsyses` hash table + `winsys_creation_mutex`.
  - Creation entrypoint: `radv_amdgpu_winsys_create`.
  - Debug options wiring: `RADV_DEBUG_*` (`ALL_BOS`, `HANG`, `DUMP_IBS`, `DUMP_BO_HISTORY`, `ZERO_VRAM`, `VM`, etc.).
  - Perftest filter: only keeps `NO_GTT_SPILL`, `LOCAL_BOS`, `NO_SAM`, `SAM`.
  - Null PRT workaround BO init/finish for sparse residency bug path.
  - Sync type setup with timeline fallback/emulation.

- **Dependencies**
  - `ac_linux_drm` device/query/syncobj APIs, `ac_query_gpu_info`, BO/CS init hooks from sibling modules.
  - Vulkan sync wrappers (`vk_drm_syncobj`, `vk_sync_timeline`).

- **Integration role**
  - Orchestrates full winsys function table by calling `radv_amdgpu_bo_init_functions` and `radv_amdgpu_cs_init_functions`.
  - Central owner of global locks/lists/counters used by BO and CS code.

- **Risks / edge cases**
  - Option mismatch across reused winsys instances is fatal; callers must use consistent flags.
  - Early-return path in virtio + localbos check occurs while mutex is held (worth auditing for lock-release correctness in full code path).
  - Lifetime/refcount bugs would affect shared process-wide winsys reuse.
  - Debug file path fixed to `/tmp/radv_bo_history.log`; operational visibility depends on filesystem permissions.

- **Study notes**
  - Read create/destroy together to validate all initialized resources are torn down.
  - Track how `ws->info.max_submitted_ibs` is overridden for video IPs and why.

---

## FILE: `sources/graphics/mesa/src/amd/vulkan/winsys/amdgpu/radv_amdgpu_winsys.h`

- **Purpose**
  - Defines the private winsys state struct shared across BO/CS modules.

- **Important symbols / configuration**
  - `struct radv_amdgpu_winsys`: device/fd, `radeon_info`, debug/perftest flags, allocation counters, global BO list + lock, BO log list + lock, sync type storage, VM timeline syncobj state, refcount, null-PRT workaround BO.
  - Cast helper: `radv_amdgpu_winsys()`.

- **Dependencies**
  - Mesa util locks/lists, `ac_gpu_info`, DRM helpers, Vulkan sync types, base winsys interface.

- **Integration role**
  - Shared backbone object passed into nearly all BO/CS routines.

- **Risks**
  - Concurrency correctness depends on consistent lock discipline for `global_bo_list`, `log_bo_list`, VM ioctl sequence fields.
  - Counter fields are atomically updated from multiple paths; non-atomic reads elsewhere must tolerate races.

- **Study notes**
  - Use this as the field map when tracing cross-file interactions.

---

## FILE: `sources/graphics/mesa/src/amd/vulkan/winsys/amdgpu/radv_amdgpu_winsys_public.h`

- **Purpose**
  - Minimal public entrypoint declaration for creating AMDGPU winsys.

- **Important symbols / configuration**
  - `radv_amdgpu_winsys_create(int fd, uint64_t debug_flags, uint64_t perftest_flags, bool is_virtio, struct radeon_winsys **winsys)`.

- **Dependencies**
  - Exposes API used by higher RADV initialization code.

- **Integration role**
  - Boundary between public winsys factory and private implementation details in `winsys.c`.

- **Risks**
  - ABI/API signature stability matters for callers; flag semantics are validated in implementation.

- **Study notes**
  - Pair with `radv_amdgpu_winsys_create` implementation for accepted/filtered flag behavior.

