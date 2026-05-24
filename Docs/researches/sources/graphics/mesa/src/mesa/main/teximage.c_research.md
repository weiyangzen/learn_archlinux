# Research: sources/graphics/mesa/src/mesa/main/teximage.c

Source group: `group-021621-eb61a93ba35f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/main/teximage.c`

### Purpose
Core Mesa texture-image control path for API entrypoints and validation across:
- image specification (`TexImage*`, `CompressedTexImage*`, DSA/EXT variants),
- sub-image updates (`TexSubImage*`, compressed sub-image variants),
- copy-from-framebuffer (`CopyTexImage*`, `CopyTexSubImage*`),
- clear ops (`ClearTexImage`, `ClearTexSubImage`),
- EGL image binding (`EGLImageTarget*`),
- texture buffer binding (`TexBuffer*`),
- multisample texture allocation/storage (`TexImage*Multisample`, `TexStorage*Multisample`).

It centralizes spec error checks, format/target legality, dimension checks, swizzle computation, mipmap regeneration, and driver handoff.

### Important symbols / configuration
- Target/shape helpers:
  - `_mesa_is_proxy_texture`, `_mesa_is_array_texture`, `_mesa_is_cube_map_texture`
  - `_mesa_max_texture_levels`, `_mesa_get_texture_dimensions`, `_mesa_tex_target_is_layered`
  - `_mesa_get_texture_layers`, `_mesa_get_tex_max_num_levels`
- Format handling:
  - `adjust_for_oes_float_texture`, `oes_float_internal_format`
  - `compute_texture_format_swizzle`, `_mesa_update_teximage_format_swizzle`
  - `_mesa_choose_texture_format`, `_mesa_legal_texture_base_format_for_target`
  - `_mesa_target_can_be_compressed`, `_mesa_format_no_online_compression`
- Validation funnels:
  - `texture_error_check`, `compressed_texture_error_check`
  - `texsubimage_error_check`, `copytexture_error_check`, `copytexsubimage_error_check`
  - `error_check_subtexture_dimensions`
- Core execution funnels:
  - `teximage(...)` (shared body for TexImage/compressed variants + no_error paths)
  - `texturesubimage(...)`, `compressed_tex_sub_image(...)`
  - `copyteximage(...)`, `copy_texture_sub_image(...)`
  - `texture_image_multisample(...)`
- Object/image lifecycle:
  - `_mesa_get_tex_image`, `_mesa_clear_texture_image`, `_mesa_delete_texture_image`
  - `_mesa_update_fbo_texture` (revalidates FBO attachments)
  - `check_gen_mipmap` (auto mipmap generation)
- Texture buffer mapping:
  - `_mesa_get_texbuffer_format`, `_mesa_validate_texbuffer_format`, `texture_buffer_range`
- Feature gates via `ctx->Extensions`, context profile/version checks, and `KHR_no_error` split wrappers (`*_no_error`).

### Dependencies
- Mesa core/state: context, texture object/image structs, format utilities, pixelstore/PBO validation, framebuffer completeness.
- State tracker (`st_*`): actual storage allocation/upload/copy/clear, EGL image handling, sampler view invalidation, mipmap generation.
- Screen caps/constants:
  - texture limits (`MaxTextureSize`, `MaxCubeTextureLevels`, etc.),
  - memory cap (`ctx->screen->caps.max_texture_mb`),
  - alignment (`TextureBufferOffsetAlignment`).
- Extension-driven behavior: large matrix including `ARB_texture_storage`, `ARB_texture_multisample`, `EXT_texture_array`, `KHR ASTC`, `OES_*`, `EXT_dsa`, `ARB_bindless_texture`, etc.

### Integration role
This file is the main bridge between GL API semantics and backend driver operations:
- normalizes many API variants into shared internal pipelines,
- enforces GL/ES/extension-specific correctness before touching driver state,
- updates dependent systems (FBO completeness, sampler/swizzle state, driver dirty bits),
- keeps texture object mutability/immutability and bindless handle constraints coherent.

### Risks / tricky areas
- Spec-variant complexity (desktop GL vs GLES, core vs compat, extension overrides) creates high regression risk in error-path behavior.
- Swizzle/depth-mode logic (especially GLSL 1.30+ depth-mode workaround) can subtly affect shader-visible sampling results.
- Compressed format target legality is nuanced (ETC2/ASTC/BPTC/S3TC, 3D/cube-map-array rules).
- Border handling is emulated by stripping; correctness differs from true border-support hardware.
- Copy paths optimize to avoid reallocation; mismatch detection errors here can cause stale storage or slow paths.
- DSA/EXT DSA/current-binding modes share bodies with mode flags; incorrect mode/target pairing can misreport errors.
- Frequent lock/unlock and state invalidation paths must remain ordered to avoid races/stale FBO/sampler views.

### Study notes
- Read by pipeline: `teximage` -> `texture_error_check` -> format choice -> dimension/proxy checks -> `st_TexImage`/`st_CompressedTexImage` -> mipmap/FBO/swizzle updates.
- Track error policy differences:
  - `*_no_error` entrypoints skip checks but still call core execution helpers.
  - Some checks intentionally return different error enums by profile/version.
- For debugging format issues, inspect:
  - chosen `TexFormat`,
  - `_BaseFormat` and computed swizzles,
  - integer/normalized/sRGB compatibility checks,
  - compression layout gates in `_mesa_target_can_be_compressed`.
- For FBO-related issues after texture redefine, follow `_mesa_update_fbo_texture` + `check_rtt_cb` path.

