# Research: sources/graphics/mesa/src/gallium/winsys/virgl/drm/virgl_drm_public.h

Source group: `group-021378-fa917053ce9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/winsys/virgl/drm/meson.build`
- **Purpose**: Builds `libvirgldrm` as a static Gallium winsys library from `virgl_drm_winsys.c`.
- **Important config**: `gnu_symbol_visibility : 'hidden'` keeps symbols local unless explicitly exported, reducing ABI leakage.
- **Dependencies**: `dep_libdrm`, `dep_libvirglcommon`, Mesa util (`idep_mesautil`), NIR headers (`idep_nir_headers`), and broad include roots (`inc_gallium*`, `inc_virtio`, etc.).
- **Integration role**: Packaging boundary for the DRM-backed virgl winsys implementation; consumed by virgl Gallium driver path.
- **Risks**: Static-only build means link-time composition controls visibility/duplication; dependency drift in libdrm/virtio headers can break ioctl struct expectations.
- **Study notes**: Track where this static lib is linked into final drivers to understand runtime entrypoints and symbol ownership.

### FILE: `sources/graphics/mesa/src/gallium/winsys/virgl/drm/virgl_drm_public.h`
- **Purpose**: Minimal public API for creating a virgl DRM-backed `pipe_screen`.
- **Important symbols**: `virgl_drm_screen_create(int fd, const struct pipe_screen_config *config)`.
- **Dependencies**: Forward-declares `struct pipe_screen`; relies on Gallium `pipe_screen_config` type being visible to includers.
- **Integration role**: External entrypoint used by frontend/loader code to instantiate a screen from a DRM fd.
- **Risks**: Very thin API surface means lifecycle semantics (fd duplication, shared screen caching, destroy behavior) are implicit and must be understood from implementation.
- **Study notes**: Pair this with `virgl_drm_screen_create` implementation to document ownership/refcount rules for `fd` and `pipe_screen`.

### FILE: `sources/graphics/mesa/src/gallium/winsys/virgl/drm/virgl_drm_winsys.c`
- **Purpose**: Full DRM winsys backend for virgl: resource creation/import/export, command submission, fencing, capability query, winsys/screen lifecycle.
- **Important symbols/configuration**:
  - Resource lifetime/cache: `virgl_hw_res_destroy`, `virgl_drm_resource_reference`, `virgl_resource_cache_*`.
  - Resource creation paths: `virgl_drm_winsys_resource_create` (legacy), `*_create_blob` (blob/coherent map flags).
  - Transfer ioctls: `DRM_IOCTL_VIRTGPU_TRANSFER_TO_HOST/FROM_HOST`, with `use_explicit_stride()` gate for blob guest resources.
  - Import/export: `virgl_drm_winsys_resource_create_handle`, `*_get_handle`, `*_set_type`.
  - Command flow: cmd buffer alloc/add-res/submit/clear via `DRM_IOCTL_VIRTGPU_EXECBUFFER`.
  - Fence flow: sync-file fences (`supports_fences`) plus legacy busy-resource fallback.
  - Device/feature params: `params[]` filled via `DRM_IOCTL_VIRTGPU_GETPARAM`; context init via `DRM_IOCTL_VIRTGPU_CONTEXT_INIT`.
  - Screen sharing: global `fd_tab` + `virgl_screen_mutex`; `virgl_drm_screen_create` deduplicates by file description.
- **Dependencies**: libdrm (`xf86drm.h`, virtgpu uapi ioctls), libsync (`sync_wait`, `sync_accumulate`), Mesa util atomics/mutex/hash/table/mmap/time, virgl protocol and screen APIs.
- **Integration role**: Core adapter between Gallium virgl frontend and kernel virtgpu DRM; wires all `virgl_winsys` function pointers.
- **Risks**:
  - Concurrency-sensitive lifetime handling (`needed_references`, weak hash pointers, unlocked ref transitions) is intentionally complex; regression risk is high around double-free/use-after-free.
  - Kernel/userspace ABI assumptions around ioctl params/capsets/versions can fail silently across mixed stacks.
  - Handle import/export cache coherence depends on hash tables keyed by GEM/flink/prime handle behavior.
  - Legacy fence emulation uses resource busy polling and timing loops; may behave poorly under hangs/slow GPUs.
- **Study notes**:
  - Read in three passes: lifecycle+locking, submission+fence path, then import/export/type-setting path.
  - Map each ioctl call to required preconditions and postconditions.
  - Verify how `supports_coherent` and blob flags influence higher-level mapping behavior.

### FILE: `sources/graphics/mesa/src/gallium/winsys/virgl/drm/virgl_drm_winsys.h`
- **Purpose**: Internal data model and casts for virgl DRM winsys implementation.
- **Important symbols/configuration**:
  - `struct virgl_hw_res`: resource metadata, refcounting fields, busy/external flags, blob memory type, cache entry.
  - `enum param_id` + `struct param params[]`: virtgpu feature-parameter registry.
  - `struct virgl_drm_winsys`: base winsys vtable carrier + fd/cache/mutex/hash state.
  - `struct virgl_drm_fence`, `struct virgl_drm_cmd_buf`: fence and command-buffer runtime state.
  - Inline cast helpers: `virgl_drm_winsys()`, `virgl_drm_fence()`, `virgl_drm_cmd_buf()`.
- **Dependencies**: Gallium/pipe types, Mesa thread/list utilities, virgl winsys and resource-cache headers.
- **Integration role**: Shared contract between implementation units for state layout and parameter plumbing.
- **Risks**:
  - `params[]` is defined in the header (not `extern`), which is safe only if included in a single C translation unit as intended; broader inclusion would risk multiple-definition link errors.
  - Several fields (`external`, `maybe_busy`) are atomic-int style usage but plain `int` members; correctness depends on atomic access discipline in C file.
- **Study notes**:
  - Treat this header as implementation-private; confirm include graph to ensure single-definition assumptions hold.
  - Document invariants for `virgl_hw_res` fields (`needed_references`, `maybe_untyped`, `num_cs_references`) before modifying lifetime logic.

