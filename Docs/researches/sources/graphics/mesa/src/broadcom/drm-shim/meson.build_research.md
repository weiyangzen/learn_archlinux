# Research: sources/graphics/mesa/src/broadcom/drm-shim/meson.build

Source group: `group-020820-22216796073a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/broadcom/drm-shim/README.md`

- **Purpose**
  - Documents two Broadcom DRM shim backends (`v3d_noop`, `vc4_noop`) intended to make `shader-db` runs possible without real GPU execution.
  - Clarifies that submit ioctls are intentionally stubbed to no-op.

- **Important symbols/configuration**
  - `MESA_LOADER_DRIVER_OVERRIDE=v3d` or `vc4` selects Mesa driver path.
  - `LD_PRELOAD=$prefix/lib/libv3d_noop_drm_shim.so` / `libvc4_noop_drm_shim.so` injects shim library.
  - Declared emulated device profiles: V3D 4.2 and VC4 2.1.

- **Dependencies**
  - Runtime dependency on dynamic loader preloading and Mesa loader override behavior.
  - Implicit dependency on built shared shim libraries.

- **Integration role**
  - Entry-point usage contract for developers/test infra; ties build artifacts to execution-time environment setup.

- **Risks**
  - Easy misconfiguration if env vars are partially set.
  - Results can be misinterpreted as hardware-backed correctness/perf since execution is stubbed.

- **Study notes**
  - Keep this mental model: “API surface emulation for compiler/shader tooling,” not rendering validation.

---

### FILE: `sources/graphics/mesa/src/broadcom/drm-shim/meson.build`

- **Purpose**
  - Builds and installs two shared libraries: `vc4_noop_drm_shim` and `v3d_noop_drm_shim`.

- **Important symbols/configuration**
  - `shared_library(...)` targets from `vc4_noop.c` and `v3d_noop.c`.
  - `include_directories: [inc_include, inc_src]`.
  - `dependencies: dep_drm_shim`.
  - `gnu_symbol_visibility: 'hidden'` limits exported symbols.
  - `install: true` makes artifacts available for preload-based runtime use.

- **Dependencies**
  - Build-time dependency on Meson setup variables (`inc_include`, `inc_src`, `dep_drm_shim`) provided by parent build files.

- **Integration role**
  - Connects shim source implementations to deployable `.so` artifacts referenced by README preload instructions.

- **Risks**
  - If dependency wiring or include vars change upstream, shim targets may silently break at build stage.
  - Hidden visibility can cause runtime init symbol issues if expected entry points are not explicitly exported (worth verifying in broader shim framework).

- **Study notes**
  - Confirm where `dep_drm_shim` is defined and how symbol export is handled for `drm_shim_driver_init`.

---

### FILE: `sources/graphics/mesa/src/broadcom/drm-shim/v3d_noop.c`

- **Purpose**
  - Implements a minimal fake V3D DRM backend for shimmed environments, enough for tooling like shader-db.
  - No real GPU submission; submit/wait paths are no-ops.

- **Important symbols/configuration**
  - `drm_shim_driver_prefers_first_render_node = true`.
  - `struct v3d_bo { struct shim_bo base; uint32_t offset; }` tracks BO plus fake GPU offset.
  - Global device state: `v3d.next_offset` initialized to `0x1000`.
  - IOCTL handlers:
    - No-op: `DRM_V3D_SUBMIT_CL`, `DRM_V3D_SUBMIT_TFU`, `DRM_V3D_WAIT_BO`.
    - BO lifecycle: `v3d_ioctl_create_bo`, `v3d_ioctl_get_bo_offset`, `v3d_ioctl_mmap_bo`.
    - Capability/ID emulation: `v3d_ioctl_get_param` with `v3d42_reg_map` and `SUPPORTS_*` flags set to `1`.
  - `drm_shim_driver_init()` sets:
    - `shim_device.bus_type = DRM_BUS_PLATFORM`
    - `shim_device.driver_name = "v3d"`
    - ioctl table/count
    - fake uevent override with `brcm,2711-v3d`.

- **Dependencies**
  - UAPI: `drm-uapi/v3d_drm.h`.
  - Shim core: `drm-shim/drm_shim.h` (`shim_fd`, `shim_bo`, handle lookup/mmap/override helpers).
  - Logging: `util/log.h` (`mesa_loge`).
  - libc + ioctl headers.

- **Integration role**
  - Presents just enough kernel-driver-like behavior for Mesa V3D userspace paths to initialize, allocate BOs, query params, and mmap buffers in a non-hardware run.

- **Risks**
  - `calloc` return values are not checked before dereference.
  - Unknown params return `-1`; callers assuming full param coverage may fail.
  - Offset growth relies on `assert` overflow guard (debug-time behavior); non-assert builds may reduce protection.
  - Submit no-op means no execution/ordering semantics are validated.

- **Study notes**
  - Focus on which queried params gate driver feature enablement; these constants determine which compiler/runtime paths shader-db exercises.

---

### FILE: `sources/graphics/mesa/src/broadcom/drm-shim/vc4_noop.c`

- **Purpose**
  - Implements a minimal fake VC4 DRM backend for non-executing shader-db/tooling workflows.

- **Important symbols/configuration**
  - `drm_shim_driver_prefers_first_render_node = true`.
  - IOCTL handlers:
    - BO creation: `vc4_ioctl_create_bo`, `vc4_ioctl_create_shader_bo`.
    - mmap: `vc4_ioctl_mmap_bo`.
    - params: `vc4_ioctl_get_param` with:
      - `param_map` values for `DRM_VC4_PARAM_V3D_IDENT0/1`.
      - feature toggles: several `SUPPORTS_* = 1`; `MADVISE`/`PERFMON = 0`.
    - no-op: `DRM_VC4_GET_TILING`, `DRM_VC4_LABEL_BO`.
  - `drm_shim_driver_init()` sets platform bus, driver name `"vc4"`, ioctl dispatch table, and uevent override `brcm,7278-vc4`.

- **Dependencies**
  - UAPI: `drm-uapi/vc4_drm.h`.
  - Shim helpers: `drm-shim/drm_shim.h`.
  - Logging: `util/log.h`.
  - libc/ioctl headers.

- **Integration role**
  - Allows VC4 userspace init and buffer interactions to proceed under shim while bypassing real kernel/hardware execution.

- **Risks**
  - `calloc` results are unchecked.
  - Param coverage is intentionally partial; unknown params hard-fail with `-1`.
  - No-op paths can mask runtime issues tied to tiling/labeling or execution behavior.

- **Study notes**
  - Compare VC4 vs V3D capability flags to understand divergent code paths in Mesa tests and why certain features are explicitly off (`PERFMON`, `MADVISE`).

