# Research: sources/graphics/mesa/src/gallium/winsys/freedreno/drm/freedreno_drm_public.h

Source group: `group-021356-d86182f5698d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/freedreno/drm/.editorconfig`

**Purpose**
- Enforces tab indentation for C/H files in this directory subtree.

**Important symbols/configuration**
- `[*.{c,h}]`
- `indent_style = tab`

**Dependencies**
- Tooling/editor support for `.editorconfig`; no runtime/build dependency.

**Integration role**
- Keeps style consistent with Mesa/Freedreno coding conventions in this winsys area.

**Risks**
- Minimal technical risk; potential formatting churn if contributors use editors not honoring EditorConfig.

**Study notes**
- Treat as style policy only; no functional impact.


### `sources/graphics/mesa/src/gallium/winsys/freedreno/drm/freedreno_drm_public.h`

**Purpose**
- Public interface for the Freedreno DRM winsys entry points used to create a Gallium screen and probe virtio native-context compatibility.

**Important symbols/configuration**
- `fd_drm_screen_create_renderonly(int drmFD, struct renderonly *ro, const struct pipe_screen_config *config)`
- `fd_drm_probe_nctx(int fd, const struct virgl_renderer_capset_drm *caps)`
- Forward declarations: `struct pipe_screen`, `struct renderonly`, `struct virgl_renderer_capset_drm`
- Include guard `__FREEDRENO_DRM_PUBLIC_H__`
- Includes `<stdbool.h>` for `bool`

**Dependencies**
- Gallium types (`pipe_screen`, `pipe_screen_config`) and renderonly abstraction (declared elsewhere).
- Virtio renderer capset DRM struct (declared elsewhere, concretely used in `.c`).

**Integration role**
- Boundary header exposing winsys hooks to other Mesa components without pulling full private definitions.

**Risks**
- API mismatch risk if forward-declared types/signatures diverge from definitions in included upstream headers.
- No inline documentation here for ownership/lifetime expectations of `ro`/screen objects.

**Study notes**
- Pair with implementation and callers to confirm lifecycle and error-handling behavior.


### `sources/graphics/mesa/src/gallium/winsys/freedreno/drm/freedreno_drm_winsys.c`

**Purpose**
- Implements Freedreno DRM winsys public functions:
  1. screen creation through Gallium’s shared screen cache/factory path,
  2. virtio native-context probing for MSM (Adreno/Freedreno) contexts.

**Important symbols/configuration**
- `fd_drm_screen_create_renderonly(...)` returns:
  - `u_pipe_screen_lookup_or_create(fd, config, ro, fd_screen_create);`
- `fd_drm_probe_nctx(...)` logic:
  - Reject unless `caps->context_type == VIRTGPU_DRM_CONTEXT_MSM`
  - Builds `struct fd_dev_id` from `caps->u.msm.{gpu_id, chip_id}`
  - Calls `fd_dev_info(&dev_id)` and accepts when `info.chip != 0`

**Dependencies**
- `util/u_screen.h` (`u_pipe_screen_lookup_or_create`)
- `freedreno/freedreno_screen.h` (`fd_screen_create`, `fd_dev_id`, `fd_dev_info`, `fd_dev_info` result type)
- `virtio/virtio-gpu/drm_hw.h` (`virgl_renderer_capset_drm`, `VIRTGPU_DRM_CONTEXT_MSM`)
- `util/u_inlines.h` (utility inlines; indirect helper dependency)

**Integration role**
- Connects DRM FD/renderonly path to Gallium screen instantiation/caching.
- Provides compatibility gate for virtio-gpu native context passthrough to Freedreno backend.

**Risks**
- `caps` is dereferenced without null-check; caller must guarantee non-null.
- Probe acceptance criterion is narrow (`info.chip != 0`); behavior depends on completeness/accuracy of Freedreno device tables.
- `fd` parameter is unused in `fd_drm_probe_nctx` currently; potential future intent vs. current no-op for FD validation.

**Study notes**
- Verify caller contracts around `caps` validity and thread-safety of screen cache path.
- Check how `u_pipe_screen_lookup_or_create` manages FD identity and resource lifetime in multi-process/virt contexts.


### `sources/graphics/mesa/src/gallium/winsys/freedreno/drm/meson.build`

**Purpose**
- Defines build target for Freedreno winsys static library in this directory.

**Important symbols/configuration**
- `static_library('freedrenowinsys', ...)`
- Sources:
  - `freedreno_drm_public.h`
  - `freedreno_drm_winsys.c`
  - `freedreno_xml_header_files`
- Include dirs: `inc_src`, `inc_include`, `inc_gallium`, `inc_gallium_aux`, `inc_gallium_drivers`, `inc_freedreno`
- `gnu_symbol_visibility : 'hidden'`
- Dependencies: `dep_libdrm`, `idep_mesautil`

**Dependencies**
- Build-system-level link/include deps on libdrm and Mesa util internal dep.
- Relies on externally defined Meson variables (`freedreno_xml_header_files`, include dir vars, dep vars).

**Integration role**
- Packages winsys implementation into a reusable static library consumed by broader Mesa/Freedreno build graph.

**Risks**
- Hidden symbol visibility can break linkage if expected exported symbols are not surfaced via higher-level linkage strategy.
- Correctness depends on parent Meson scope providing all referenced variables.

**Study notes**
- Confirm where `libfreedrenowinsys` is linked and whether any symbol export wrappers/shared libs expose needed entry points.

