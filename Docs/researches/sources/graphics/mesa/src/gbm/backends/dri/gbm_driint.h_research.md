# Research: sources/graphics/mesa/src/gbm/backends/dri/gbm_driint.h

Source group: `group-021382-d02ab2163f02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gbm/backends/dri/gbm_dri.c`

**Purpose**
- Implements the DRI-based GBM backend (`backend_name = "dri"`): device creation, screen/driver selection, BO create/import/map/export lifecycle, and surface creation/destruction.
- Bridges GBM ABI callbacks to Mesa DRI/loader interfaces and DRM ioctl paths.

**Important symbols / configuration**
- Backend entrypoints:
  - `gbm_dri_backend`, `gbmint_get_backend()`, `dri_device_create()`, `dri_destroy()`.
- Loader extension wiring:
  - `image_lookup_extension`, `image_loader_extension`, `swrast_loader_extension`, `kopper_loader_extension`.
  - Capability callback `dri_get_capability()` advertises FP16 and RGBA ordering support.
- Driver/screen selection:
  - `dri_screen_create()` uses `loader_get_driver_for_fd()`, falls back to inferred `"zink"`.
  - `dri_screen_create_sw()` tries `"kms_swrast"` then pure swrast.
  - `GBM_ALWAYS_SOFTWARE` env var forces software path.
- Format handling:
  - `gbm_dri_visuals_table` maps GBM/DRM formats to Gallium `PIPE_FORMAT_*`.
  - `gbm_format_to_pipe_format()` canonicalizes via `core->v0.format_canonicalize()`.
- BO operations:
  - Import types: WL buffer (conditional), EGL image, single-fd DMA-BUF, modifier-based DMA-BUF.
  - Export per-plane handle/fd/stride/offset/modifier, including planar handling through `dri2_from_planar`.
  - `create_dumb()` fallback for write usage / no dma-buf export; cursor/scanout constraints enforced.
- Mapping:
  - Dumb BOs map via mmap path; image BOs via `dri2_map_image()` with lazy context creation and post-unmap flush (`dri_flush`).

**Dependencies**
- DRM/libdrm (`drmIoctl`, dumb buffer ioctls, PRIME caps).
- Mesa DRI interfaces (`mesa_interface.h`, `dri_util.h`, `dri_screen.h`, `kopper_interface.h`).
- Loader/Gallium (`loader_get_driver_for_fd`, `pipe_screen` caps).
- Optional Wayland import path (`HAVE_BIND_WL_DISPLAY`, `wayland-drm.h`).

**Integration role**
- Runtime-loaded GBM backend shared object providing ABI v0 callbacks to GBM core.
- Connects API-facing GBM calls to driver-facing DRI image/screen/context operations.
- Central compatibility/fallback layer between hardware DRI3, Kopper/Zink, KMS swrast, and pure swrast.

**Risks / edge cases**
- Surface modifiers are intentionally validated late (commented TODO): surface may be created but backing image creation can fail later.
- Several flows depend on capability flags (`has_dmabuf_import/export`); unsupported paths return `ENOSYS` and may surprise callers expecting per-plane ops.
- Mapping flush-on-unmap is implicit and required for non-direct-map drivers; misuse can cause coherence bugs.
- Mixed ownership of `driver_name` relies on specific create/fail semantics; fragile if refactored.
- `count==1 && modifier==INVALID` sets `errno` but does not early-return immediately in `gbm_dri_surface_create()`.

**Study notes**
- Read this file together with `mesa_interface.h` and `gbm_backend_abi.h` to understand callback contracts.
- Follow BO lifecycle paths separately for:
  1. image-backed BOs (`dri_image`)
  2. dumb BOs (`DRM_IOCTL_MODE_CREATE_DUMB` + mmap).
- Pay attention to where format canonicalization happens; it is key to import/create compatibility.

---

## `sources/graphics/mesa/src/gbm/backends/dri/gbm_driint.h`

**Purpose**
- Internal data model and helpers for DRI GBM backend: device/BO/surface structs and inline cast/map helpers.

**Important symbols / configuration**
- Core structs:
  - `gbm_dri_device`: GBM base object + driver state, feature flags, DRI screen/context, loader callback hooks, Wayland DRM pointer, visual table.
  - `gbm_dri_bo`: base BO + `dri_image*` or dumb-buffer metadata (`handle`, `size`, `map`).
  - `gbm_dri_surface`: base surface + opaque `dri_private`.
- Inline helpers:
  - `gbm_dri_device()`, `gbm_dri_bo()`, `gbm_dri_surface()` casts.
  - `gbm_dri_bo_map_dumb()` and `gbm_dri_bo_unmap_dumb()` implement dumb-buffer mapping lifecycle.

**Dependencies**
- `xf86drm.h`, `sys/mman.h` for ioctl/mmap.
- C11 threads (`mtx_t`) for context creation locking.
- Mesa DRI/Kopper interface headers.

**Integration role**
- Shared internal contract used by `gbm_dri.c` for state storage and low-level dumb BO map/unmap behavior.
- Exposes capability/function-pointer hooks used by loader extensions and image import paths.

**Risks / edge cases**
- `gbm_dri_bo_unmap_dumb()` unconditionally `munmap`s current pointer/size; callers must ensure map exists and size is valid.
- Dumb mapping uses `PROT_WRITE` and shared mapping only; any read assumptions must come from higher layers.
- Struct fields are tightly coupled with `gbm_dri.c` initialization; adding fields requires careful init/teardown updates.

**Study notes**
- Treat this header as the authoritative state layout for backend lifecycle reasoning (init, usage, destroy).
- Verify lock usage (`mutex`) in caller code when touching `context`.

---

## `sources/graphics/mesa/src/gbm/backends/dri/meson.build`

**Purpose**
- Build definition for the DRI GBM backend shared library (`dri_gbm`) and development environment backend path export.

**Important symbols / configuration**
- Conditional Wayland integration:
  - `with_platform_wayland` adds `dep_wayland_server`.
  - `with_wayland_bind_display` adds `-DHAVE_BIND_WL_DISPLAY` and Wayland DRM include path.
- Target:
  - `shared_library('dri_gbm', files('gbm_dri.c', 'gbm_driint.h'), ...)`
  - Installed to `${libdir}/gbm` with no `lib` prefix (`name_prefix : ''`).
  - Hidden symbol visibility, GC sections link arg.
- Build/runtime linkage:
  - `link_with`: `libloader`, `libgallium_dri`.
  - `dependencies`: `dep_dl`, `dep_gbm`, `dep_libdrm`, Mesa util/xmlconfig.
- Dev env:
  - `GBM_BACKENDS_PATH` set to current build dir for backend discovery.

**Dependencies**
- Meson options and include dirs from broader Mesa build (`inc_*`, `dep_*` variables).
- System DRM/GBM/dl and optional Wayland server stack.

**Integration role**
- Produces the pluggable GBM backend module that GBM loads at runtime.
- Encodes compile-time feature gates that directly affect runtime import paths (notably WL buffer import).

**Risks / edge cases**
- Feature mismatch risk: if `HAVE_BIND_WL_DISPLAY` not enabled, WL import code is excluded.
- Include TODO indicates technical debt (`incs_gbm_dri = [inc_mesa]`) and potentially broad header coupling.

**Study notes**
- Correlate Meson feature flags with `#if HAVE_BIND_WL_DISPLAY` blocks in `gbm_dri.c`.
- Runtime debugging of backend loading should check `GBM_BACKENDS_PATH` and install directory alignment.

