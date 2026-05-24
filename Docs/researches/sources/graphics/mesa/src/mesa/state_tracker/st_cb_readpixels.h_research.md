# Research: sources/graphics/mesa/src/mesa/state_tracker/st_cb_readpixels.h

Source group: `group-021631-b8e7aa12c443`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_copyimage.c`
- **Purpose:** Implements `st_CopyImageSubData` for GL copy-image paths, including fast Gallium copies/blits, format-swizzle reinterpretation, and CPU fallback for compressed/fallback formats.
- **Important symbols/configuration:** `get_canonical_format`, `canonical_format_from_bits`, `swizzled_copy`, `handle_complex_copy`, `copy_image`, `fallback_copy_image`, `st_CopyImageSubData`; special handling for `B10G10R10A2`, `G8R8`, `G16R16`; uses `screen->get_canonical_format` if provided.
- **Dependencies:** `st_context`, texture mapping helpers, Gallium `pipe->blit` / `resource_copy_region`, `util_format_description`, Mesa format/block helpers, `st_compressed_format_fallback`.
- **Integration role:** Core state-tracker bridge for `glCopyImageSubData`-style operations across textures/renderbuffers with immutable texture level/layer remapping.
- **Risks:** Many format corner cases; asserts on “unknown” canonical mappings; temporary texture path adds cost and failure points; compressed/uncompressed dimension math in fallback is easy to regress.
- **Study notes:** Trace decision tree: identical/compressed -> direct copy; known complex conversions -> 2-blit temp path; otherwise canonical swizzle copy. Verify level/layer adjustments for immutable textures.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_copyimage.h`
- **Purpose:** Declares `st_CopyImageSubData`.
- **Important symbols/configuration:** Single external entrypoint signature covering texture-image and renderbuffer source/destination variants.
- **Dependencies:** `gl_context`, `gl_texture_image`, `gl_renderbuffer`.
- **Integration role:** Public state-tracker callback interface used by higher GL dispatch code.
- **Risks:** None in header itself; ABI/signature must stay aligned with implementation.
- **Study notes:** Use as anchor to locate copy-image call chain in state tracker.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_drawpixels.c`
- **Purpose:** Implements `glDrawPixels` and `glCopyPixels` via textured-quad meta rendering, with shader variants for color/depth/stencil and several software fallbacks.
- **Important symbols/configuration:** `USE_DRAWPIXELS_CACHE`, drawpixels cache helpers, NIR builders (`make_drawpix_z_stencil_program_nir`, `make_drawpix_zs_to_color_program_nir`), `st_make_passthrough_vertex_shader`, `draw_textured_quad`, `st_DrawPixels`, `st_CopyPixels`, `blit_copy_pixels`, `draw_stencil_pixels`, `copy_stencil_pixels`.
- **Dependencies:** Mesa pixel transfer/pack/unpack paths, Gallium CSO state setup, sampler views/swizzles, NIR shader generation, read/draw framebuffer orientation handling.
- **Integration role:** Legacy GL pixel rectangle commands are translated into Gallium operations while preserving GL pixel-transfer semantics and fragment pipeline behavior.
- **Risks:** Large meta-state footprint (many invalidation points), orientation/zoom/scissor interactions, stencil export capability branching, cache correctness depends on unpack/pixelmap/pointer identity assumptions.
- **Study notes:** Separate fast paths: direct blit for trivial `CopyPixels`; otherwise temp texture + quad draw. For `DrawPixels`, texture upload path plus optional pixelmap sampler.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_drawpixels.h`
- **Purpose:** Exposes drawpixels/copypixels entrypoints and teardown helpers.
- **Important symbols/configuration:** `st_DrawPixels`, `st_CopyPixels`, `st_make_passthrough_vertex_shader`, `st_destroy_drawpix`.
- **Dependencies:** GL and ST context types.
- **Integration role:** Interface between state-tracker setup and command handlers.
- **Risks:** Header/implementation drift.
- **Study notes:** Useful map of externally used drawpixels lifecycle functions.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_drawtex.c`
- **Purpose:** Implements `GL_OES_draw_tex` by emitting a quad with generated passthrough VS variants and existing fragment pipeline.
- **Important symbols/configuration:** static shader cache (`CachedShaders`, `lookup_shader`), `slot_to_vert_attrib`, `st_DrawTex`, `st_destroy_drawtex`.
- **Dependencies:** ST meta state validation, stream uploader (`u_upload_alloc`), CSO state, texture unit state (`CropRect`, enabled 2D units), passthrough VS generation.
- **Integration role:** Provides ES extension path for screen-aligned textured rectangle drawing with per-unit texcoords and optional color varying.
- **Risks:** Global static shader cache is not per-context (comment notes this), so lifetime/thread/context isolation assumptions matter; relies on texture target checks and crop rect normalization.
- **Study notes:** Follow attribute packing order (`pos`, optional `col`, then texcoords) and matching `slots[]` fed into passthrough VS creation.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_drawtex.h`
- **Purpose:** Declares drawtex entrypoint and cleanup.
- **Important symbols/configuration:** `st_DrawTex`, `st_destroy_drawtex`.
- **Dependencies:** `gl_context`, `st_context`.
- **Integration role:** Public hook for OES draw tex implementation.
- **Risks:** Minimal.
- **Study notes:** Start here when tracing `GL_OES_draw_tex` dispatch.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_eglimage.c`
- **Purpose:** Handles EGLImage import/validation/binding for textures and renderbuffers, including native and emulated YUV/multi-plane format support.
- **Important symbols/configuration:** `st_get_egl_image`, `st_bind_egl_image`, `st_egl_image_target_renderbuffer_storage`, `st_validate_egl_image`; format-support helpers (`is_format_supported`, `is_fmt_as_*`, etc.); `native_supported` flag and `RequiredTextureImageUnits` selection.
- **Dependencies:** frontend screen EGL hooks (`get_egl_image`, `validate_egl_image`), Gallium format support queries, Mesa texture object/image initialization, sampler view invalidation, resource change notification.
- **Integration role:** Central interop glue for `EGLImageTargetTexture2D/RenderbufferStorage` and EXT_EGL_image_storage behavior in state tracker.
- **Risks:** Complex format matrix and emulation branches; wrong `RequiredTextureImageUnits` or Mesa format mapping can break sampling/shader expectations; compression-rate and target mismatch handling is strict.
- **Study notes:** Distinguish “native format supported” from “sampling emulation possible”; bind path sets yuv colorspace/range and level/layer overrides that downstream sampling depends on.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_eglimage.h`
- **Purpose:** Declares EGL image validation/get/bind/renderbuffer-storage APIs.
- **Important symbols/configuration:** `st_validate_egl_image`, `st_get_egl_image`, `st_bind_egl_image`, `st_egl_image_target_renderbuffer_storage`.
- **Dependencies:** GL context and ST EGL image structs.
- **Integration role:** Public interface for EGL interop in state tracker.
- **Risks:** Signature compatibility is critical for extension paths.
- **Study notes:** Good checklist of EGLImage operations implemented in ST.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_feedback.c`
- **Purpose:** Implements GL `GL_FEEDBACK` and software `GL_SELECT` render modes using custom `draw` pipeline rasterize stages.
- **Important symbols/configuration:** `feedback_stage` struct, feedback callbacks (`feedback_point/line/tri`), selection callbacks (`select_point/line/tri`), stage constructors, `st_RenderMode`.
- **Dependencies:** `draw` module stages, Mesa feedback/select helpers (`_mesa_feedback_token`, `_mesa_update_hitflag`), VBO draw function switching, ST draw function init.
- **Integration role:** Swaps normal rendering with token/hit-record generation paths; toggles between HW select and SW select depending on capability.
- **Risks:** Mode transitions must restore correct draw hooks; relies on vertex program output mapping for color/texcoord in feedback; stipple token sequencing behavior is stateful.
- **Study notes:** `st_RenderMode` is the orchestration point; observe separate paths for `GL_RENDER`, `GL_SELECT` (HW/SW), and `GL_FEEDBACK`.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_feedback.h`
- **Purpose:** Declares render mode switch handler.
- **Important symbols/configuration:** `st_RenderMode`.
- **Dependencies:** GL context types.
- **Integration role:** Entrypoint called when GL render mode changes.
- **Risks:** None in header.
- **Study notes:** Single-function API; behavior is fully in `.c`.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_flush.c`
- **Purpose:** Implements flush/finish and GPU reset-status plumbing for state tracker.
- **Important symbols/configuration:** `st_flush`, `st_finish`, `st_glFlush`, `st_glFinish`, reset mapping helper, reset callback install/query (`st_install_device_reset_callback`, `st_get_graphics_reset_status`), `st_init_flush_functions`.
- **Dependencies:** Gallium `pipe->flush`, fence wait/reference, manager front/swap flush hooks, context-lost dispatch setup, pipe reset-status APIs.
- **Integration role:** Central synchronization boundary between GL commands and driver execution; exposes ARB_robustness-style reset status through DD table.
- **Risks:** Incorrect reset-status lifecycle could miss or duplicate loss reporting; flush semantics must avoid hidden synchronization (explicitly documented in code).
- **Study notes:** Distinguish API-level `glFlush/glFinish` wrappers from internal `st_flush/st_finish`; note periodic zombie cleanup in `st_flush`.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_flush.h`
- **Purpose:** Declares flush/finish and reset-callback APIs.
- **Important symbols/configuration:** `st_glFlush`, `st_glFinish`, `st_flush`, `st_finish`, `st_install_device_reset_callback`, `st_init_flush_functions`.
- **Dependencies:** ST, pipe, and GL forward declarations.
- **Integration role:** Shared interface for command dispatch and context initialization.
- **Risks:** None beyond declaration consistency.
- **Study notes:** Shows both GL-facing and internal flush entrypoints.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_rasterpos.c`
- **Purpose:** Implements `glRasterPos` using a custom draw stage that captures transformed point output and updates current raster attributes.
- **Important symbols/configuration:** `rastpos_stage`, `update_attrib`, `rastpos_point`, `new_draw_rastpos_stage`, `st_RasterPos`; builds a private VAO for position-only draw.
- **Dependencies:** `draw` pipeline stages, vertex program output mapping, VAO management helpers, ST draw preparation (`st_prepare_draw`, `st_feedback_draw_vbo`), framebuffer orientation.
- **Integration role:** Provides shader-aware raster position computation path when programmable vertex processing is active; falls back to core `_mesa_RasterPos` in fixed-function/simple cases.
- **Risks:** Correct output mapping (`result_to_output`) is essential; temporary VAO override and restoration must be exact to avoid state leakage.
- **Study notes:** Key behavior: only if point survives clipping does `RasterPosValid` become true; updates raster color/secondary/texcoords from VS outputs or current attrib defaults.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_rasterpos.h`
- **Purpose:** Declares raster position entrypoint.
- **Important symbols/configuration:** `st_RasterPos`.
- **Dependencies:** GL context and vector types.
- **Integration role:** Hook used by driver dispatch for raster-pos command.
- **Risks:** Minimal.
- **Study notes:** Single API surface.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_readpixels.c`
- **Purpose:** Implements optimized `glReadPixels` paths using staging blits, optional cached full-surface staging, and PBO shader-image download; falls back to Mesa slow path when needed.
- **Important symbols/configuration:** `ALWAYS_READPIXELS_CACHE`, `needs_integer_signed_unsigned_conversion`, `try_pbo_readpixels`, `blit_to_staging`, `try_cached_readpixels`, `st_ReadPixels`.
- **Dependencies:** read-renderbuffer lookup, format matching/selection, PBO helpers (`st_pbo_*`), CSO meta-state setup, Gallium blit/map APIs, framebuffer orientation and clipping logic.
- **Integration role:** Performance-critical readback bridge reducing stalls and format-conversion cost while preserving GL semantics.
- **Risks:** Many fallback gates; incorrect format/base-format checks or signed/unsigned conversion handling can produce wrong data; cache heuristics may under/over-trigger.
- **Study notes:** Fast path requires compatible source/destination formats and no slow-path conditions. PBO path uses fragment shader + image store and explicit memory barrier; non-PBO path maps staging texture then memcpy row-wise.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_readpixels.h`
- **Purpose:** Declares `st_ReadPixels`.
- **Important symbols/configuration:** Single function signature with format/type/pack parameters.
- **Dependencies:** GL context and pixelstore types.
- **Integration role:** Public state-tracker readpixels callback.
- **Risks:** Signature consistency only.
- **Study notes:** Entrypoint for tracing readback optimizations vs fallback paths.

