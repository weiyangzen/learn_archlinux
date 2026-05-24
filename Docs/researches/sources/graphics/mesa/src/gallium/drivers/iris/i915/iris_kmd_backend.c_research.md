# Research: sources/graphics/mesa/src/gallium/drivers/iris/i915/iris_kmd_backend.c

Source group: `group-021052-8406e7908db0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/iris/i915/iris_batch.c`

- **Purpose:** i915-specific hardware-context lifecycle for Iris batches: create/init per-batch or multi-engine contexts, set priority/VM/protection policy, recover by replacing contexts after reset, and destroy kernel contexts safely.
- **Important symbols/configuration:**
  - `iris_context_priority_to_i915_priority`, `context_set_priority`: maps Iris priority enum to `I915_CONTEXT_PARAM_PRIORITY`.
  - `iris_create_hw_context`: creates protected/non-protected context; protected path waits on `I915_PARAM_PXP_STATUS`.
  - `iris_hw_context_set_unrecoverable`: sets `I915_CONTEXT_PARAM_RECOVERABLE=false` to force userspace-driven recovery after hangs.
  - `iris_create_engines_context` / `iris_init_engines_context`: creates one context with engine map (`RENDER/COMPUTE/COPY`) via `intel_gem_create_context_engines`.
  - `iris_i915_replace_batch`: reset recovery path; recreates context(s) and calls `iris_lost_context_state`.
- **Dependencies:** Iris core (`iris_batch.h`, `iris_context.h`, `iris_screen`), i915 GEM helpers (`intel_gem_*`), i915 UAPI constants (`I915_EXEC_*`, context params), engine query helpers.
- **Integration role:** Bridge layer between generic Iris batch management and i915 context model; decides single shared engines-context vs per-batch contexts and preserves driver invariants after GPU reset.
- **Risks/edge cases:**
  - Context-create failures (PXP readiness timeout, engine query/create failure) trigger fallback paths; correctness depends on callers handling false/0 returns.
  - Shared engines context destruction is guarded by “first batch only”; misuse could leak/double-destroy.
  - Unrecoverable mode avoids repeated hangs but guarantees lost-context handling burden in userspace.
- **Study notes:** Focus on reset semantics and why incremental state emission requires hard context replacement; trace `has_engines_context` branching and `exec_flags` meaning (`I915_EXEC_RENDER/BLT` vs engine index in engines-context mode).

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/iris/i915/iris_batch.h`

- **Purpose:** Public i915 batch backend interface for Iris.
- **Important symbols/configuration:** Declares `iris_i915_init_batches`, `iris_i915_replace_batch`, `iris_i915_destroy_batch`.
- **Dependencies:** Forward declarations of `iris_batch` and `iris_context`; no heavy includes.
- **Integration role:** Contract used by higher-level Iris code to initialize, recover, and tear down i915-backed batch contexts.
- **Risks/edge cases:** Minimal; behavior/risk is in implementation.
- **Study notes:** Use as entry-point map into `iris_batch.c` lifecycle functions.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/iris/i915/iris_bufmgr.c`

- **Purpose:** i915 GEM-specific buffer-manager helpers: busy/wait status, global VM init, tiling get/set, tiling-to-modifier conversion.
- **Important symbols/configuration:**
  - `iris_i915_bo_busy_gem` -> `DRM_IOCTL_I915_GEM_BUSY`.
  - `iris_i915_bo_wait_gem` -> `DRM_IOCTL_I915_GEM_WAIT` with ns timeout.
  - `iris_i915_init_global_vm` reads `I915_CONTEXT_PARAM_VM` from context 0.
  - `iris_i915_bo_get_tiling` / `iris_i915_bo_set_tiling` manage i915 tiling UAPI.
  - `iris_i915_tiling_to_modifier` maps `I915_TILING_*` to DRM modifiers.
- **Dependencies:** `intel_ioctl`/GEM helpers, `drm-uapi/i915_drm.h`, ISL surf tiling conversion.
- **Integration role:** Supplies low-level GEM operations used by generic Iris BO management and KMS/format interoperability.
- **Risks/edge cases:**
  - `GEM_SET_TILING` ioctl quirks noted; custom handling avoids input clobber issues.
  - Modifier map only covers NONE/X/Y; unexpected tiling values rely on assert.
- **Study notes:** Good file to understand legacy i915 tiling path and interaction between BO metadata and DRM format modifiers.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/iris/i915/iris_bufmgr.h`

- **Purpose:** Header exposing i915 bufmgr helper API.
- **Important symbols/configuration:** Prototypes for BO busy/wait/tiling ops, tiling->modifier mapping, global VM init.
- **Dependencies:** `isl/isl.h` for `isl_surf`; forward decls for `iris_bo`, `iris_bufmgr`.
- **Integration role:** Thin ABI boundary so generic Iris bufmgr can call i915-specific primitives.
- **Risks/edge cases:** None in header itself.
- **Study notes:** Cross-reference each prototype with implementation here and backend vtable wiring in `iris_kmd_backend.c`.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/iris/i915/iris_kmd_backend.c`

- **Purpose:** Concrete i915 implementation of the Iris KMD backend vtable: BO creation/mapping/caching/madvise, batch submit/reset checks, and close/bind stubs.
- **Important symbols/configuration:**
  - `i915_gem_create`: chooses legacy `GEM_CREATE` vs `GEM_CREATE_EXT` with memory regions, optional protected content, optional PAT, and CPU-access flag policy.
  - `i915_gem_mmap_offset` / `i915_gem_mmap_legacy`: mapping path split by `has_mmap_offset`; enforces mmap mode assumptions for local/system memory.
  - `i915_batch_submit`: builds deduplicated execobject validation list, sets `EXEC_OBJECT_*` flags, submits via `execbuffer2` with `I915_EXEC_NO_RELOC` and context id.
  - `i915_batch_check_for_reset`: interprets `DRM_IOCTL_I915_GET_RESET_STATS`.
  - `i915_get_backend`: publishes function-pointer table used by Iris core.
- **Dependencies:** i915 DRM UAPI structs/ioctls, Intel GEM utilities, Iris batch/bufmgr/context internals, util mutex/dynarray/bitset helpers.
- **Integration role:** Main adapter between Iris generic memory+submission flow and i915 kernel interfaces; this is where BO policy and execbuf semantics are finalized.
- **Risks/edge cases:**
  - Submission path is concurrency-sensitive (`bo_deps_lock`, fence arrays, BO dedup/indexing correctness).
  - Incorrect `EXEC_OBJECT_WRITE` or offsets can violate `NO_RELOC` assumptions and cause GPU faults.
  - Local-memory mapping/cache behavior is platform-specific; asserts document required invariants.
  - `gem_vm_bind/unbind` are no-ops on i915 (by design), so binding semantics rely on execbuf list correctness.
- **Study notes:** Prioritize studying `i915_batch_submit` end-to-end (validation list construction, flags, fence wiring) and `i915_gem_create` extension chaining, since they encode most performance/correctness policy.

