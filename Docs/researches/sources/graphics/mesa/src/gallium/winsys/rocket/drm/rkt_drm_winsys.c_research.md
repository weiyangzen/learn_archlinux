# Research: sources/graphics/mesa/src/gallium/winsys/rocket/drm/rkt_drm_winsys.c

Source group: `group-021365-fc6f02fb5780`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/winsys/rocket/drm/meson.build`

- **Purpose**: Defines the Gallium Rocket DRM winsys build target as a static library (`librocketwinsys`).
- **Important symbols/config**:
  - `static_library('rocketwinsys', ...)`
  - Source list: `rkt_drm_winsys.c`
  - `gnu_symbol_visibility : 'hidden'` limits exported ELF symbols by default.
  - Include dirs wire it into Mesa/Gallium internal headers (`inc_src`, `inc_include`, `inc_gallium*`).
  - Dependency: `idep_mesautil`.
- **Dependencies**: Meson build system + Mesa utility internal dependency (`idep_mesautil`).
- **Integration role**: Build glue connecting the Rocket DRM winsys implementation into Mesa’s Gallium winsys layer.
- **Risks**:
  - Hidden visibility can break linkage if callers expect non-explicit exports.
  - Missing/incorrect include dirs or `idep_mesautil` wiring can cause compile-time breakage.
- **Study notes**: This file is strictly build metadata; no runtime logic here.

## FILE: `sources/graphics/mesa/src/gallium/winsys/rocket/drm/rkt_drm_public.h`

- **Purpose**: Public winsys-facing API declaration for creating a Rocket DRM `pipe_screen`.
- **Important symbols/config**:
  - Forward declarations: `struct pipe_screen;`, `struct pipe_screen_config;`
  - API: `rkt_drm_screen_create(int drmFD, const struct pipe_screen_config *config);`
- **Dependencies**: Depends on Gallium types by declaration contract (without including full type definitions).
- **Integration role**: Entry-point header consumed by code that needs to instantiate Rocket Gallium screens from a DRM fd.
- **Risks**:
  - API is minimal; behavior/lifetime/error semantics are implicit, so misuse is possible without caller-side knowledge.
  - FD ownership expectations are not documented in this header.
- **Study notes**: This is a narrow ABI surface; most behavior is in implementation and Gallium helper functions.

## FILE: `sources/graphics/mesa/src/gallium/winsys/rocket/drm/rkt_drm_winsys.c`

- **Purpose**: Implements Rocket DRM screen creation by delegating to Gallium’s shared screen lookup/create helper.
- **Important symbols/config**:
  - Includes:
    - `util/os_file.h` for `os_dupfd_cloexec`
    - `util/u_screen.h` for `u_pipe_screen_lookup_or_create`
    - `rocket/rkt_device.h` for `rkt_screen_create` callback
    - local public header
  - Function:
    - `rkt_drm_screen_create(int fd, const struct pipe_screen_config *config)`
    - Calls `u_pipe_screen_lookup_or_create(os_dupfd_cloexec(fd), config, NULL, rkt_screen_create)`
- **Dependencies**:
  - Mesa util fd helper and screen cache/creation helper.
  - Rocket device-level screen constructor (`rkt_screen_create`).
- **Integration role**: Thin adapter from external DRM fd to Gallium screen object creation/reuse path.
- **Risks**:
  - `os_dupfd_cloexec(fd)` failure path is not handled locally; relies on downstream helper behavior.
  - Screen cache/reuse semantics are delegated; caller expectations must match `u_pipe_screen_lookup_or_create` behavior.
  - Passing `NULL` third argument means no extra winsys-private key/context here.
- **Study notes**: Key architectural pattern is “duplicate fd + centralized Gallium screen lookup/create + backend-specific constructor callback.”

