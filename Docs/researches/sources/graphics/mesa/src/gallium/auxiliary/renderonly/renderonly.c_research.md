# Research: sources/graphics/mesa/src/gallium/auxiliary/renderonly/renderonly.c

Source group: `group-020992-d2b84842272f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/renderonly/renderonly.c`

- **Purpose**: Implements the core lifecycle for `renderonly_scanout` objects, covering creation paths and destruction for scanout-compatible backing buffers.
- **Important symbols / behavior**:
  - `renderonly_scanout_destroy(...)`: refcounted teardown; uses `bo_map_lock` and a second refcount check before `DRM_IOCTL_MODE_DESTROY_DUMB` to avoid races.
  - `renderonly_create_kms_dumb_buffer_for_resource(...)`: allocates a KMS dumb buffer (`DRM_IOCTL_MODE_CREATE_DUMB`), stores metadata (`handle`, `stride`), initializes refcount, optionally exports PRIME FD via `drmPrimeHandleToFD`.
  - `renderonly_create_gpu_import_for_resource(...)`: exports resource FD from Gallium screen (`resource_get_handle` with `PIPE_HANDLE_USAGE_FRAMEBUFFER_WRITE`), imports into KMS fd (`drmPrimeFDToHandle`), maps to `renderonly_scanout`, bumps refcount.
- **Dependencies**:
  - DRM UAPI/libdrm: `drmIoctl`, `drmPrimeHandleToFD`, `drmPrimeFDToHandle`, dumb buffer ioctls.
  - Gallium interfaces: `pipe_resource`, `pipe_screen::resource_get_handle`, `winsys_handle`.
  - Mesa utils: atomics (`p_atomic_*`), mutex (`simple_mtx_*`), sparse map (`util_sparse_array_get`), format bit-size (`util_format_get_blocksizebits`).
- **Integration role**:
  - Bridges GPU-side resources and scanout/KMS-visible handles.
  - Maintains per-handle scanout state in `ro->bo_map` so drivers can later expose KMS handles safely.
- **Risks / edge cases**:
  - Correctness depends on consistent refcount discipline across callers.
  - Error path resets `scanout` with `memset`; safe only if object has no hidden ownership outside this contract.
  - Uses `stderr` logging only; callers get `NULL` without structured error codes.
  - KMS fd validity check exists in destroy path (`ro->kms_fd != -1`), but create paths assume usable `kms_fd`.
- **Study notes**:
  - The lock+recheck pattern in destroy is a key race-avoidance mechanism.
  - Two creation strategies exist: native dumb allocation vs. import of existing GPU resource.
  - `out_handle` semantics differ by path: KMS dumb path may return PRIME FD, import path consumes driver-exported FD internally.

### `sources/graphics/mesa/src/gallium/auxiliary/renderonly/renderonly.h`

- **Purpose**: Declares renderonly data structures and API contract used by Gallium drivers to manage scanout resources when render and display devices differ.
- **Important symbols / configuration**:
  - `struct renderonly_scanout`: minimal metadata (`handle`, `stride`, `refcnt`).
  - `struct renderonly`:
    - function pointers: `create_for_resource`, `destroy`.
    - file descriptors: `kms_fd`, `gpu_fd`.
    - synchronization/state: `bo_map_lock`, `bo_map`.
  - Inline helpers:
    - `renderonly_scanout_for_resource(...)` delegates to backend create function.
    - `renderonly_get_handle(...)` only serves `WINSYS_HANDLE_TYPE_KMS` and returns stored handle/stride.
  - Public creation APIs:
    - `renderonly_create_kms_dumb_buffer_for_resource(...)`
    - `renderonly_create_gpu_import_for_resource(...)`
- **Dependencies**:
  - Gallium frontend/core headers (`drm_driver.h`, `p_state.h`).
  - Mesa utilities (`simple_mtx`, `sparse_array`).
- **Integration role**:
  - Provides the driver-facing rules for resource lifecycle:
    - create scanout companion for `PIPE_BIND_SCANOUT`,
    - best-effort import on `resource_from_handle`,
    - always use `renderonly_get_handle` for KMS handle requests,
    - implement required params (`STRIDE`, `OFFSET`, `MODIFIER`).
  - Encodes ABI expectations between driver resource structs and renderonly helper.
- **Risks / edge cases**:
  - Contract-heavy API: misuse (e.g., returning native GEM handle instead of renderonly KMS handle) can break cross-FD validity.
  - `renderonly_get_handle` hard-asserts KMS type; callers must preconfigure `handle->type`.
  - API assumes drivers honor “MUST NOT fail” guidance for import failures, which can be easy to violate.
- **Study notes**:
  - Header comments are effectively normative behavior requirements for Gallium driver integration.
  - `renderonly_scanout` intentionally stores only scanout-facing metadata, not full BO ownership state.

