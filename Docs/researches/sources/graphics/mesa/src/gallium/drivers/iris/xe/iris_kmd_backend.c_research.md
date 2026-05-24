# Research: sources/graphics/mesa/src/gallium/drivers/iris/xe/iris_kmd_backend.c

Source group: `group-021053-faafd54082e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/iris/xe/iris_batch.c`

- **Purpose**
  - Xe-specific batch/exec-queue lifecycle for Iris: create queues per batch type, map engine classes, wait idle on teardown, and replace queues after context loss/reset scenarios.

- **Important symbols/configuration**
  - `iris_context_priority_to_drm_sched_priority(...)`: maps Iris context priority to DRM scheduler priority.
  - `iris_xe_init_batch(...)`: builds `drm_xe_exec_queue_create`, sets priority extension, optionally sets PXP property, retries on `EBUSY` for protected queues.
  - `iris_xe_map_intel_engine_class(...)`: maps Iris batch slots to Xe engine classes (`RENDER`, `COPY`, optional `COMPUTE` when supported).
  - `iris_xe_wait_exec_queue_idle(...)`: gets syncobj for queue idle and waits with `DRM_IOCTL_SYNCOBJ_WAIT`.
  - `iris_xe_replace_batch(...)`: creates a new exec queue, destroys old one, then calls `iris_lost_context_state(batch)`.

- **Dependencies / integration role**
  - Depends on Iris core (`iris_batch.h`, `iris_context.h`, `iris_screen.h`) plus Xe helpers/UAPI (`intel_engine_get_info`, `intel_xe_gem_add_ext`, queue/syncobj ioctls).
  - Integrates with context initialization/destruction flow (`iris_xe_init_batches`, `iris_xe_destroy_batch`) and reset recovery (`iris_xe_replace_batch`).

- **Risks / edge cases**
  - Heavy reliance on `assert` for critical failures (`init`, destroy, waits); non-assert builds may not enforce recovery behavior.
  - Protected queue support has TODO note; behavior may be incomplete beyond queue property setup.
  - Queue replacement destroys old queue without explicit idle wait in this function (contrast with full destroy path).

- **Study notes**
  - Trace where `batch->xe.exec_queue_id` is consumed during submit.
  - Verify how `iris_batch_is_banned(...)` and reset handling propagate to higher-level recovery.
  - Cross-check protected-context expectations against other Iris Xe files.

---

### `sources/graphics/mesa/src/gallium/drivers/iris/xe/iris_batch.h`

- **Purpose**
  - Public Xe batch API surface for Iris context/batch management.

- **Important symbols/configuration**
  - Declares:
    - `iris_xe_init_batches(struct iris_context *ice)`
    - `iris_xe_replace_batch(struct iris_batch *batch)`
    - `iris_xe_destroy_batch(struct iris_batch *batch)`

- **Dependencies / integration role**
  - Minimal forward declarations (`iris_batch`, `iris_context`), consumed by Iris core/KMD selection paths.

- **Risks / edge cases**
  - Header-only API; no guards beyond `#pragma once`. Correctness depends entirely on implementation contracts in `iris_batch.c`.

- **Study notes**
  - Locate call sites in generic Iris batch/context code to understand when replacement vs destruction is triggered.

---

### `sources/graphics/mesa/src/gallium/drivers/iris/xe/iris_bufmgr.c`

- **Purpose**
  - Xe-specific global VM lifecycle for Iris buffer manager.

- **Important symbols/configuration**
  - `iris_xe_init_global_vm(...)`: creates VM with `DRM_XE_VM_CREATE_FLAG_SCRATCH_PAGE`.
  - `iris_xe_destroy_global_vm(...)`: destroys VM using stored global VM ID.

- **Dependencies / integration role**
  - Uses `intel_ioctl`, Xe VM UAPI structs (`drm_xe_vm_create/destroy`), and bufmgr accessors for FD / VM ID.
  - Provides foundational VM context required by Xe BO bind and exec-queue creation paths elsewhere.

- **Risks / edge cases**
  - Straight pass/fail booleans; no retry/backoff or richer diagnostics on ioctl failures.

- **Study notes**
  - Check where global VM ID is stored/initialized in generic `iris_bufmgr` and how teardown ordering is enforced.

---

### `sources/graphics/mesa/src/gallium/drivers/iris/xe/iris_bufmgr.h`

- **Purpose**
  - Xe bufmgr interface declarations for global VM init/destroy.

- **Important symbols/configuration**
  - Declares:
    - `iris_xe_init_global_vm(struct iris_bufmgr *bufmgr, uint32_t *vm_id)`
    - `iris_xe_destroy_global_vm(struct iris_bufmgr *bufmgr)`

- **Dependencies / integration role**
  - Thin declaration layer bridging generic bufmgr code with Xe backend implementation.

- **Risks / edge cases**
  - No explicit ownership/lifetime commentary in header; callers must follow implementation-side assumptions.

- **Study notes**
  - Review generic bufmgr init path to confirm failure handling if VM create fails mid-initialization.

---

### `sources/graphics/mesa/src/gallium/drivers/iris/xe/iris_kmd_backend.c`

- **Purpose**
  - Main Xe KMD backend implementation for Iris BO lifecycle, VM bind/unbind, madvise, reset detection, and batch submit.

- **Important symbols/configuration**
  - `xe_gem_create(...)`:
    - Chooses VM (`0` for shared allocations), placement bits from regions.
    - Sets flags for scanout, visible VRAM, and no-compression hint.
    - Applies PAT-driven CPU caching mode (`WC`/`WB`).
    - Optional protected allocation via PXP extension.
  - `xe_gem_mmap(...)`: obtains mmap offset via ioctl, then `mmap(PROT_READ|PROT_WRITE, MAP_SHARED)`.
  - `xe_gem_vm_bind_op(...)`:
    - Handles map/unmap and userptr map-userptr switch.
    - Uses bind timeline syncobj (`TIMELINE_SYNCOBJ`) and PAT index in bind op.
    - Supports capture dumpable flag and protected bind checks.
  - `xe_bo_madvise(...)`: purgeable-state madvise using Xe VMA attributes.
  - `xe_batch_check_for_reset(...)`: checks exec queue BAN property; marks guilty reset on error or ban.
  - Implicit sync helpers:
    - `iris_implicit_sync_import/export/finish` bridge external BO sync state via syncobj/sync_file.
  - `xe_batch_submit(...)`:
    - Unmaps batch BO, optional debug decode/dumps.
    - Locks `bo_deps_lock`, updates syncobjs, imports implicit sync.
    - Builds sync array (batch fences + bind timeline point), submits `drm_xe_exec`.
    - Exports implicit sync back to external BOs; then marks BOs non-idle and unreferences.
  - `xe_gem_create_userptr(...)`: returns `UINT32_MAX` sentinel to mark userptr BOs as “real” for Iris logic.
  - `xe_get_backend(...)`: vtable wiring into generic Iris backend interface.

- **Dependencies / integration role**
  - Deep integration point between Iris generic BO/batch machinery and Xe UAPI (`GEM_CREATE`, `GEM_MMAP_OFFSET`, `VM_BIND`, `MADVISE`, exec queue properties, exec submit).
  - Relies on many Iris helper abstractions: heap→PAT mapping, bind timeline, syncobj/fence lists, BO import/export state, debug controls.
  - Exposes all callbacks through `struct iris_kmd_backend` for runtime backend selection.

- **Risks / edge cases**
  - `xe_bo_set_caching` is intentionally unsupported and asserts; accidental call is fatal in debug.
  - Error paths in submit are complex (locking + implicit sync + dynamic sync array); correctness depends on all goto branches.
  - Implicit sync import logs to `stderr` for missing `prime_fd`, then continues; may mask dataflow issues.
  - Reset check treats ioctl failure as guilty reset, potentially conservative/over-reporting.
  - Userptr sentinel (`UINT32_MAX`) is a contract assumption that must remain compatible with BO cache/slab logic.

- **Study notes**
  - Follow `iris_kmd_backend` consumers to see exact call ordering for create/bind/submit/unbind/close.
  - Inspect `iris_batch_update_syncobjs`, `iris_batch_fence` semantics, and `intel_bind_timeline_*` to validate sync correctness.
  - Review heap/PAT helpers to understand cache policy and compression interactions across platforms.

