# Research: sources/graphics/mesa/src/etnaviv/drm-shim/etnaviv_noop.c

Source group: `group-020903-2e13cb505525`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/etnaviv/drm-shim/README.md`

- **Purpose**: Documents the `etnaviv_noop` DRM shim backend used to run Mesa tooling (notably `shader-db`) without real Etnaviv GPU execution.
- **Key configuration**:
  - `MESA_LOADER_DRIVER_OVERRIDE=etnaviv`
  - `LD_PRELOAD=$prefix/lib/libetnaviv_noop_drm_shim.so`
  - `ETNA_SHIM_GPU` selects emulated GPU model.
- **Declared models**: `GC2000` (default), `GC3000`, `GC7000L`.
- **Integration role**: Acts as user-facing runbook for activating the shim in test/analysis workflows.
- **Risks / caveats**:
  - Submit path is intentionally stubbed; successful calls do **not** imply real GPU behavior.
  - Model list may drift from code (code also contains `GC400`).
- **Study notes**:
  - Treat results as compiler/front-end validation, not hardware/runtime correctness.
  - Verify README defaults against `drm_shim_driver_init()` when updating docs.

## FILE: `sources/graphics/mesa/src/etnaviv/drm-shim/etnaviv_noop.c`

- **Purpose**: Implements a minimal Etnaviv DRM shim driver: enough ioctl surface for allocation/parameter queries while making execution ioctls no-ops.
- **Important symbols and behavior**:
  - `drm_shim_driver_prefers_first_render_node = true`: render-node preference for shim routing.
  - `struct etna_shim_gpu { name, reg_map }` + `gpus[]`: hardcoded GPU param maps (`GC400`, `GC2000`, `GC3000`, `GC7000L`).
  - `etnaviv_ioctl_noop()`: returns `0` for submit/wait/PM and related ioctls.
  - `etnaviv_ioctl_gem_new()`: creates shim BO, returns handle.
  - `etnaviv_ioctl_gem_info()`: returns mmap offset for BO handle.
  - `etnaviv_ioctl_get_param()`: serves values from selected `reg_map`; rejects params above `ETNAVIV_PARAM_SOFTPIN_START_ADDR`.
  - `drm_shim_driver_init()`:
    - registers platform bus/device name/ioctl table/version `1.1.0`,
    - overrides uevent file to present `DRIVER=etnaviv`,
    - selects GPU via `ETNA_SHIM_GPU` (default `"GC2000"`), fallback `gpus[1]`,
    - logs chosen shim GPU.
- **Dependencies**:
  - DRM UAPI: `drm-uapi/etnaviv_drm.h`
  - Shim framework: `drm-shim/drm_shim.h` and BO/fd helpers
  - Utility/env option parsing: `util/u_debug.h`
  - libc/syscalls: `stdio.h`, `sys/ioctl.h`
- **Integration role**:
  - `LD_PRELOAD`-loaded shared object intercepts/implements expected etnaviv DRM behavior for Mesa userspace components.
  - Feeds feature/properties through static tables so upper layers can branch as if on specific hardware generations.
- **Risks / caveats**:
  - No-op execution ioctls can mask runtime/ordering/fence issues.
  - `calloc` result in `etnaviv_ioctl_gem_new()` is not null-checked.
  - GPU name matching uses `strncasecmp(..., strlen(model_name))`: accepts case-insensitive prefix matches with trailing input, which may allow unintended matches.
  - Doc/code drift: README model list omits `GC400`.
- **Study notes**:
  - Feature exposure is partly version-based (`version 1.1.0`) per in-code comment, so compatibility debugging must inspect both version and `GET_PARAM`.
  - `ETNAVIV_PARAM_SOFTPIN_START_ADDR` differs by model (notably `GC7000L` has concrete start addr vs `~0ULL` others), which may affect allocator/path assumptions in higher layers.

## FILE: `sources/graphics/mesa/src/etnaviv/drm-shim/meson.build`

- **Purpose**: Build/install definition for the shim shared library.
- **Important configuration**:
  - Builds `shared_library('etnaviv_noop_drm_shim', 'etnaviv_noop.c', ...)`.
  - Includes dirs: `inc_include`, `inc_src`.
  - Dependencies: `dep_drm_shim`, `idep_mesautil`.
  - `gnu_symbol_visibility: 'hidden'` limits exported symbols.
  - `install: true` ensures deployable preload artifact.
- **Integration role**:
  - Produces `libetnaviv_noop_drm_shim.so`, the library referenced by README `LD_PRELOAD`.
- **Risks / caveats**:
  - Hidden visibility requires explicit exported entrypoints to remain resolvable by shim loader; accidental symbol changes can break runtime loading.
- **Study notes**:
  - This target is intentionally narrow (single C file), making behavior changes highly localized and easy to audit alongside the ioctls table.

