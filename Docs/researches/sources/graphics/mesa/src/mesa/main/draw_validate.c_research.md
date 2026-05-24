# Research: sources/graphics/mesa/src/mesa/main/draw_validate.c

Source group: `group-021607-173d815cda4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/main/debug_output.c`
- **Purpose:** Implements Mesa’s GL debug output subsystem (`ARB_debug_output`/`KHR_debug`): message filtering, callback dispatch, message log queue, and debug group stack.
- **Important symbols/configuration:** `gl_debug_state`, `gl_debug_group`, `gl_debug_namespace`, `gl_debug_message`; per-message enable masks by `(source,type,id,severity)`; `MAX_DEBUG_LOGGED_MESSAGES`, `MAX_DEBUG_GROUP_STACK_DEPTH`, `MAX_DEBUG_MESSAGE_LENGTH`; `GL_DEBUG_OUTPUT` and `GL_DEBUG_OUTPUT_SYNCHRONOUS_ARB` state.
- **Dependencies:** `gl_context` and mutex (`DebugMutex`), Gallium `pipe->set_debug_callback`, util debug callback types, list helpers, atomic ID generation (`p_atomic_*`), state queried by `enable.c`.
- **Integration role:** Central bridge between GL API entrypoints (`DebugMessageInsert/Control/Callback`, push/pop groups, log retrieval) and driver-level debug callback plumbing.
- **Risks:** Concurrency-sensitive lazy init and callback unlock path; copy-on-write group stack complexity; potential behavior surprises around dropped logs when full; OOM fallback uses synthetic message.
- **Study notes:** Trace lock/unlock boundaries (`_mesa_lock_debug_state`, `log_msg_locked_and_unlock`) first, then follow filtering (`debug_namespace_*`) and group push/pop lifecycle.

## FILE: `sources/graphics/mesa/src/mesa/main/debug_output.h`
- **Purpose:** Public internal interface for debug-output lifecycle and state access.
- **Important symbols/configuration:** Declares init/destroy, ID allocation, get/set debug state, message logging, callback update, and filter query helpers.
- **Dependencies:** `gl_context`, Mesa debug enums (`menums.h`), GL types.
- **Integration role:** Used by `enable.c` for `GL_DEBUG_OUTPUT*` toggles and by other Mesa code to emit filtered debug messages.
- **Risks:** Exposes `struct gl_debug_state *` in API signatures without struct definition here; callers must obey locking/ownership conventions in `.c`.
- **Study notes:** Pair each declaration with implementation in `debug_output.c` to understand expected calling context.

## FILE: `sources/graphics/mesa/src/mesa/main/depth.c`
- **Purpose:** Implements depth state API updates (`ClearDepth`, `DepthFunc`, `DepthMask`, `DepthBoundsEXT`) and depth-state initialization.
- **Important symbols/configuration:** `depth_func` validator; `ctx->Depth.{Test,Clear,Func,Mask,BoundsMin,BoundsMax}`; state flushes plus `ST_NEW_DSA`; `_mesa_update_allow_draw_out_of_order`.
- **Dependencies:** Core context/state macros (`FLUSH_VERTICES`, `ST_SET_STATE`), enum validation, state tracker flags.
- **Integration role:** Canonical mutation point for depth-related GL state consumed by draw pipeline.
- **Risks:** Wrong flush/state-flag sequencing would desync driver state; no-error entrypoint skips enum validation intentionally.
- **Study notes:** Compare no-error vs regular path and watch where out-of-order draw eligibility is recomputed.

## FILE: `sources/graphics/mesa/src/mesa/main/depth.h`
- **Purpose:** Minimal header for depth module initialization.
- **Important symbols/configuration:** `_mesa_init_depth(struct gl_context*)`.
- **Dependencies:** `gl_context`.
- **Integration role:** Called during context setup to seed default depth state.
- **Risks:** Thin interface; correctness depends entirely on caller ordering in context init.
- **Study notes:** Useful anchor when tracing context bootstrap sequence.

## FILE: `sources/graphics/mesa/src/mesa/main/dlist.h`
- **Purpose:** Defines display-list node format and core display-list management entrypoints.
- **Important symbols/configuration:** `union gl_dlist_node` compact 4-byte payload design with opcode/size header; helpers for list lookup, allocation, init, deletion, compile-time error reporting.
- **Dependencies:** GL scalar types, `gl_context`, display-list implementation in `dlist.c`.
- **Integration role:** ABI-like contract for display-list bytecode storage and execution infrastructure.
- **Risks:** Compact union packing assumptions are fragile across ABI/platform changes; pointer split/reassembly must remain consistent.
- **Study notes:** Read with `dlist.c` opcode enum and pointer save/load helpers to understand instruction layout.

## FILE: `sources/graphics/mesa/src/mesa/main/draw.c`
- **Purpose:** Main draw-command implementation layer: validates many draw variants, adapts GL semantics, and dispatches to Gallium/st.
- **Important symbols/configuration:** Validation helpers (`_mesa_validate_*`), primitive-mode checks, indirect draw checks, transform-feedback rules, `pipe_draw_info`/`pipe_draw_start_count_bias` construction, fast path via threaded context (`tc_add_draw_single_call`), VAO switching helpers.
- **Dependencies:** VAO/buffer state, draw validation state (`ValidPrimMask*`), transform feedback objects, Gallium draw APIs, state tracker (`st_prepare_draw`, `st_indirect_draw_vbo`), glthread marshal structs.
- **Integration role:** Central execution path for `DrawArrays/Elements`, instanced/multi/indirect/count/transform-feedback variants, and legacy helpers (`Rect*`, `EvalMesh*`).
- **Risks:** Large surface area with many spec corner cases (ES vs desktop, compatibility fallbacks, indexed alignment, buffer bounds); subtle correctness/perf coupling in fast paths.
- **Study notes:** Start from common flow (`FLUSH_FOR_DRAW` → varying inputs/state update → validate → draw dispatch) and map each API variant onto shared helpers.

## FILE: `sources/graphics/mesa/src/mesa/main/draw.h`
- **Purpose:** Shared draw-layer types and utility inline helpers.
- **Important symbols/configuration:** `_mesa_prim`, `_mesa_index_buffer`; VAO/varying-input setters; fast inline index-type helpers (`_mesa_get_index_size_shift`, `_mesa_is_index_type_valid`).
- **Dependencies:** GL types, `gl_context`, `gl_vertex_array_object`, `gl_buffer_object`.
- **Integration role:** Common contract used across draw execution/validation and related modules.
- **Risks:** Bit-trick validators assume enum encoding stability (`GL_UNSIGNED_BYTE/SHORT/INT` spacing).
- **Study notes:** These inlines are hot-path relevant; keep their assumptions in mind when auditing index handling.

## FILE: `sources/graphics/mesa/src/mesa/main/draw_validate.c`
- **Purpose:** Computes whether drawing is currently legal and which primitive modes are permitted, based on active API/state/shaders/extensions.
- **Important symbols/configuration:** `_mesa_update_valid_to_render_state`; outputs `ctx->ValidPrimMask`, `ctx->ValidPrimMaskIndexed`, `ctx->DrawPixValid`, `ctx->DrawGLError`.
- **Dependencies:** Framebuffer completeness, shader/pipeline validation, sampler validity, blending rules, transform feedback mode, tess/geometry compatibility, API profile distinctions.
- **Integration role:** Precomputed gate used by draw and draw-pixels paths for cheap runtime error decisions.
- **Risks:** Dense spec logic; regressions can silently over-restrict or under-restrict draws; mask/error coupling must stay consistent.
- **Study notes:** Best read as staged early-outs from “global invalid” to progressively constrained primitive mask.

## FILE: `sources/graphics/mesa/src/mesa/main/draw_validate.h`
- **Purpose:** Exposes draw-validation entrypoints and primitive-mode quick check.
- **Important symbols/configuration:** `_mesa_valid_prim_mode`, `_mesa_update_valid_to_render_state`, inline `_mesa_is_valid_prim_mode`.
- **Dependencies:** `mtypes.h` for `gl_context`.
- **Integration role:** Used by draw code and callers needing primitive enum legality checks.
- **Risks:** Header guard name (`API_VALIDATE_H`) is broader/legacy; keep consistent to avoid include confusion.
- **Study notes:** Distinguish simple enum validity (`SupportedPrimMask`) from full runtime legality (`ValidPrimMask*`).

## FILE: `sources/graphics/mesa/src/mesa/main/drawpix.c`
- **Purpose:** Implements legacy raster ops: `DrawPixels`, `CopyPixels`, and bitmap rendering.
- **Important symbols/configuration:** Uses `ctx->DrawPixValid`; pixel transfer update (`_mesa_update_pixel`); VP override (`_mesa_set_vp_override`); PBO access/mapping validation; render/feedback/select mode branching.
- **Dependencies:** framebuffer/readbuffer state, pixel packing/unpacking, state tracker backends (`st_DrawPixels`, `st_CopyPixels`, `st_Bitmap`), feedback subsystem.
- **Integration role:** Legacy GL pixel path outside normal vertex draw pipeline, but still governed by draw-validity state.
- **Risks:** Multiple early no-op/error paths are easy to break; strict integer-format and multisample FBO restrictions; raster-pos semantics are subtle.
- **Study notes:** Track common template: validate dims/type/state → optional PBO checks → backend call or feedback token emission.

## FILE: `sources/graphics/mesa/src/mesa/main/drawtex.c`
- **Purpose:** Implements `OES_draw_texture` entrypoints via shared `draw_texture`.
- **Important symbols/configuration:** Extension gate (`ctx->Extensions.OES_draw_texture`), width/height > 0 check, VP override, `ctx->DrawPixValid`, backend call `st_DrawTex`.
- **Dependencies:** core error/state helpers, state tracker drawtex callback.
- **Integration role:** Thin extension wrapper for textured screen-aligned draw operation.
- **Risks:** Minimal validation surface; relies on surrounding state correctness and backend implementation.
- **Study notes:** Useful as a compact example of extension-gated API wrappers in Mesa.

## FILE: `sources/graphics/mesa/src/mesa/main/enable.c`
- **Purpose:** Implements `glEnable/glDisable`, client-state enables, indexed enables, and `glIsEnabled*` queries across a large capability matrix.
- **Important symbols/configuration:** `_mesa_set_enable`, `_mesa_set_enablei`, `_mesa_update_derived_primitive_restart_state`; many state flush patterns and driver flags (`ST_NEW_*`); extension/profile gating for each enum; debug-output integration via `_mesa_set_debug_state_int` + `_mesa_update_debug_callback`.
- **Dependencies:** virtually all major subsystems (array/texture/light/fog/blend/depth/stencil/clip/program/framebuffer/debug/draw-validate).
- **Integration role:** Primary mutation/query gateway for GL capability bits, including derived-state recomputation and render-validity refresh.
- **Risks:** High churn hotspot with many spec-dependent branches; missing flush or missing `_mesa_update_valid_to_render_state` call can create latent rendering bugs.
- **Study notes:** When auditing a capability, verify three things: extension/API gate, correct flush+driver flags, and any dependent derived-state updates.

## FILE: `sources/graphics/mesa/src/mesa/main/enable.h`
- **Purpose:** Declares enable/disable helpers used across Mesa internals.
- **Important symbols/configuration:** `_mesa_set_enable`, `_mesa_set_enablei`, `_mesa_set_multisample`, `_mesa_set_framebuffer_srgb`, primitive-restart derived update.
- **Dependencies:** `gl_context`, GL scalar types.
- **Integration role:** Shared interface for state toggling from both API entrypoints and internal call sites.
- **Risks:** Interface is small but semantically heavy; callers must still ensure correct context/use phase.
- **Study notes:** Pair with `enable.c` to see which helpers are safe as internal utility vs full public behavior path.

## FILE: `sources/graphics/mesa/src/mesa/main/enums.h`
- **Purpose:** Declares enum-to-string and primitive-enum lookup helpers.
- **Important symbols/configuration:** `_mesa_enum_to_string(int nr)`, `_mesa_lookup_prim_by_nr(unsigned nr)`.
- **Dependencies:** corresponding enum tables/implementations elsewhere in Mesa.
- **Integration role:** Core diagnostics/error-path utility used widely for human-readable messages and primitive-name disambiguation.
- **Risks:** If enum tables drift from GL definitions, diagnostics become misleading.
- **Study notes:** `_mesa_lookup_prim_by_nr` exists specifically to avoid ambiguous names (e.g., `GL_FALSE` vs `GL_POINTS`).

