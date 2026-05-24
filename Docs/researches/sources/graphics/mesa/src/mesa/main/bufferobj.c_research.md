# Research: sources/graphics/mesa/src/mesa/main/bufferobj.c

Source group: `group-021605-82b64b4d6215`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/main/blend.c`
- **Purpose:** Implements core color pipeline state APIs around blending, blend equations, blend color, alpha test, logic ops, color masks, and clamp-color behavior.
- **Important symbols/config:** `legal_src_factor`, `legal_dst_factor`, `validate_blend_factors`, `update_uses_dual_src`, `blend_func_separate[i]`, `legal_simple_blend_equation`, `advanced_blend_mode*`, `set_advanced_blend_mode`, `_mesa_ClampColor`, `_mesa_update_clamp_fragment_color`, `_mesa_init_color`.
- **Dependencies:** Heavy use of `gl_context` state (`ctx->Color`, `ctx->Light`, extensions/version checks), Mesa state macros (`FLUSH_VERTICES`, `ST_SET_STATE(S)`), and helpers from `blend.h` (`_mesa_flush_vertices_for_blend_adv/state`, colormask replication).
- **Integration role:** This is the main API-state front end that validates GL enums/rules per profile (desktop/GLES/extensions), updates per-buffer/per-context color state, and sets driver dirty bits so Gallium/state-tracker rebuilds pipeline state.
- **Risks:** Per-buffer vs global state toggles (`_BlendFuncPerBuffer`, `_BlendEquationPerBuffer`) can desync if changed inconsistently; advanced blend mode is intentionally disallowed in `BlendEquationSeparate*`; no-error entrypoints skip validation and rely on dispatch-layer guarantees.
- **Study notes:** Track the “changed?” fast paths first; then follow flush/dirty-bit paths; then compare error vs `_no_error` variants to understand required invariants.

## FILE: `sources/graphics/mesa/src/mesa/main/blend.h`
- **Purpose:** Public/internal declarations for blend/clamp helpers plus small inline state-transition utilities.
- **Important symbols/config:** `_mesa_get_advanced_blend_sh_constant`, `_mesa_advanded_blend_sh_constant_changed`, `_mesa_flush_vertices_for_blend_state`, `_mesa_flush_vertices_for_blend_adv`, `_mesa_replicate_colormask`.
- **Dependencies:** `util/blend.h` (pipe advanced blend enums), `context.h`, `extensions.h`, state-tracker headers/macros.
- **Integration role:** Centralizes the “flush correctly for advanced blend shader constant changes” rule so call sites in `blend.c` don’t duplicate subtle logic.
- **Risks:** The advanced-blend constant-change path is easy to miss; skipping `_NEW_COLOR` when needed would produce stale shader constants.
- **Study notes:** Read this header before `blend.c` so flush semantics around advanced blend equations are clear.

## FILE: `sources/graphics/mesa/src/mesa/main/blit.c`
- **Purpose:** Implements `glBlitFramebuffer` / `glBlitNamedFramebuffer` including validation, clipping, orientation handling, and Gallium `pipe->blit` emission.
- **Important symbols/config:** `_mesa_regions_overlap`, `compatible_color_datatypes`, `compatible_resolve_formats`, `validate_color_buffer`, `validate_depth_buffer`, `validate_stencil_buffer`, `blit_framebuffer`, `do_blit_framebuffer`, `blit_named_framebuffer`.
- **Dependencies:** Framebuffer/renderbuffer internals (`fbobject.h`, `framebuffer.h`, `renderbuffer.h`), format helpers, state tracker (`st_*` cache flush/validation), Gallium `pipe_blit_info`.
- **Integration role:** Bridges GL spec-level copy/resolve semantics (format/sample/filter/error behavior) to low-level Gallium blit commands, including per-draw-buffer color blits and depth/stencil combined/split paths.
- **Risks:** Profile-dependent multisample rules are nuanced (desktop vs GLES); Y-orientation transforms and scissor clipping are correctness-sensitive; no-error entrypoints bypass validation.
- **Study notes:** Follow execution in order: `blit_framebuffer` validation/mask pruning -> early outs -> `do_blit_framebuffer` coordinate transforms -> resource selection -> per-buffer `pipe->blit`.

## FILE: `sources/graphics/mesa/src/mesa/main/blit.h`
- **Purpose:** Tiny header exposing region-overlap utility for blit-related logic.
- **Important symbols/config:** `_mesa_regions_overlap(...)`.
- **Dependencies:** Only `util/glheader.h`.
- **Integration role:** Shared geometric helper for overlap tests without pulling in full blit implementation.
- **Risks:** Minimal; semantics are axis-aligned rectangle overlap with endpoints interpreted through min/max normalization.
- **Study notes:** Useful quick utility; not a stateful module.

## FILE: `sources/graphics/mesa/src/mesa/main/bufferobj.c`
- **Purpose:** Core buffer object subsystem: creation/deletion, binding, storage allocation, data upload/download, mapping/unmapping, clear/copy/invalidate, sparse page commitment, and multi-bind handling.
- **Important symbols/config:** `bufferobj_data` (allocation/reallocation core), `buffer_target_to_bind_flags`, `buffer_usage`, `validate_buffer_storage`, `validate_map_buffer_range`, `handle_bind_buffer_gen`, `DummyBufferObject`, zombie handling (`detach_ctx_from_buffer`, `unreference_zombie_buffers_for_ctx`), `delete_buffers`, `bind_*_buffers` families.
- **Dependencies:** Shared object hash/locking, reference counting utilities, Gallium resource/map APIs, state tracker dirty bits (`ST_NEW_*`, shader state sets), and many extension/profile gates.
- **Integration role:** Central ownership and state-binding layer for nearly all GPU buffer use-cases (VBO/IBO, UBO, SSBO, atomic, transform feedback, indirect, pixel pack/unpack, query buffers). It enforces GL error semantics and updates driver state dependencies.
- **Risks:** High complexity around cross-context lifetime/zombie cleanup and ABA prevention (`DeletePending`); partial-apply semantics in ARB_multi_bind paths; mapped-range legality rules (persistent vs non-persistent) are strict; resource size limited by 32-bit Gallium width (`>4GB` rejected here).
- **Study notes:** Treat this as several subsystems: lifecycle, storage/data path, map/unmap path, indexed binding path, and invalidation/sparse path. The `_no_error` wrappers are thin and assume prevalidated inputs.

## FILE: `sources/graphics/mesa/src/mesa/main/bufferobj.h`
- **Purpose:** API/internal declarations plus critical inline helpers for buffer mapping checks and reference management.
- **Important symbols/config:** `_mesa_bufferobj_mapped`, `_mesa_check_disallowed_mapping`, `_mesa_reference_buffer_object_` (private/shared-binding aware), `_mesa_reference_buffer_object`, `_mesa_reference_buffer_object_shared`, `_mesa_is_same_buffer_object`.
- **Dependencies:** `mtypes.h` and atomic refcount behavior expected by `gl_buffer_object` fields (`Ctx`, `CtxRefCount`, `RefCount`).
- **Integration role:** Defines invariants for safe refcount transitions and mapping legality that `bufferobj.c` and other modules rely on.
- **Risks:** Misuse of private vs shared reference helpers can corrupt lifetimes across shared contexts; mapping-check helper controls many spec-mandated INVALID_OPERATION paths.
- **Study notes:** Understand the `Ctx`/`CtxRefCount` optimization model first; it explains many non-obvious branches in deletion and binding logic.

