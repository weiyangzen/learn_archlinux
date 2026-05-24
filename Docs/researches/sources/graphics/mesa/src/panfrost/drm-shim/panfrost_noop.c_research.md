# Research: sources/graphics/mesa/src/panfrost/drm-shim/panfrost_noop.c

Source group: `group-021729-9be8f83ef73e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/panfrost/drm-shim/meson.build`

**Purpose**
- Builds and installs a shared DRM shim library named `panfrost_noop_drm_shim` from `panfrost_noop.c`.

**Important symbols/configuration**
- `shared_library('panfrost_noop_drm_shim', ...)`
- Includes: `inc_include`, `inc_src`
- Dependency: `dep_drm_shim`
- `gnu_symbol_visibility: 'hidden'` limits exported symbols.
- `install: true` makes it available to runtime/test environments.

**Dependencies**
- Mesa build include dirs and the DRM shim support library (`dep_drm_shim`).

**Integration role**
- Produces a fake/no-op panfrost/panthor DRM backend used by Mesa testing/development paths that need a DRM device interface without real hardware.

**Risks**
- Hidden visibility can break expected symbol export if init entrypoints are not handled correctly by shim conventions.
- Build-only file; functional correctness depends entirely on `panfrost_noop.c`.

**Study notes**
- This target is minimal by design: one source file, one shim dependency, intentionally small surface area.


### FILE: `sources/graphics/mesa/src/panfrost/drm-shim/panfrost_noop.c`

**Purpose**
- Implements a no-op DRM shim driver that emulates both legacy `panfrost` and CSF-based `panthor` ioctl/device behavior for testing without real Mali hardware.

**Important symbols/configuration**
- `PAN_GPU_ID_DEFAULT (0x7212)` (default Mali-G52).
- Env override: `PAN_GPU_ID` (hex GPU ID, optional `:<variant>` suffix).
  - `pan_get_gpu_id()`
  - `pan_get_gpu_variant()`
- Driver preference flag: `drm_shim_driver_prefers_first_render_node = true`.
- Ioctl tables:
  - `panfrost_driver_ioctls[]`
  - `panthor_driver_ioctls[]`
- Entry point: `drm_shim_driver_init()` selects driver mode:
  - CSF-based (`panthor`) if `(gpu_id >> 12) > 9`
  - otherwise legacy (`panfrost`)
- MMIO emulation for panthor:
  - `panthor_iomem_mmap()`
  - `flush_id_mmap`
  - `drm_shim_init_iomem_region(...)`

**Dependencies**
- DRM shim APIs (`drm_shim_fd_lookup`, `drm_shim_bo_*`, `drm_shim_override_file`, `drm_shim_init_iomem_region`).
- UAPI structs/enums from:
  - `drm-uapi/panfrost_drm.h`
  - `drm-uapi/panthor_drm.h`
- Mesa util helpers: `os_get_option`, `os_mmap`, `align_uintptr`, `BITFIELD_BIT`.

**Integration role**
- Supplies synthetic ioctl responses and BO/mmap behavior expected by Mesa panfrost/panthor userspace code.
- Emulates `/sys/.../uevent` strings (`DRIVER=panfrost` or `DRIVER=panthor` + OF compatible) so driver discovery paths behave realistically.
- Bridges two kernel interface generations in one shim, selected at init from GPU ID.

**Risks**
- Many ioctls are `pan_ioctl_noop` returning success with no side effects; tests may pass while missing real-kernel semantics.
- Hardcoded feature fields (“dumped from G610” / defaults) can drift from kernel or hardware expectations.
- `strtol` parsing has no explicit validation; malformed `PAN_GPU_ID` can silently produce unintended IDs.
- Unknown ioctl/query params return `-1`, potentially causing fragility when new UAPI fields appear.
- Minimal timestamp/priority values may be insufficient for timing/scheduling-sensitive tests.

**Study notes**
- BO paths are the most functional part (allocate/align 4K, handle lookup, mmap offsets).
- Panfrost capability path relies heavily on `GET_PARAM`; panthor relies on `DEV_QUERY` and MMIO flush-id mapping.
- Key behavior gate is GPU ID family check; understanding that branch is essential when debugging shim-based test behavior.

