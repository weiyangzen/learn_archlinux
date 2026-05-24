# Research: sources/graphics/mesa/src/gallium/winsys/ethosu/drm/ethosu_drm_public.h

Source group: `group-021354-a83b478f838e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/winsys/ethosu/drm/ethosu_drm_public.h`

- **Purpose**: Public winsys-facing header that declares the DRM entrypoint for creating an Ethos-U Gallium `pipe_screen`.
- **Important symbols/configuration**:
  - `ethosu_drm_screen_create(int drmFD, const struct pipe_screen_config *config)`
  - Forward declarations for `struct pipe_screen` and `struct pipe_screen_config` keep this header lightweight and avoid pulling full Gallium headers.
  - Include guard: `__ETHOSU_DRM_PUBLIC_H__`.
- **Dependencies**:
  - ABI-level dependency on Gallium core types (`pipe_screen`, `pipe_screen_config`), but only by pointer.
- **Integration role**:
  - This is the external constructor contract used by callers in the DRM winsys path.
  - It separates interface (`*_public.h`) from implementation (`*_winsys.c`).
- **Risks**:
  - No ownership/lifetime documentation for `drmFD` or `config` in the API contract, so callers must infer behavior from implementation.
- **Study notes**:
  - Track where this function is called to confirm fd ownership expectations and whether `config` fields are required/optional.

## `sources/graphics/mesa/src/gallium/winsys/ethosu/drm/ethosu_drm_winsys.c`

- **Purpose**: Implements the DRM-backed `pipe_screen` creation shim for Ethos-U.
- **Important symbols/configuration**:
  - `ethosu_drm_screen_create(int fd, const struct pipe_screen_config *config)` is the only exported function here.
  - Uses `os_dupfd_cloexec(fd)` before handing fd to Gallium screen helper.
  - Uses `u_pipe_screen_lookup_or_create(..., ethosu_screen_create)` to reuse or construct a screen.
- **Dependencies**:
  - `util/os_file.h` for fd duplication with `CLOEXEC`.
  - `util/u_screen.h` for `u_pipe_screen_lookup_or_create`.
  - `ethosu/ethosu_device.h` for `ethosu_screen_create` factory callback.
  - Local API header `ethosu_drm_public.h`.
- **Integration role**:
  - Adapts a raw DRM fd into the Gallium screen lifecycle utilities.
  - Bridges winsys-level fd handling to the Ethos-U device/screen constructor.
- **Risks**:
  - If `os_dupfd_cloexec(fd)` fails, behavior depends on `u_pipe_screen_lookup_or_create` error handling path.
  - Passing `NULL` in the third argument to `u_pipe_screen_lookup_or_create` relies on that API’s default behavior; any API contract change could break this glue.
  - fd lifetime/close responsibility is implicit, not documented here.
- **Study notes**:
  - Verify `u_pipe_screen_lookup_or_create` keying/caching semantics (likely tied to fd identity) and cleanup behavior.
  - Check `ethosu_screen_create` signature and failure propagation for full error-path understanding.

## `sources/graphics/mesa/src/gallium/winsys/ethosu/drm/meson.build`

- **Purpose**: Builds the Ethos-U DRM winsys as a static library target.
- **Important symbols/configuration**:
  - Target: `libethosuwinsys = static_library('ethosuwinsys', ...)`
  - Sources: only `ethosu_drm_winsys.c`
  - `gnu_symbol_visibility : 'hidden'` limits symbol export visibility.
- **Dependencies**:
  - `dep_libdrm`
  - `idep_mesautil`
  - Include dirs: `inc_src`, `inc_include`, `inc_gallium`, `inc_gallium_aux`, `inc_gallium_drivers`
- **Integration role**:
  - Packages the DRM winsys glue into a reusable static component for the broader Mesa/Gallium build graph.
- **Risks**:
  - Minimal source set means missing linkage errors will surface if additional Ethos-U DRM glue is expected elsewhere.
  - Hidden visibility requires explicit export handling at higher layers if symbols are needed beyond static link context.
- **Study notes**:
  - Inspect parent `meson.build` files to see where `libethosuwinsys` is linked and under which feature flags/platform guards it is enabled.

