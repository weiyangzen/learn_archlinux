# Research: sources/graphics/mesa/src/gallium/winsys/i915/drm/i915_drm_batchbuffer.c

Source group: `group-021357-66bc1e60e089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/i915/drm/i915_drm_batchbuffer.c`
- **Purpose**: Implements i915 Gallium batchbuffer lifecycle: create/reset, relocation emission, aperture validation, flush/submit, and rollback points for command emission.
- **Important symbols/config**:
  - `struct i915_drm_batchbuffer` wraps `i915_winsys_batchbuffer` + backing `drm_intel_bo`.
  - `BATCH_RESERVED` keeps tail room (for end/noop).
  - `i915_drm_batchbuffer_reloc()` maps `i915_winsys_buffer_usage` to GEM domains and emits reloc (`*_fence` vs normal).
  - `i915_drm_batchbuffer_flush()` appends `MI_BATCH_BUFFER_END`, alignment `MI_NOOP`, uploads with `drm_intel_bo_subdata`, executes with `drm_intel_bo_exec`, optional throttle/dumps/fence creation.
- **Dependencies**: `i915_drm_winsys.h`, libdrm intel bufmgr (`drm_intel_bo_*`), GEM throttle ioctl, `i915_dump_batchbuffer`.
- **Integration role**: Wired into winsys vtable via `i915_drm_winsys_init_batchbuffer_functions`; called by higher Gallium i915 driver for command stream submission.
- **Risks/edge cases**:
  - Allocation failures (`drm_intel_bo_alloc`, `MALLOC`) are not robustly handled after reset/create.
  - Uses client-side shadow map + full `subdata` upload each flush (CPU overhead).
  - `INTEL_DEFAULT_RELOCS` / `INTEL_MAX_RELOCS` currently unused (possible dead config drift).
- **Study notes**: Track call chain from draw path to `batchbuffer_flush`; verify how `emit_start`/`emit_restart` are used for fallback/retry paths.

---

### `sources/graphics/mesa/src/gallium/winsys/i915/drm/i915_drm_buffer.c`
- **Purpose**: Implements winsys buffer object API: allocate/import/export/map/write/destroy/busy queries.
- **Important symbols/config**:
  - `i915_drm_type_to_name()` tags BO allocations for debug visibility.
  - `buffer_create_tiled()` negotiates pitch/tiling through `drm_intel_bo_alloc_tiled`.
  - `buffer_from_handle()` supports `WINSYS_HANDLE_TYPE_SHARED` (flink name) and `WINSYS_HANDLE_TYPE_FD` (prime fd import).
  - `buffer_get_handle()` exports to SHARED/KMS/FD.
  - `buffer_map()` uses GTT map/unmap with `map_count` refcounting.
- **Dependencies**: Gallium winsys handle types, libdrm_intel BO import/export/map APIs, i915 winsys structs.
- **Integration role**: Installed into winsys vtable; central memory object bridge between Gallium resources and kernel GEM BOs.
- **Risks/edge cases**:
  - `write` flag in `buffer_map()` ignored (always GTT map).
  - In `buffer_from_handle()`, `flinked=true` is set even for FD import; cached `flink` value may not be a valid flink name if later exported as SHARED.
  - Limited validation for imported dimensions/size assumptions (`height * stride`).
- **Study notes**: Compare SHARED vs PRIME ownership semantics; verify whether imported-FD buffers are expected to re-export as flink in this code path.

---

### `sources/graphics/mesa/src/gallium/winsys/i915/drm/i915_drm_fence.c`
- **Purpose**: Emulates fences on GEM by tracking a submitted BO and polling/waiting on BO busy state.
- **Important symbols/config**:
  - `struct i915_drm_fence { pipe_reference reference; drm_intel_bo *bo; }`
  - `i915_drm_fence_create()` refs BO (or NULL means already complete).
  - `fence_signalled()` returns `!drm_intel_bo_busy`.
  - `fence_finish()` waits and then drops BO ref, marking completion.
- **Dependencies**: `pipe_reference` utilities, libdrm_intel busy/wait/ref APIs.
- **Integration role**: Winsys fence vtable used by batch flush path and Gallium synchronization.
- **Risks/edge cases**:
  - `i915_drm_fence_reference()` dereferences `f->reference` unconditionally; if caller passes `fence == NULL`, this is unsafe.
  - Lifetime model is BO-based, not native timeline/syncobj; limited expressiveness.
- **Study notes**: Inspect actual callsites for `fence_reference(..., NULL)` behavior and whether surrounding framework guarantees non-NULL replacement fence.

---

### `sources/graphics/mesa/src/gallium/winsys/i915/drm/i915_drm_public.h`
- **Purpose**: Minimal public entrypoint declaration for creating this winsys backend.
- **Important symbols/config**: `struct i915_winsys * i915_drm_winsys_create(int drmFD);`
- **Dependencies**: Forward declaration only; consumers need i915 winsys interface definitions elsewhere.
- **Integration role**: External creation API used by driver initialization/bootstrap code.
- **Risks/edge cases**: No versioning/capability contract in this header; ABI expectations are implicit.
- **Study notes**: Locate caller(s) to understand when fd ownership and lifetime transfer happen.

---

### `sources/graphics/mesa/src/gallium/winsys/i915/drm/i915_drm_winsys.c`
- **Purpose**: Constructs/destroys i915 DRM winsys object, initializes function tables, bufmgr, and debug runtime flags.
- **Important symbols/config**:
  - `i915_drm_get_device_id()` via `intel_gem_get_param(I915_PARAM_CHIPSET_ID)`.
  - `i915_drm_aperture_size()` via `DRM_IOCTL_I915_GEM_GET_APERTURE`.
  - `i915_drm_winsys_create()` sets `max_batch_size = 4096`, initializes batch/buffer/fence ops, creates GEM bufmgr, enables reuse and fenced relocs.
  - Debug env options: `I915_DUMP_CMD`, `I915_DUMP_RAW_FILE`, `I915_NO_HW`.
- **Dependencies**: libdrm ioctl + intel_gem helper, libdrm_intel bufmgr, Mesa debug option helpers.
- **Integration role**: Core glue object for this backend; exposes function pointers consumed across Gallium i915 winsys API.
- **Risks/edge cases**:
  - Hardcoded small batch size may bottleneck throughput.
  - Heavy reliance on asserts for error handling (non-recoverable in debug-off behavior assumptions).
- **Study notes**: Check whether other i915 winsys variants tune batch size dynamically; compare with modern backends’ submission models.

---

### `sources/graphics/mesa/src/gallium/winsys/i915/drm/i915_drm_winsys.h`
- **Purpose**: Internal definitions for i915 DRM winsys, buffer wrapper helpers, and init function prototypes.
- **Important symbols/config**:
  - `struct i915_drm_winsys`: base winsys, debug flags, DRM fd, `max_batch_size`, `gem_manager`.
  - `struct i915_drm_buffer`: debug magic, BO pointer, map tracking, flink caching.
  - Inline casts/helpers: `i915_drm_winsys()`, `i915_drm_buffer()`, `intel_bo()`.
- **Dependencies**: i915 batchbuffer interface, DRM headers, `intel_bufmgr.h`.
- **Integration role**: Shared contract across this directory’s C units; central type bridge between generic winsys and libdrm objects.
- **Risks/edge cases**:
  - `magic` is debug-oriented and not enforced in non-debug flows.
  - Cast helpers assume valid object type discipline by callers.
- **Study notes**: Use this as the anchor when tracing vtable hookups and object ownership across modules.

---

### `sources/graphics/mesa/src/gallium/winsys/i915/drm/meson.build`
- **Purpose**: Build definition for static library `libi915drm`.
- **Important symbols/config**:
  - Sources: `i915_drm_batchbuffer.c`, `i915_drm_buffer.c`, `i915_drm_fence.c`, `i915_drm_winsys.c`.
  - Links: `libintel_common`.
  - Dependencies: `dep_libdrm`, `dep_libdrm_intel`, Intel dev-info/wa generated interfaces, Mesa util.
- **Dependencies**: Meson targets/vars from broader Mesa build graph (`inc_*`, `idep_*`, `dep_*`).
- **Integration role**: Packages this winsys implementation as a static component consumed by Gallium/i915 build.
- **Risks/edge cases**:
  - Static linkage means symbol resolution/order issues must be handled at parent target level.
  - Dependency on `dep_libdrm_intel` ties this code to legacy Intel bufmgr stack.
- **Study notes**: Cross-check where `libi915drm` is linked to understand runtime reach and whether this backend is optional per platform config.

