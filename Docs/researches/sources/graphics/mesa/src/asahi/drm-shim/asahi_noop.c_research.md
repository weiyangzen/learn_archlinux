# Research: sources/graphics/mesa/src/asahi/drm-shim/asahi_noop.c

Source group: `group-020796-2c3b9464484a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/asahi/drm-shim/asahi_noop.c`

**Purpose**
- Implements a minimal/no-op Asahi DRM shim backend for Mesa testing/development without a real kernel driver.
- Exposes enough ioctl behavior for userspace paths that need object creation, mmap offsets, and parameter query.

**Important symbols / configuration**
- `drm_shim_driver_prefers_first_render_node = true`: biases shim node selection.
- `params` (`drm_asahi_params_global`): hardcoded GPU identity/capabilities (`gpu_generation=13`, variant `G`, VM range, 1 GHz timestamp frequency).
- `struct asahi_bo { struct shim_bo base; uint32_t offset; }`: shim BO wrapper with synthetic offset.
- `struct asahi_device asahi = { .next_offset = 0x1000 }`: global allocator state for fake BO offsets.
- Ioctl handlers:
  - `asahi_ioctl_noop`: returns success for many ioctls.
  - `asahi_ioctl_gem_create`: allocates shim BO, assigns sequential offset, returns GEM handle.
  - `asahi_ioctl_gem_mmap_offset`: resolves handle to shim BO mmap offset.
  - `asahi_ioctl_get_param`: supports only `param_group == 0` and copies `params` to userspace pointer.
- `driver_ioctls[]`: maps `DRM_ASAHI_*` indices to handlers; many operations are stubbed.
- `drm_shim_driver_init`: registers shim metadata (`DRM_BUS_PLATFORM`, `driver_name="asahi"`) and overrides uevent sysfs content to emulate Apple AGX device identity.

**Dependencies**
- Internal shim layer: `drm-shim/drm_shim.h` (fd lookup, BO lifecycle, handle mapping, mmap offset).
- Asahi UAPI: `drm-uapi/asahi_drm.h` (ioctl IDs and structs).
- libc/utilities: `memcpy`, `calloc`, `assert`, `fprintf`.

**Integration role**
- Loaded as a shim driver library used by Mesa’s Asahi stack in environments lacking real Asahi kernel support.
- Provides deterministic fake kernel responses so higher-level userspace code can initialize and proceed through basic control paths.

**Risks / limitations**
- Most ioctls are no-ops, so behavior diverges from real driver semantics (no VM/queue/submit validation or side effects).
- `asahi.next_offset` is global mutable state; no visible synchronization for multithreaded callers.
- Offset stored as `uint32_t` but allocator state is `uint64_t`; potential truncation/overflow mismatch for large allocations.
- `get_param` only supports group `0`; unknown groups fail with `-1` and stderr message.
- Relies on asserts for bounds/size checks; behavior differs between debug/release assert settings.

**Study notes**
- Good entry point for understanding minimum ioctl contract Mesa expects from Asahi kernel side.
- Compare each stubbed ioctl against real Asahi DRM driver to identify missing semantics required for deeper testing.

---

## FILE: `sources/graphics/mesa/src/asahi/drm-shim/meson.build`

**Purpose**
- Defines build/install rule for the Asahi DRM shim shared library.

**Important symbols / configuration**
- Target: `shared_library('asahi_noop_drm_shim', 'asahi_noop.c', ...)`
- Include dirs: `[inc_include, inc_src]`
- Dependencies: `[dep_drm_shim, dep_valgrind]`
- `gnu_symbol_visibility: 'hidden'`: limits exported symbols by default.
- `install: true`: installs shim library as part of build artifacts.

**Dependencies**
- Meson project-level vars: `inc_include`, `inc_src`, `dep_drm_shim`, `dep_valgrind`.
- Source coupling: directly builds only `asahi_noop.c`.

**Integration role**
- Wires the noop Asahi shim into Mesa’s build system so it can be distributed and loaded by shim-aware test/runtime flows.

**Risks / limitations**
- Single-source build means all behavior is concentrated in `asahi_noop.c`; no modular separation.
- Hidden visibility can break dynamic lookup if consumers expect non-explicit exports (depends on loader conventions).

**Study notes**
- Check top-level Meson logic for when this target is enabled and how runtime discovers/loads `*_drm_shim` libraries.

