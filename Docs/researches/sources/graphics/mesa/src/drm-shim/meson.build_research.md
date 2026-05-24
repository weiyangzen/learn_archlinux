# Research: sources/graphics/mesa/src/drm-shim/meson.build

Source group: `group-020887-b79555c0999a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/drm-shim/README.md`
- **Purpose**: Describes DRM shim as an `LD_PRELOAD`-based userspace fake DRM/GEM device for CI, enabling shader-db/no-op runs and simulator-backed testing without kernel control.
- **Important configuration**: `LD_PRELOAD` selects backend shim; `DRM_SHIM_DEBUG=1` prints chosen fake node path; Piglit guidance uses `PIGLIT_PLATFORM=gbm` and `WAFFLE_GBM_DEVICE=<shim path>`.
- **Dependencies/integration**: Assumes libdrm-style render-node discovery in userspace and backend-specific README usage details.
- **Risks/limits**: Explicitly calls out fragile glibc-specific libc interception, X11 fd-passing gaps, and debugger interference when interception layer is broken.
- **Study notes**: This README sets operational expectations; behavior details are implemented in `drm_shim.c` (libc interposition) and `device.c` (ioctl/GEM core).

### `sources/graphics/mesa/src/drm-shim/device.c`
- **Purpose**: Implements core shim device state, fd/BO bookkeeping, core DRM ioctl handlers, and mmap path for fake GEM objects; delegates driver-specific ioctls/hooks.
- **Important symbols/configuration**:
  - Global `struct shim_device shim_device` and `shim_page_size`.
  - `SHIM_MEM_SIZE` fixed at 4 GiB memfd-backed address space.
  - Maps: `fd_map` (`fd -> shim_fd`), `offset_map` (`mmap offset -> shim_bo`).
  - Core ioctl table `core_ioctls[]`; dispatcher `drm_shim_ioctl()`.
  - BO lifecycle APIs: `drm_shim_bo_init/get/put/lookup/get_handle/get_mmap_offset`.
  - Optional I/O memory region path via `drm_shim_init_iomem_region()`.
- **Dependencies**: Linux `memfd_create`/`mmap`/`ioctl`, Mesa utilities (`hash_table`, `u_atomic`, `util_vma_heap`), driver hook `drm_shim_driver_init()` and driver ioctl/free callbacks.
- **Integration role**: Serves as the backend engine called by interposed libc wrappers in `drm_shim.c`; backend driver modules populate `shim_device.driver_ioctls`, metadata, and BO-free hooks.
- **Risks**:
  - `drm_shim_bo_put()` decref condition appears inverted (`== 0` returns early), which would imply incorrect free timing/leak/UAF risk if `p_atomic_dec_return` returns post-decrement value.
  - `drm_shim_bo_get_handle()` linear handle search is unbounded and can become expensive.
  - Many syncobj ioctls are stubbed to success, which can mask behavior mismatches in tests.
  - Unhandled ioctl paths only print and return `-EINVAL`; coverage depends heavily on backend completeness.
- **Study notes**: Track locking domains (`mem_lock` vs `handle_lock`) and offset alignment logic; page-size handling is intentionally dynamic to avoid `mmap(EINVAL)` on non-4K systems.

### `sources/graphics/mesa/src/drm-shim/drm_shim.c`
- **Purpose**: Provides `LD_PRELOAD` libc interposition layer to fake a DRM render node and route DRM syscalls/metadata probes into shim core.
- **Important symbols/configuration**:
  - Interposed functions: `open/open64/__open64_2`, `close`, `ioctl`, `mmap/mmap64`, `stat` family, `opendir/readdir/readdir64/closedir`, `readlink`, `realpath`, `fcntl`, `dup`, `fopen`.
  - Lazy init guard `inited` and `init_shim()` resolve real libc symbols via `dlsym(RTLD_NEXT, ...)`.
  - Render node selection in `get_dri_render_node_minor()` over minors `128..137`; path state in `render_node_path`, `device_path`, `subsystem_path`.
  - Device-hiding policy via `hide_drm_device_path()` to suppress non-shim DRM nodes.
  - Sysfs/file-content spoofing via `drm_shim_override_file()` + `file_override_open()`.
- **Dependencies**: glibc-specific ABI branching (`HAS_XSTAT`), `libdl`, libdrm types/helpers, Mesa util set/mutex/debug/anon-file helpers, and core APIs from `drm_shim.h`.
- **Integration role**: Front door for applications/libdrm; creates fake `/dev/dri/renderD*` visibility, registers shim fds, forwards ioctls/mmap to `device.c`, and emulates enough sysfs/stat/readlink behavior for libdrm enumeration.
- **Risks**:
  - Explicitly glibc-sensitive and ABI-fragile (xstat vs stat split, fortify wrappers, symbol aliasing).
  - `fake_dev_dri` pointer hack and static dirent reuse are pragmatic but brittle under unusual consumers/concurrency assumptions.
  - Hardcoded minor scan window (10 slots) can fail on crowded systems.
  - `file_overrides` has fixed capacity (10) guarded by `assert`, unsafe in non-assert builds if misused.
- **Study notes**: Key mental model is “hide real DRM nodes + inject one fake node + intercept fd lifecycle”; read `init_shim()` and `hide_drm_device_path()` first to understand most side effects.

### `sources/graphics/mesa/src/drm-shim/drm_shim.h`
- **Purpose**: Public internal interface between interposition layer (`drm_shim.c`), core GEM/ioctl engine (`device.c`), and driver-specific shim backends.
- **Important symbols/configuration**:
  - Core structs: `shim_device`, `shim_fd`, `shim_bo`.
  - Driver extension points: `driver_ioctls`, `driver_ioctl_count`, `driver_bo_free`, `drm_shim_driver_init()`.
  - Core APIs for fd registration, ioctl dispatch, mmap routing, BO management, and IOMEM region setup.
  - Linux DRM major constant (`DRM_MAJOR 226`).
- **Dependencies**: C11 threads, Mesa `hash_table`/`vma`/macros, libdrm (`xf86drm.h`).
- **Integration role**: Contract layer that lets each fake driver backend plug into common fd/bo/ioctl machinery.
- **Risks**:
  - Potential symbol/API drift: header declares `drm_shim_driver_prefers_new_render_node`, while `drm_shim.c` references `drm_shim_driver_prefers_first_render_node`; this mismatch is a maintainability/linkage hazard unless handled elsewhere.
- **Study notes**: Start from `shim_device` fields to map which responsibilities are core vs backend-provided.

### `sources/graphics/mesa/src/drm-shim/meson.build`
- **Purpose**: Build definition for shim core as a static library.
- **Important symbols/configuration**:
  - Target `drm_shim` from `device.c` + `drm_shim.c`.
  - `gnu_symbol_visibility: 'hidden'` keeps symbol exports tight except explicitly `PUBLIC` interposed wrappers.
  - `dep_drm_shim` declares link dependency for consumers.
- **Dependencies**: `dep_libdrm`, `idep_mesautil`, `dep_dl`, plus include dirs `inc_include` and `inc_src`.
- **Integration role**: Central packaging unit consumed by specific DRM-shim backend targets in Mesa.
- **Risks**: Static-library composition means backend link order/symbol exposure must be correct for interposition behavior and driver hook resolution.
- **Study notes**: Visibility setting is important for preload hygiene; only intended wrappers should escape.

