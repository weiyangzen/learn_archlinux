# Research: sources/graphics/mesa/src/gallium/winsys/etnaviv/drm/etnaviv_drm_public.h

Source group: `group-021355-d776802ec7b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/winsys/etnaviv/drm/etnaviv_drm_public.h`

- **Purpose**: Public winsys-facing header for Etnaviv DRM screen creation entry points in Gallium.
- **Important symbols/configuration**:
  - `etna_drm_screen_create_renderonly(int fd, struct renderonly *ro, const struct pipe_screen_config *config)`
  - `etna_drm_screen_create(int fd)`
  - Forward declarations: `struct pipe_screen`, `struct pipe_screen_config`, `struct renderonly`.
- **Dependencies**:
  - Relies on Gallium `pipe_screen`/`pipe_screen_config` ABI and renderonly integration type.
  - Keeps includes minimal via forward declarations (header-level decoupling).
- **Integration role**:
  - Defines the external constructor API used by callers that want an Etnaviv Gallium `pipe_screen` from a DRM fd, optionally with renderonly/display handoff.
- **Risks**:
  - API surface is small; correctness depends on implementation behavior in `etnaviv_drm_winsys.c`.
  - No documented ownership/lifetime semantics in this header (caller must know project conventions).
- **Study notes**:
  - Track where these two functions are called to map initialization paths (headless/GBM/renderonly).
  - Pair with `u_pipe_screen_lookup_or_create` semantics to understand caching and fd-keyed reuse.

## FILE: `sources/graphics/mesa/src/gallium/winsys/etnaviv/drm/etnaviv_drm_winsys.c`

- **Purpose**: Implements Etnaviv DRM-backed Gallium screen creation, probing available cores (GPU/NPU) from a device fd.
- **Important symbols/configuration**:
  - `static screen_create(int gpu_fd, const struct pipe_screen_config *config, struct renderonly *ro)`
    - Duplicates device from fd via `etna_device_new_dup`.
    - Iterates core indices (`etna_gpu_new(dev, i)`) until probe fails.
    - Classifies cores using feature flags:
      - 3D GPU: `ETNA_FEATURE_CORE_GPU` + `ETNA_FEATURE_PIPE_3D`
      - NPU: `ETNA_FEATURE_CORE_NPU`
    - Creates final screen via `etna_screen_create(dev, gpu, npu, ro)`.
  - Public wrappers:
    - `etna_drm_screen_create_renderonly(...)`
    - `etna_drm_screen_create(...)`
  - Both wrappers call `u_pipe_screen_lookup_or_create(...)` for shared lookup/create behavior.
- **Dependencies**:
  - Gallium utility: `util/u_screen.h` (`u_pipe_screen_lookup_or_create`).
  - Etnaviv internals: `etnaviv/etnaviv_screen.h` and lower-level `etna_*` device/core APIs.
  - C stdio for error prints.
- **Integration role**:
  - Acts as the DRM winsys bridge between fd-based device access and Gallium screen object creation, with optional renderonly path.
  - Centralizes multi-core probing and capability filtering before driver screen instantiation.
- **Risks**:
  - On `!gpu && !npu` path, function returns `NULL` after printing but does not visibly free `dev` in this file (possible leak unless handled elsewhere).
  - Probe loop keeps first qualifying GPU/NPU and may skip nuanced device preference logic.
  - `config` is accepted but not directly used in `screen_create`; only passed through lookup/create layer.
  - Error reporting via `stderr` is minimal and non-structured.
- **Study notes**:
  - Verify ownership rules for `dev`, `gpu`, `npu` in `etna_screen_create` and failure paths.
  - Check `u_pipe_screen_lookup_or_create` callback contract: when callback returns `NULL`, who owns temp resources.
  - Compare with other Gallium winsys implementations for cleanup/error-handling patterns.

## FILE: `sources/graphics/mesa/src/gallium/winsys/etnaviv/drm/meson.build`

- **Purpose**: Build definition for the Etnaviv DRM winsys static library target.
- **Important symbols/configuration**:
  - Target: `libetnavivdrm = static_library('etnavivdrm', 'etnaviv_drm_winsys.c', ...)`
  - Include dirs: `inc_include`, `inc_src`, `inc_gallium`, `inc_gallium_aux`, `inc_gallium_drivers`, `inc_etnaviv`.
  - Link/input deps:
    - `link_with: libetnaviv_drm`
    - `dependencies: [dep_libdrm, idep_nir_headers, idep_mesautil, idep_etna_common, idep_mesautil]`
- **Dependencies**:
  - DRM userspace (`dep_libdrm`) and Mesa internal interface deps.
  - Note duplicated `idep_mesautil` entry in dependency list.
- **Integration role**:
  - Packages winsys implementation into a static component consumed by broader Mesa/Gallium build graph.
- **Risks**:
  - Duplicate dependency entry (`idep_mesautil`) is likely harmless but noisy and could hide copy/paste drift.
  - Static linkage means symbol visibility/ordering issues must be handled by parent targets.
- **Study notes**:
  - Inspect parent `meson.build` to see where `libetnavivdrm` is linked and whether optional build flags gate it.
  - Confirm whether duplicate dependency is intentional or cleanup candidate.

