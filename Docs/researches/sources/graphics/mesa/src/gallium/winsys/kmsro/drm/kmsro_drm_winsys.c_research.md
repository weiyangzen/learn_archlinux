# Research: sources/graphics/mesa/src/gallium/winsys/kmsro/drm/kmsro_drm_winsys.c

Source group: `group-021359-3bff3ae25f72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/winsys/kmsro/drm/kmsro_drm_public.h`

**Purpose**
- Public winsys interface for KMSRO DRM screen creation.
- Exposes a single constructor used by other Mesa/Gallium components.

**Important symbols / configuration**
- `struct pipe_screen *kmsro_drm_screen_create(int kms_fd, const struct pipe_screen_config *config);`
- Forward declarations: `pipe_screen`, `pipe_screen_config` (keeps header lightweight).

**Dependencies**
- No includes in this header; depends on external definitions at link/compile time.

**Integration role**
- Entry point for creating a Gallium `pipe_screen` tied to a KMS fd in render-only setups.

**Risks**
- API is minimal; callers must provide valid `kms_fd` and config.
- No explicit ownership/lifetime notes in header, so misuse risk is documentation-based.

**Study notes**
- Treat this as the contract; implementation details are in `kmsro_drm_winsys.c`.

---

## `sources/graphics/mesa/src/gallium/winsys/kmsro/drm/kmsro_drm_winsys.c`

**Purpose**
- Implements KMSRO screen creation by probing compatible render-capable DRM devices and selecting a backend Gallium driver.

**Important symbols / configuration**
- `kmsro_ro_destroy(struct renderonly *ro)`: closes `gpu_fd`, destroys `bo_map`, frees `ro`.
- `kmsro_drm_screen_create(...)`: main flow:
  - Gets compatible render device fds via `pipe_loader_get_compatible_render_capable_device_fds`.
  - For each candidate, allocates `renderonly`, duplicates fd, gets kernel driver name.
  - Dispatches to backend-specific `*_screen_create_renderonly` based on driver string:
    - `"asahi"`, `"etnaviv"`, `"msm"` (freedreno), `"lima"`, `"panfrost"`/`"panthor"`, `"v3d"`, `"vc4"`.
  - Optional fallback to Zink (`GALLIUM_ZINK`) if no native screen created.
  - Validates `screen->caps.graphics`; destroys non-graphics screens and continues.
- Build-time feature gates:
  - `GALLIUM_ASAHI`, `GALLIUM_ETNAVIV`, `GALLIUM_FREEDRENO`, `GALLIUM_LIMA`, `GALLIUM_PANFROST`, `GALLIUM_V3D`, `GALLIUM_VC4`, `GALLIUM_ZINK`.

**Dependencies**
- DRM/user-space: `xf86drm.h`, `loader.h`.
- Gallium/pipe-loader/renderonly/util:
  - `pipe/p_screen.h`, `pipe-loader/pipe_loader.h`, `renderonly/renderonly.h`, `util/u_memory.h`.
- Driver public headers for each backend (`*_drm_public.h`).

**Integration role**
- Acts as a routing layer between KMS-only display device and render-capable GPU driver.
- Centralizes per-driver renderonly buffer-import strategy:
  - `renderonly_create_gpu_import_for_resource` vs `renderonly_create_kms_dumb_buffer_for_resource` vs panfrost-specific helper.
- Provides a single, generic KMSRO entry point consumed through the public header.

**Risks**
- Resource/lifetime complexity:
  - Success path relies on backend `screen` destruction path to eventually call `ro->destroy`; leaks depend on backend correctness.
- Driver-name string matching is brittle to naming changes.
- Feature-gated code can silently skip drivers if not compiled in.
- Fallback to Zink may mask missing native driver support (behavioral difference, not necessarily failure).

**Study notes**
- Key behavior is “probe multiple render fds, pick first graphics-capable screen.”
- `dup()` on candidate fds isolates ownership from cleanup loop.
- VC4 comment explains PRIME sharing + linear BO requirement for scanout path.

---

## `sources/graphics/mesa/src/gallium/winsys/kmsro/drm/meson.build`

**Purpose**
- Builds and exports the KMSRO DRM winsys static library and dependency object for Gallium integration.

**Important symbols / configuration**
- `libkmsrowinsys = static_library('kmsrowinsys', files('kmsro_drm_winsys.c'), ...)`
- Uses include dirs spanning source/include/loader/gallium trees.
- `link_with : libloader`
- `c_args : [renderonly_drivers_c_args]`
- `gnu_symbol_visibility : 'hidden'`
- `dependencies: [dep_libdrm, idep_mesautil]`
- `driver_kmsro = declare_dependency(...)` with compile arg `-DGALLIUM_KMSRO`.

**Dependencies**
- Build-time: Meson targets/vars (`libloader`, `dep_libdrm`, `idep_mesautil`, include dir vars).
- Runtime implications derive from linked libdrm/loader stack.

**Integration role**
- Provides a reusable dependency (`driver_kmsro`) for other Gallium targets to enable KMSRO path.
- Compile define `GALLIUM_KMSRO` flags consumers that KMSRO support is present.

**Risks**
- Misconfigured `renderonly_drivers_c_args` or missing optional driver defines can change runtime backend availability.
- Hidden symbol visibility can break external linkage if unexpected symbols are needed (intentional for internal static use).

**Study notes**
- This file controls whether KMSRO winsys is available at all in a given Mesa build configuration.

