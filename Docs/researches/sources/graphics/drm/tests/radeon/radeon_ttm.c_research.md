# Research: sources/graphics/drm/tests/radeon/radeon_ttm.c

Source group: `group-020541-f1b1ce0bdd63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/drm/tests/radeon/meson.build`
- **Purpose**: Declares a single Radeon DRM test executable, `radeon_ttm`.
- **Important symbols/config**:
  - `executable('radeon_ttm', files('rbo.c', 'radeon_ttm.c'), ...)`
  - Includes: `inc_root`, `inc_drm`
  - Link target: `libdrm`
  - Compile flags: `libdrm_c_args`
- **Dependencies**: Meson build system + libdrm headers/library exposed by parent build config.
- **Integration role**: Wires the local test sources into the overall DRM test suite build.
- **Risks**: Assumes parent scope defines `inc_root`, `inc_drm`, `libdrm`, and `libdrm_c_args`; missing definitions break configuration.
- **Study notes**: This file is strictly build glue; runtime behavior is entirely in `rbo.c` and `radeon_ttm.c`.

### FILE: `sources/graphics/drm/tests/radeon/radeon_ttm.c`
- **Purpose**: Stress test that repeatedly allocates 4 KiB Radeon GEM BOs to exhaust kernel low/private memory (TTM-related pressure scenario).
- **Important symbols/config**:
  - `ttm_starve_kernel_private_memory(int fd)`: infinite allocation loop until allocation failure, then cleanup.
  - `radeon_open_fd()`: `drmOpen("radeon", NULL)`.
  - `main()`: opens DRM fd, runs stress loop, closes fd.
- **Dependencies**:
  - Local BO helper API from `rbo.h`.
  - libdrm entry points via `xf86drm.h`.
  - Intrusive list ops via `struct list_head` (through `rbo.h`).
- **Integration role**: Test binary entrypoint using shared BO utility layer (`rbo.*`) to drive kernel memory pressure.
- **Risks**:
  - Aggressive loop can heavily stress system memory/driver.
  - Test behavior depends on presence of Radeon DRM device and permissions.
- **Study notes**: Cleanup uses `LIST_FOR_EACH_ENTRY_SAFE` + `rbo_decref`, so normal failure path should release all allocated BO handles.

### FILE: `sources/graphics/drm/tests/radeon/rbo.c`
- **Purpose**: Thin BO utility layer around Radeon GEM ioctls (create/open/map/unmap/refcount/wait).
- **Important symbols/config**:
  - `rbo(...)`: allocates `struct rbo`, opens by global GEM name (`DRM_IOCTL_GEM_OPEN`) or creates (`DRM_RADEON_GEM_CREATE`, CPU domain).
  - `rbo_map()`: `DRM_RADEON_GEM_MMAP` then `mmap`.
  - `rbo_unmap()`: mapcount-based unmap.
  - `rbo_incref()/rbo_decref()`: manual lifetime mgmt + `DRM_IOCTL_GEM_CLOSE`.
  - `rbo_wait()`: polls `DRM_RADEON_GEM_WAIT_IDLE` until not `-EBUSY`.
- **Dependencies**:
  - libdrm core (`xf86drm.h`) and Radeon UAPI (`radeon_drm.h`).
  - POSIX `mmap/munmap`, `errno`.
  - `rbo.h` data model + list linkage.
- **Integration role**: Shared primitive layer used by test programs; encapsulates most direct ioctl interaction.
- **Risks**:
  - `rbo_decref()` always calls `munmap(bo->data, bo->size)` even when not mapped (`bo->data == NULL`), ignoring failure.
  - `rbo_map()` increments `mapcount` before mapping; if mapping fails, count is not rolled back.
  - Lifetime/thread safety is manual; no locking.
- **Study notes**: API is test-oriented and minimal; error reporting is mostly `fprintf` + return codes, suitable for diagnostics not production robustness.

### FILE: `sources/graphics/drm/tests/radeon/rbo.h`
- **Purpose**: Public interface and data structure for Radeon BO helper used by tests.
- **Important symbols/config**:
  - `struct rbo`: fd, refcount/mapcount, GEM handle, size/alignment, mapped pointer, intrusive `list_head`.
  - Function prototypes: `rbo`, `rbo_map`, `rbo_unmap`, `rbo_incref`, `rbo_decref`, `rbo_wait`.
- **Dependencies**: `util_double_list.h` for list integration.
- **Integration role**: Contract layer between test entrypoints and ioctl wrapper implementation.
- **Risks**: Exposes mutable struct fields publicly; callers can violate invariants (map/ref counts, pointer state).
- **Study notes**: Designed for lightweight internal test use, not strict encapsulation.

