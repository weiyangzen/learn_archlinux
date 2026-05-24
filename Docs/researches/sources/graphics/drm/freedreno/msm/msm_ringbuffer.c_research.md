# Research: sources/graphics/drm/freedreno/msm/msm_ringbuffer.c

Source group: `group-020520-e26d0ee0a1cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/freedreno/msm/msm_bo.c`
- **Purpose:** Implements MSM-specific `fd_bo` operations: GEM allocation metadata fetch, CPU sync, madvise, IOVA query, and BO object lifecycle hooks.
- **Important symbols/configuration:**
  - `bo_allocate()`: lazily resolves/stashes `msm_bo->offset` via `DRM_MSM_GEM_INFO`.
  - `msm_bo_offset()`: public offset callback wrapping lazy allocation.
  - `msm_bo_cpu_prep()` / `msm_bo_cpu_fini()`: userspace CPU access synchronization around GEM buffers.
  - `msm_bo_madvise()`: `MSM_MADV_WILLNEED`/`DONTNEED` with kernel-version gate `FD_VERSION_MADVISE`.
  - `msm_bo_iova()`: queries `MSM_INFO_IOVA` via `GEM_INFO`.
  - `funcs`: vtable wiring into generic freedreno BO API.
  - `msm_bo_new_handle()`: allocates GEM handle (`DRM_MSM_GEM_NEW`), currently hardcodes `MSM_BO_WC` and ignores input `flags`.
  - `msm_bo_from_handle()`: allocates wrapper object and attaches BO funcs.
- **Dependencies:**
  - DRM ioctls: `DRM_MSM_GEM_INFO`, `CPU_PREP`, `CPU_FINI`, `MADVISE`, `GEM_NEW`.
  - Core freedreno structs/vtables from `msm_priv.h` / `freedreno_priv.h`.
  - Timeout helper `get_abs_timeout()`.
- **Integration role:** Adapter layer between generic freedreno BO APIs and msm DRM ioctl contract; supplies BO behaviors consumed by ringbuffer submit path.
- **Risks/edge cases:**
  - `msm_bo_new_handle()` ignores caller `flags` (`TODO` noted), may limit cacheability/memory policy control.
  - `msm_bo_iova()` does not check ioctl return value before using `req.offset`.
  - `get_abs_timeout()` call uses fixed 5s for CPU prep; long stalls may surface as ioctl failures/timeouts.
- **Study notes:** Track how `msm_bo->presumed` and `idx/current_ring_seqno` are updated elsewhere (not in this file) because reloc emission depends on them.

## `sources/graphics/drm/freedreno/msm/msm_device.c`
- **Purpose:** Creates and destroys MSM backend `fd_device`, binding device-level function table.
- **Important symbols/configuration:**
  - `msm_device_destroy()`: frees backend wrapper.
  - `funcs`: wires `bo_new_handle`, `bo_from_handle`, `pipe_new`, `destroy`.
  - `msm_device_new(int fd)`: allocates `msm_device`, assigns funcs, sets `dev->bo_size = sizeof(struct msm_bo)`.
- **Dependencies:**
  - `msm_bo_*`, `msm_pipe_new` implementations.
  - Generic device abstraction (`fd_device`).
- **Integration role:** Entry point for msm backend instantiation; provides factory hooks used by higher-level freedreno code.
- **Risks/edge cases:**
  - Function argument `fd` is not used directly here; correctness depends on caller having initialized base `fd_device` state elsewhere.
- **Study notes:** Confirm in parent layer where `dev->fd` and `dev->version` are initialized, since this file only supplies backend-specific augmentation.

## `sources/graphics/drm/freedreno/msm/msm_pipe.c`
- **Purpose:** Implements MSM pipe/context operations: param query, fence wait, submitqueue lifecycle, and pipe creation/destruction.
- **Important symbols/configuration:**
  - `query_param()`: ioctl helper for `DRM_MSM_GET_PARAM`.
  - `msm_pipe_get_param()`: maps `enum fd_param_id` to cached fields or live queries (`MAX_FREQ`, `TIMESTAMP`, `NR_RINGS`).
  - `msm_pipe_wait()`: waits on fence with `DRM_MSM_WAIT_FENCE` and absolute timeout.
  - `open_submitqueue()` / `close_submitqueue()`: uses `DRM_MSM_SUBMITQUEUE_NEW/CLOSE` when `FD_VERSION_SUBMIT_QUEUES` is supported; clamps priority to ring count.
  - `msm_pipe_new()`: maps pipe IDs (`FD_PIPE_3D`/`2D`), caches GPU params (`GPU_ID`, `GMEM_SIZE`, `CHIP_ID`), opens submitqueue.
- **Dependencies:**
  - DRM ioctls: `GET_PARAM`, `WAIT_FENCE`, submitqueue ioctls.
  - Device version checks (`fd_device_version`).
  - Ringbuffer creation via `msm_ringbuffer_new`.
- **Integration role:** Owns per-context execution metadata (`queue_id`, cached hw params) used by ringbuffer submit and synchronization paths.
- **Risks/edge cases:**
  - `pipe_id[]` only defines 3D/2D entries; unsupported `enum fd_pipe_id` values could map to zero/default unintentionally.
  - `msm_pipe_get_param()` returns `-1` on unknown param without errno semantics.
  - Failure during init falls through `fd_pipe_del(pipe)` path; relies on destroy handlers tolerating partial init.
- **Study notes:** Compare with newer kernels for additional params/queues behavior; this code already has compatibility branching by `dev->version`.

## `sources/graphics/drm/freedreno/msm/msm_priv.h`
- **Purpose:** Internal msm backend declarations, type casts, helper utilities, and lightweight dynamic-array macros.
- **Important symbols/configuration:**
  - Backend structs: `msm_device`, `msm_pipe`, `msm_bo`.
  - Cast helpers: `to_msm_device`, `to_msm_pipe`, `to_msm_bo`.
  - Public internal constructors: `msm_device_new`, `msm_pipe_new`, `msm_ringbuffer_new`, `msm_bo_new_handle`, `msm_bo_from_handle`.
  - `get_abs_timeout()`: builds absolute monotonic timeout for DRM timespec.
  - Growable array helpers: `grow()`, `DECLARE_ARRAY`, `APPEND`.
  - `msm_pipe::suballoc_ring`: key for streaming stateobj suballocation strategy.
  - `msm_bo` tracking fields: `offset`, `presumed`, `current_ring_seqno`, `idx`.
- **Dependencies:**
  - `freedreno_priv.h`, `msm_drm.h`, libc time/memory.
- **Integration role:** Shared contract across msm source files; centralizes internal state layout that submit/reloc logic depends on.
- **Risks/edge cases:**
  - `get_abs_timeout()` does not normalize `tv_nsec` overflow beyond `1e9`.
  - `grow()` does not handle `realloc` failure explicitly (callers may receive `NULL` and continue if unchecked).
- **Study notes:** The array macros are heavily used in submit table construction; follow all `APPEND` callsites for OOM/error-path robustness.

## `sources/graphics/drm/freedreno/msm/msm_ringbuffer.c`
- **Purpose:** Core command submission engine for msm backend: command-buffer chunking, BO/reloc tracking, submit ioctl assembly, and flush/reset lifecycle.
- **Important symbols/configuration:**
  - `struct msm_cmd`: one physical cmd buffer + reloc table + submit linkage state.
  - `struct msm_ringbuffer`: logical ring with global submit tables (`bos`, `cmds`), command list, hash tables (`bo_table`, `cmd_table`), growable/suballoc state.
  - `ring_cmd_new()` / `ring_cmd_del()`: physical command BO allocation/reuse and cleanup.
  - `bo2idx()` + `append_bo()`: deduplicates BOs into submit BO table; sets read/write flags.
  - `get_cmd()`: ensures submit CMD table entry per target cmd buffer, with dedup for reusable objects.
  - `msm_ringbuffer_emit_reloc()`: writes presumed GPU address into stream and records reloc; emits high-part reloc for `gpu_id >= 500`.
  - `msm_ringbuffer_emit_reloc_ring()`: IB emission to target ring cmd chunk and ref management for state objects.
  - `msm_ringbuffer_flush()`: finalizes cmd, patches reloc tables (including stateobj remap), calls `DRM_MSM_GEM_SUBMIT`, updates timestamps/fence fd, then resets tracking.
  - `flush_reset()`: clears per-submit tables, hash maps, references, and command state.
- **Dependencies:**
  - DRM submit ABI types/ioctl: `drm_msm_gem_submit*`, `DRM_MSM_GEM_SUBMIT`.
  - Freedreno ringbuffer/BO APIs, list utilities, atomic/refcount helpers.
  - Hash table API (`drmHash*`) and global `idx_lock`.
- **Integration role:** Bridges high-level command emission to kernel submit ABI; central for correctness of synchronization, reloc fixups, and object lifetime across reusable state objects and growable streams.
- **Risks/edge cases:**
  - Concurrency: `idx_lock` protects BO index cache updates, but broader ring structures are not generally thread-safe (assumes per-pipe/thread usage model from comments).
  - Relies on `presumed` addresses for stream patching; stale assumptions can require kernel reloc fixup behavior.
  - `flush_reset()`/object refs are subtle; misuse can leak or prematurely drop stateobj/ring refs.
  - OOM paths around dynamic `APPEND`/malloc may propagate partial state; cleanup correctness is critical.
  - Debug dump on submit failure is helpful but runtime fallback/recovery is minimal.
- **Study notes:** Focus on three data planes when reasoning about bugs: physical cmd buffers (`cmd_list`), submit shadow tables (`submit.*`), and object references/hash dedup. Most complexity comes from keeping these consistent across reusable state objects and growable command streams.

