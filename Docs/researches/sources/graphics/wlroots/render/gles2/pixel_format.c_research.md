# Research: sources/graphics/wlroots/render/gles2/pixel_format.c

Source group: `group-022303-c06e01bf49ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/render/gles2/meson.build`

- **Purpose**: Build-gates and wires the GLES2 renderer submodule into wlroots only when both `glesv2` and internal `egl` support are available.
- **Important symbols/config**:
  - `glesv2 = dependency('glesv2', required: 'gles2' in renderers)`
  - `if not (glesv2.found() and internal_features['egl']) subdir_done()`
  - Optional shader tool discovery: `glslang = find_program(..., required: false, disabler: true)`
  - Feature flag export: `features += { 'gles2-renderer': true }`
  - Source registration: `pass.c`, `pixel_format.c`, `renderer.c`, `texture.c`, plus `subdir('shaders')`
- **Dependencies**: Meson dependency resolution (`glesv2`), internal feature map (`egl`), optional `glslang/glslangValidator`.
- **Integration role**: Entry point tying GLES2 backend code + shader generation into the render pipeline build.
- **Risks**:
  - Silent feature drop via `subdir_done()` can make GLES2 unavailable without obvious runtime signal.
  - Optional `glslang` may affect shader build path/validation behavior depending on shader subdir logic.
- **Study notes**: Follow into `render/gles2/shaders/` to confirm how `glslang` is consumed and whether fallback shader artifacts are pre-generated.

---

## `sources/graphics/wlroots/render/gles2/pass.c`

- **Purpose**: Implements GLES2 render-pass execution (`add_texture`, `add_rect`, `submit`) for rendering into a `wlr_buffer` FBO with optional timeline sync and GPU timing.
- **Important symbols/config**:
  - `render_pass_impl` (`submit`, `add_texture`, `add_rect`)
  - `begin_gles2_buffer_pass(...)`: checks GPU reset, binds FBO, sets projection, viewport/blend/scissor defaults.
  - `render_pass_submit(...)`: emits fence/timeline signal or `glFlush`, restores context, unlocks buffer.
  - `MAX_QUADS 86`: stack-batched rectangle triangulation in `render(...)`.
  - Syncobj integration: `wlr_drm_syncobj_timeline_export/import_sync_file`, `wlr_egl_create_sync`, `wlr_egl_wait_sync`.
  - Matrix helpers: `set_proj_matrix`, `set_tex_matrix` with transform handling for 90-degree cases.
- **Dependencies**: EGL context helpers, GLES2 API, pixman regions, wlroots matrix/transform utilities, DRM syncobj timeline APIs.
- **Integration role**: Core draw submission layer between high-level wlroots render-pass API and low-level GLES2 draw calls/shaders.
- **Risks**:
  - Early returns in texture wait/sync path can skip `pop_gles2_debug`/cleanup in some branches.
  - Uses `glFlush` (not `glFinish`) when no signal timeline: async completion assumptions depend on caller/backend sequencing.
  - Stack vertex batching relies on `MAX_QUADS` sizing correctness; changes require careful memory math.
- **Study notes**: Cross-read with `renderer.c` shader setup and `texture.c` target types to verify texture-target/shader pairing and fence lifetime expectations.

---

## `sources/graphics/wlroots/render/gles2/pixel_format.c`

- **Purpose**: Defines DRM↔GLES2 pixel-format mapping and capability filtering for texturing/SHM exposure.
- **Important symbols/config**:
  - Static `formats[]` table maps `drm_format` to `gl_format`, `gl_type`, optional `gl_internalformat`.
  - Endianness note: DRM little-endian vs GL interpretation (`ARGB8888` ↔ `GL_BGRA_EXT`).
  - Extension-gated support: `EXT_texture_type_2_10_10_10_REV`, `OES_texture_half_float_linear`, `EXT_texture_norm16`.
  - Lookup helpers: `get_gles2_format_from_drm`, `get_gles2_format_from_gl`.
  - SHM set export: `get_gles2_shm_formats` adds both `DRM_FORMAT_MOD_INVALID` and `DRM_FORMAT_MOD_LINEAR`.
- **Dependencies**: `drm_fourcc`, GLES2 extensions, wlroots pixel-format helpers (`pixel_format_has_alpha`, format info/set APIs).
- **Integration role**: Shared format authority used by texture upload/readback paths and renderer capability advertisement.
- **Risks**:
  - Static table is incomplete (`TODO: more pixel formats`), so valid platform formats may be unsupported.
  - Capability checks assume renderer init already enforced `GL_EXT_texture_format_BGRA8888`.
- **Study notes**: Validate consistency with `texture.c` read/write codepaths, especially fallback behavior when preferred read format is unavailable.

---

## `sources/graphics/wlroots/render/gles2/renderer.c`

- **Purpose**: Owns GLES2 renderer lifecycle: creation, extension/proc loading, shader program setup, buffer pass entry, timer support, and teardown.
- **Important symbols/config**:
  - `renderer_impl` hooks wlroots renderer API (`begin_buffer_pass`, `texture_from_buffer`, format queries, timer creation).
  - `wlr_gles2_renderer_create(...)`: hard requirements:
    - EGL `EXT_image_dma_buf_import`
    - GL `EXT_texture_format_BGRA8888`
    - GL `EXT_unpack_subimage`
  - Optional feature probes/proc loads:
    - `KHR_debug`, `OES_EGL_image[_external]`, `KHR_robustness`, `EXT_disjoint_timer_query`
  - Shader pipeline: `link_program(common_vert_src, quad/tex_*_frag_src)` and uniform/attrib location capture.
  - Buffer cache/addon model: `gles2_buffer_get_or_create`, `gles2_buffer_get_fbo`, addon destroy callback.
  - Timeline capability gate: requires EGL fence funcs + DRM `DRM_CAP_SYNCOBJ_TIMELINE`.
- **Dependencies**: EGL wrapper, Wayland lists/addons, DRM caps (`drmGetCap`), GLES2/GL extension APIs, embedded shader sources.
- **Integration role**: Central backend object connecting wlroots renderer abstraction to GLES2 runtime behavior and resources.
- **Risks**:
  - `load_gl_proc` aborts process if expected proc missing after extension check mismatch.
  - Extension-string parsing correctness is critical for all optional paths.
  - Error paths must keep GL debug group push/pop balanced; current code is careful but fragile to edits.
- **Study notes**: Compare with other wlroots renderers (e.g., Vulkan/Pixman) for feature parity and fallback semantics, especially timeline and readback support.

---

## `sources/graphics/wlroots/render/gles2/texture.c`

- **Purpose**: Implements GLES2 texture object creation/import/update/readback/destruction for wlroots textures from dmabuf or CPU pixel data.
- **Important symbols/config**:
  - `texture_impl` methods: `update_from_buffer`, `read_pixels`, `preferred_read_format`, `destroy`.
  - Creation paths:
    - `gles2_texture_from_dmabuf(...)` using EGLImage + `glEGLImageTargetTexture2DOES`
    - `gles2_texture_from_pixels(...)` using `glTexImage2D` with `GL_UNPACK_ROW_LENGTH_EXT`
  - Update path: `gles2_texture_update_from_buffer(...)` uses damage rectangles + `glTexSubImage2D`.
  - Readback path: `gles2_texture_read_pixels(...)` supports optional wait timeline and row-by-row fallback (no GLES2 `GL_PACK_ROW_LENGTH`).
  - FBO binding strategy: `gles2_texture_bind(...)` handles owned texture FBO, shared buffer FBO, and lazy FBO creation.
- **Dependencies**: Renderer/buffer internals, pixel-format mapping module, EGL context/sync helpers, pixman damage regions, DRM syncobj timeline.
- **Integration role**: Data plane for texture uploads/imports and readbacks used by renderer passes and external consumers.
- **Risks**:
  - Several early-return branches after `wlr_egl_make_current`/debug push can leave context/debug-stack handling inconsistent.
  - Readback uses `glFinish`, which is correctness-oriented but high-latency.
  - DMABUF imported textures set `drm_format = DRM_FORMAT_INVALID`, intentionally disabling CPU update path.
- **Study notes**: Audit cleanup symmetry in failure branches and verify whether upstream wrappers guarantee context restoration on all exits.

