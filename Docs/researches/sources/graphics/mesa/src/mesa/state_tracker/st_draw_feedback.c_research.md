# Research: sources/graphics/mesa/src/mesa/state_tracker/st_draw_feedback.c

Source group: `group-021632-32db9ac3b693`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_texture.c`
- **Purpose:** Core state-tracker implementation for OpenGL texture lifecycle and data movement: allocation/finalization, (compressed) upload/download, copy/clear, texture view, sparse commitment, and memory-object-backed storage.
- **Important symbols/configuration:**  
  `gl_target_to_pipe`, `st_get_blit_mask`, `st_AllocTextureImageBuffer`, `st_Tex(Sub)Image`, `st_CompressedTex(Sub)Image`, `st_GetTexSubImage`, `st_CopyTexSubImage`, `st_finalize_texture`, `st_texture_storage`, `st_TextureView`, `st_TexturePageCommitment`; feature gates via `st_context` flags (`prefer_blit_based_texture_transfer`, `allow/force_compute_based_texture_transfer`, `has_*` compressed-format booleans, ASTC denorm handling).
- **Dependencies:** Heavy use of Mesa core (`texstore`, `teximage`, pixelstore/PBO helpers, format utils, decompressor/compressor helpers) and Gallium (`pipe_resource`, `pipe_transfer`, `blit`, `surface`, `sampler_view`, `screen->is_format_supported`), plus CSO/meta state.
- **Integration role:** Bridge layer between GL API semantics and Gallium resources; central for correctness/perf of texture IO and format conversion. Cooperates closely with `st_context` capability probing and PBO shader helpers.
- **Risks:**  
  Many fallback branches with subtle behavior differences (CPU decode/transcode vs blit vs compute); format reinterpret/swizzle edge cases; map/unmap lifetime and stride math; layered/cubemap coordinate remapping; synchronization hazards around shader-image PBO download and explicit barriers.
- **Study notes:** Trace call chains by operation type (`TexImage`, `GetTexSubImage`, `CopyTexSubImage`) and mark decision points: fast memcpy, PBO shader path, blit path, CPU fallback. ASTC/ETC fallback logic and `compressed_data` ownership are key for debugging compressed-format issues.

## `sources/graphics/mesa/src/mesa/state_tracker/st_cb_texture.h`
- **Purpose:** Public state-tracker texture callback interface.
- **Important symbols/configuration:** Declares all texture entry points used by driver dispatch (`st_TexImage`, `st_GetTexSubImage`, `st_finalize_texture`, storage/sparse APIs, memory-object storage binding).
- **Dependencies:** `gl_context`, texture/image/renderbuffer types, Gallium `pipe_context`, Mesa `mesa_format`.
- **Integration role:** Contract between state-tracker modules and Mesa driver function table setup.
- **Risks:** Header/API drift from `st_cb_texture.c` can silently break callback wiring.
- **Study notes:** Use this file as the operation index before diving into `st_cb_texture.c`.

## `sources/graphics/mesa/src/mesa/state_tracker/st_context.c`
- **Purpose:** `st_context` creation/destruction, capability probing, driver flag wiring, state invalidation translation, and zombie-resource cleanup.
- **Important symbols/configuration:**  
  `st_create_context(_priv)`, `st_destroy_context`, `st_invalidate_state`, `st_init_driver_flags`; sets texture/compression flags (`has_etc2`, `transcode_astc`, `astc_void_extents_need_denorm_flush`), transfer mode flags, shader-variant policy, and throttle/scheduler behavior.
- **Dependencies:** Mesa context/program/state systems, Gallium screen/pipe caps, CSO, draw/vbo helpers, st_* subsystems (pbo, shader cache, texcompress compute).
- **Integration role:** Central initialization nexus that determines later runtime paths (especially texture transfer/compression behavior in `st_cb_texture.c`).
- **Risks:** Capability mis-detection can force wrong fast paths; complex destruction ordering (glthread, hash walks, sampler views/shaders across shared contexts) is sensitive to threading/reference bugs.
- **Study notes:** Map each `screen->caps`/`is_format_supported` assignment to downstream branch points in texture/draw code.

## `sources/graphics/mesa/src/mesa/state_tracker/st_context.h`
- **Purpose:** Defines `struct st_context` and exported context-level APIs/utilities.
- **Important symbols/configuration:**  
  `st_context` fields for pipeline state caches, feature booleans, PBO helper state, texture compression helpers, readpix/drawpix caches, throttling, zombie lists, shader/resource tracking.
- **Dependencies:** Mesa core types, Gallium types, CSO, utility containers/synchronization.
- **Integration role:** Shared state backbone consumed by nearly all state-tracker modules.
- **Risks:** Large mutable struct raises coupling risk; field semantics must stay consistent with init code in `st_context.c`.
- **Study notes:** Treat as a “runtime map”; when analyzing behavior, first locate controlling booleans/caches here.

## `sources/graphics/mesa/src/mesa/state_tracker/st_copytex.c`
- **Purpose:** Helper for copying winsys framebuffer content to textures (used by APIs like `wglBindTexImageARB` workflows).
- **Important symbols/configuration:** `st_copy_framebuffer_to_texture`; saves/restores read FBO and read buffer; chooses `CopyTexImage` vs `CopyTexSubImage` based on existing level dimensions.
- **Dependencies:** Mesa API entrypoints (`_mesa_*`) and framebuffer/texture query functions.
- **Integration role:** Thin utility path bridging window-system buffer capture into texture objects.
- **Risks:** Temporary global read-FBO/read-buffer state mutation; assumes correct caller context and target/face validity.
- **Study notes:** Good reference for API-level copy semantics without Gallium-level blit complexity.

## `sources/graphics/mesa/src/mesa/state_tracker/st_copytex.h`
- **Purpose:** Declaration header for framebuffer-to-texture copy helper.
- **Important symbols/configuration:** `st_copy_framebuffer_to_texture` signature.
- **Dependencies:** `util/glheader.h`.
- **Integration role:** Minimal interface for users of this helper.
- **Risks:** Low; mostly declaration consistency.
- **Study notes:** None beyond signature lookup.

## `sources/graphics/mesa/src/mesa/state_tracker/st_debug.c`
- **Purpose:** Initializes global ST debug flag bitmask from `ST_DEBUG` environment option.
- **Important symbols/configuration:** `ST_DEBUG` global, `st_debug_flags[]`, `DEBUG_GET_ONCE_FLAGS_OPTION`, `st_debug_init`.
- **Dependencies:** Mesa debug utilities and state-tracker debug header.
- **Integration role:** Enables runtime diagnostics/fallback tracing across state-tracker modules.
- **Risks:** Shared global flag means coarse-grained debugging; no per-context granularity.
- **Study notes:** Check `fallback`/`nir`/`tgsi` flags when diagnosing texture transfer path choices.

## `sources/graphics/mesa/src/mesa/state_tracker/st_debug.h`
- **Purpose:** Debug flag definitions and lightweight conditional logging helper.
- **Important symbols/configuration:** `DEBUG_*` bit definitions, `ST_DBG(flag, fmt, ...)`.
- **Dependencies:** compiler/debug utility headers.
- **Integration role:** Common debug macro surface used throughout state tracker.
- **Risks:** Logging paths are runtime-gated but still global; careless use can add hot-path overhead when enabled.
- **Study notes:** Correlate bit meanings with `st_debug.c` option strings.

## `sources/graphics/mesa/src/mesa/state_tracker/st_draw.c`
- **Purpose:** Main draw submission path from Mesa VBO to Gallium, including direct/indirect/multimode draws and small utility quad draws.
- **Important symbols/configuration:**  
  `st_prepare_draw`, `st_draw_gallium`, `st_indirect_draw_vbo`, `rewrite_partial_stride_indirect`, `st_draw_quad`, hw-select wrappers; uses `st_context_add_work` for scheduler/resource-pruning cadence.
- **Dependencies:** Mesa VBO/core state, Gallium `pipe_draw_*`, CSO, uploader utilities, draw module for hw-select helpers.
- **Integration role:** Performance-critical render submission bridge; also coordinates state validation and cache invalidations before draws.
- **Risks:** Indirect draw edge handling (partial stride rewrite), index/restart setup correctness, and state invalidation completeness can affect correctness/perf.
- **Study notes:** For draw bugs, inspect `st_prepare_draw` state mask and indirect command handling first.

## `sources/graphics/mesa/src/mesa/state_tracker/st_draw.h`
- **Purpose:** Public interface for draw submission helpers.
- **Important symbols/configuration:** Prototypes for normal, feedback, hw-select draw paths; `pointer_to_offset` utility.
- **Dependencies:** GL headers and forward declarations.
- **Integration role:** Shared draw API between state-tracker modules and driver function setup.
- **Risks:** `pointer_to_offset` truncates to 32-bit by design; safe only where API expects VBO-relative 32-bit offsets.
- **Study notes:** Header gives the canonical entry points for all ST draw paths.

## `sources/graphics/mesa/src/mesa/state_tracker/st_draw_feedback.c`
- **Purpose:** Software/draw-module path for `GL_FEEDBACK`, `GL_SELECT`, and `glRasterPos` style transformed-vertex capture.
- **Important symbols/configuration:**  
  `st_feedback_draw_vbo`, `st_feedback_draw_vbo_multi_mode`; explicit mapping of VBO/IB/UBO/SSBO/sampler/image resources into draw module; use of `st_get_common_variant(... is_draw_shader=true)`.
- **Dependencies:** draw module internals (`draw_context`, `draw_set_*`, `draw_vbo`), state tracker array/program setup helpers, Gallium buffer mapping APIs.
- **Integration role:** Legacy/compatibility rendering mode implementation outside normal hardware pipeline submission.
- **Risks:** High complexity in resource map/unmap bookkeeping; many mapped-resource paths increase leak or stale-pointer risk if early exits are added incorrectly.
- **Study notes:** When debugging feedback/select issues, verify vertex variant selection and resource mapping symmetry (map/unmap pairs) before shader logic.

