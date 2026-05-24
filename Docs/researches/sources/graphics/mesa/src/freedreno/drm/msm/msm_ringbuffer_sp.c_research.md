# Research: sources/graphics/mesa/src/freedreno/drm/msm/msm_ringbuffer_sp.c

Source group: `group-020923-e0c1ceaa18b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/drm/msm/msm_bo.c`
- **Purpose:** Implements MSM-specific `fd_bo` behavior (allocation realization, offset/iova queries, CPU sync prep, memory advice, metadata/name plumbing, BO creation/import).
- **Important symbols/config:**
  - `bo_allocate()` lazily resolves GEM offset via `DRM_MSM_GEM_INFO + MSM_INFO_GET_OFFSET`.
  - `msm_bo_offset`, `msm_bo_cpu_prep`, `msm_bo_madvise`, `msm_bo_iova`, `msm_bo_set_name`, `msm_bo_set_metadata`, `msm_bo_get_metadata`.
  - `new_handle()` maps fd-level flags to kernel flags: `FD_BO_SCANOUT`, `FD_BO_GPUREADONLY`, `FD_BO_CACHED_COHERENT` vs fallback `MSM_BO_WC`.
  - `funcs` vtable wires generic BO operations to MSM implementations.
- **Dependencies:**
  - DRM ioctls via `drmCommandWrite*` (`DRM_MSM_GEM_NEW/INFO/CPU_PREP/MADVISE`).
  - Version gates: `FD_VERSION_MADVISE`, `FD_VERSION_SOFTPIN`.
  - Shared freedreno helpers (`fd_bo_init_common`, mmap map func, dma-buf funcs).
- **Integration role:** BO backend under `fd_device_funcs.bo_new/bo_from_handle`; consumed by submit/ringbuffer paths for handle/iova/metadata and synchronization behavior.
- **Risks:**
  - Metadata get/set uses `drmCommandWrite` (not read/write); correctness depends on UAPI semantics.
  - `msm_bo_set_name()` truncates to 32-byte local buffer.
  - `msm_bo_iova()` returns `0` on ioctl error, which can mask failure if caller doesn’t distinguish valid/invalid zero.
- **Study notes:** Track how `fd_bo->reloc_flags`, cache coherency flags, and lazy `offset`/`iova` materialization affect submit paths.

## `sources/graphics/mesa/src/freedreno/drm/msm/msm_device.c`
- **Purpose:** Creates MSM `fd_device` object and installs device-level function table.
- **Important symbols/config:**
  - `funcs` maps BO/pipe/dmabuf operations and destroy hook.
  - `msm_device_new()` sets `dev->version = version->version_minor`.
  - Runtime probe for `MSM_BO_CACHED_COHERENT` by test allocation + `DRM_IOCTL_GEM_CLOSE`; sets `dev->has_cached_coherent`.
  - `dev->bo_size = sizeof(struct msm_bo)`.
- **Dependencies:**
  - `drmVersionPtr` from libdrm.
  - Kernel ioctl path for GEM allocation/close.
  - Compile-time flag equivalence checks via `STATIC_ASSERT` for prep bits.
- **Integration role:** Entry point for MSM backend initialization; capability detection here affects BO allocation flags later.
- **Risks:**
  - Empty `msm_device_destroy()` implies cleanup delegated to generic layer; coupling must stay correct.
  - Capability probe assumes allocation failure is reliable negative signal for coherent cache support.
- **Study notes:** Version minor is central contract for all feature gates across files; verify expected mapping to `FD_VERSION_*` constants.

## `sources/graphics/mesa/src/freedreno/drm/msm/msm_pipe.c`
- **Purpose:** Implements MSM pipe lifecycle, param query/set, submitqueue management, wait logic, and selects submit backend (softpin vs legacy).
- **Important symbols/config:**
  - `query_param()` / `query_queue_param()` wrap `DRM_MSM_GET_PARAM` and `DRM_MSM_SUBMITQUEUE_QUERY`.
  - `msm_pipe_get_param()` exposes many `FD_*` params (`GPU_ID`, `GMEM`, `CHIP_ID`, `TIMESTAMP`, faults, VA size, etc).
  - `open_submitqueue()` tries preemptive queues on A7XX (`MSM_SUBMITQUEUE_ALLOW_PREEMPT`), then fallback.
  - `sp_funcs` vs `legacy_funcs` chosen by `FD_VERSION_SOFTPIN`.
  - `msm_pipe_new()` bootstraps IDs/GMEM/chip data and initializes SP ringpool.
- **Dependencies:**
  - Device info (`fd_dev_info_raw`) and chip generation enum (`A7XX`).
  - Submitqueue ioctl family (`NEW`, `CLOSE`, `QUERY`), fence wait ioctl.
  - Ringbuffer submit implementations from legacy and SP modules.
- **Integration role:** Central per-engine object bridging device capabilities to command submission strategy and synchronization.
- **Risks:**
  - Invalid `fd_pipe_id` handling depends on caller; local static map has only 2D/3D entries.
  - `msm_pipe_wait()` logs only non-timeout errors; timeout behavior delegated to caller policy.
  - Submitqueue fallback hides preemption unavailability unless logs are monitored.
- **Study notes:** Follow interaction between `queue_id` and fence waits/submit calls to understand scheduling and fault accounting.

## `sources/graphics/mesa/src/freedreno/drm/msm/msm_priv.h`
- **Purpose:** Private MSM backend declarations plus inline debug/dump helpers and timeout helper.
- **Important symbols/config:**
  - Core structs: `msm_device`, `msm_pipe`, `msm_bo`.
  - Factory declarations: `msm_device_new`, `msm_pipe_new`, `msm_bo_new/from_handle`, submit constructors.
  - Inline diagnostics: `msm_dump_submit()`, `msm_dump_rd()` snapshot path.
  - Dump controls via reloc flags and `FD_RD_DUMP(FULL)`.
  - `get_abs_timeout()` converts relative ns to absolute `drm_msm_timespec`, with `OS_TIMEOUT_INFINITE` mapped to 1 hour.
- **Dependencies:**
  - Shared freedreno internals (`freedreno_priv.h`, rd output infrastructure).
  - UAPI structs in `drm-uapi/msm_drm.h`.
  - Process-name utility and monotonic clock.
- **Integration role:** Common glue header consumed by all MSM backend C files; provides type casts and reusable submit dump/snapshot logic.
- **Risks:**
  - Snapshot path maps BO and writes contents; can be heavy and timing-sensitive in debug modes.
  - `OS_TIMEOUT_INFINITE` is approximated, not truly infinite.
  - Inline helpers assume correct `req` pointer payload layouts from kernel ABI.
- **Study notes:** This file reveals debugging observability strategy; useful for tracing submit BO/cmd wiring during failures.

## `sources/graphics/mesa/src/freedreno/drm/msm/msm_ringbuffer.c`
- **Purpose:** Legacy ringbuffer/submit implementation with explicit reloc tracking, BO table construction, state-object ring handling, and submit ioctl packing.
- **Important symbols/config:**
  - Key structs: `msm_submit`, `msm_cmd`, `msm_ringbuffer`.
  - `append_bo()` deduplicates BOs via `bo->idx` fast path + hash table fallback.
  - `msm_submit_new_ringbuffer()` supports streaming suballocation and growable rings.
  - `msm_ringbuffer_emit_reloc()` emits 32-bit and optional 64-bit reloc entries.
  - `msm_submit_flush()` finalizes commands, flattens ring set to `drm_msm_gem_submit_cmd[]`, submits via `DRM_MSM_GEM_SUBMIT`, populates fence.
  - Object-ring relocation translation deferred via `handle_stateobj_relocs()`.
- **Dependencies:**
  - Mesa hash/set/slab utilities.
  - Generic fd fence/BO/ringbuffer APIs and lock `fence_lock`.
  - Kernel submit UAPI structs and flags (`MSM_SUBMIT_CMD_*`, fence-fd flags).
- **Integration role:** Pre-softpin submission path (`legacy_funcs.submit_new = msm_submit_new`) and object ringbuffer implementation used by command stream builders.
- **Risks:**
  - Complex lifetime/ownership across ring sets, slab allocations, and deferred object relocs; leak/use-after-free risk if invariants break.
  - Size/command limits gated by kernel version and `MAX_ARRAY_SIZE`; overflow prevention exists but is fragmented.
  - Submission failure path logs/dumps but leaves broader recovery to caller.
- **Study notes:** Focus on command finalization boundaries (`finalize_current_cmd`) and how growable/streaming/object rings converge into one submit packet.

## `sources/graphics/mesa/src/freedreno/drm/msm/msm_ringbuffer_sp.c`
- **Purpose:** Softpin submit backend integration using shared `fd_submit_sp` infrastructure; flush callback builds MSM submit packet and optionally merges deferred submits.
- **Important symbols/config:**
  - `flush_submit_list()` iterates submit list, merges BO tables into last submit, builds cmd array, sets fence/no-implicit flags, issues `DRM_MSM_GEM_SUBMIT`.
  - BO table staging uses stack allocation up to 4KB threshold, heap fallback above.
  - `msm_submit_sp_new()` validates reloc flag parity with MSM submit BO flags and returns `fd_submit_sp_new(..., flush_submit_list)`.
- **Dependencies:**
  - `freedreno_ringbuffer_sp` abstractions (`fd_submit_sp`, `fd_ringbuffer_sp`).
  - List iteration macros (`foreach_submit*`, `last_submit`).
  - Same DRM submit ioctl and dump helpers (`msm_dump_submit`, `msm_dump_rd`).
- **Integration role:** Active submit path when pipe selects `sp_funcs` (softpin-capable kernels/devices), replacing legacy per-reloc submit construction.
- **Risks:**
  - Submit merging alters ownership/lifetime of deferred submit objects; correctness depends on strict list/order invariants.
  - Potentially large VLA-like `cmds[nr_cmds]` stack usage (BO array has explicit cap logic; cmds does not).
  - Error path logs and dumps but still must maintain consistent fence/FD cleanup (`in_fence_fd` close happens regardless).
- **Study notes:** Compare with legacy path to understand where reloc processing moved from userspace to kernel-assisted softpin model and how this reduces per-submit translation overhead.

