# Research: sources/graphics/mesa/src/freedreno/drm-shim/freedreno_noop.c

Source group: `group-020922-31ac44c08a80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/drm-shim/README.md`
- **Purpose**: Documents the `freedreno_noop` DRM shim backend for `shader-db` workflows, explicitly stating it implements only a minimal MSM interface and stubs submit execution.
- **Important configuration**:
  - Uses `MESA_LOADER_DRIVER_OVERRIDE=msm`.
  - Uses `LD_PRELOAD=$prefix/lib/libfreedreno_noop_drm_shim.so`.
  - Default exposed GPU is `a630`.
  - GPU override via `FD_GPU_ID` (example shown as `307`).
- **Dependencies/assumptions**: Assumes Mesa loader override behavior and preload-based interception are available in runtime environment.
- **Integration role**: Entry-point usage doc tying build artifact (`libfreedreno_noop_drm_shim.so`) to runtime activation for non-executing shader analysis flows.
- **Risks**:
  - README example has a quote typo (`FD_GPU_ID=307"`), which can mislead copy/paste usage.
  - Minimal/noop behavior may be misinterpreted as functional rendering support.
- **Study notes**: Validate README env examples against actual parser behavior in `freedreno_noop.c` (`atoi`-based parsing, strict GPU ID list, abort on unknown ID).

## `sources/graphics/mesa/src/freedreno/drm-shim/freedreno_noop.c`
- **Purpose**: Implements a userspace DRM shim driver for MSM/freedreno that satisfies enough ioctl surface for tooling (not real execution), especially by no-oping submit/fence paths.
- **Important symbols/configuration**:
  - `drm_shim_driver_prefers_first_render_node = true`: render-node preference behavior.
  - `struct msm_device_info` + `device_infos[]`: GPU capability catalog (`gpu_id`, `chip_id`, `gmem_size`) with default first entry (`gpu_id=630`).
  - `msm_driver_get_device_info()`:
    - Reads `FD_GPU_ID` via `os_get_option`.
    - Uses `atoi`; selects matching table entry.
    - On unknown ID, prints supported set and `abort()`.
  - Ioctl handlers:
    - `msm_ioctl_noop`: returns success without action.
    - `msm_ioctl_gem_new`: allocates shim BO, aligns size to 4096, errors on zero/alignment result.
    - `msm_ioctl_gem_info`: supports offset/IOVA queries; some setters accepted but inert.
    - `msm_ioctl_get_param`: returns hardcoded/selected values for many `MSM_PARAM_*`.
    - `msm_ioctl_set_param`: rejects `MSM_PARAM_EN_VM_BIND` with `-1`, otherwise success.
    - `msm_ioctl_gem_madvise`: always `retained = true`.
  - `driver_ioctls[]`: dispatch table wiring MSM ioctl numbers to handlers.
  - `drm_shim_driver_init()`:
    - Sets `shim_device` bus/driver/ioctl table.
    - Hardcodes DRM version `1.9.0`.
    - Overrides synthetic uevent file with Adreno-compatible metadata.
- **Dependencies**:
  - DRM shim framework (`drm-shim/drm_shim.h`, BO/fd helpers, override file).
  - MSM DRM UAPI (`drm-uapi/msm_drm.h` constants/structs).
  - Utility helpers (`os_get_option`, `align64`, `ARRAY_SIZE`).
  - Linux ioctl/error semantics (`sys/ioctl.h`, `-EINVAL`, `-ENOENT`).
- **Integration role**: Runtime-interposed fake MSM kernel interface used by Mesa freedreno path so tools like shader-db can query caps/create BO metadata without real GPU execution.
- **Risks**:
  - Submit/fence no-ops can mask real synchronization/execution bugs.
  - Hardcoded params/version may diverge from actual kernel/SoC behavior and skew feature gating.
  - Unknown `FD_GPU_ID` is fatal (`abort`), brittle for automation.
  - Returning success on many inert operations may hide unsupported-path detection.
- **Study notes**:
  - Trace which Mesa freedreno code paths depend on each `MSM_PARAM_*` to assess fidelity impact.
  - Check whether any newer ioctl/param paths are required by current shader-db flows.
  - Review whether `MSM_PARAM_RAYTRACING=1` and VA constants are intentionally optimistic vs. compatibility hacks.

## `sources/graphics/mesa/src/freedreno/drm-shim/meson.build`
- **Purpose**: Builds and installs `libfreedreno_noop_drm_shim` shared library from `freedreno_noop.c`.
- **Important configuration**:
  - `shared_library('freedreno_noop_drm_shim', ...)`
  - Includes: `inc_include`, `inc_src`.
  - Dependency: `dep_drm_shim`.
  - `gnu_symbol_visibility: 'hidden'`.
  - `install: true`.
- **Dependencies**: Meson build graph must provide `dep_drm_shim` and include directory variables from parent build context.
- **Integration role**: Produces the preloadable shim `.so` referenced by README runtime instructions.
- **Risks**:
  - Hidden symbol visibility requires required entry symbols to remain exportable; otherwise preload/runtime init could fail.
  - Install path assumptions must match README’s `$prefix/lib/...` usage.
- **Study notes**:
  - Verify exported symbols of built `.so` match DRM shim loader expectations.
  - Confirm packaging/install layout aligns with test harness environment variables.

