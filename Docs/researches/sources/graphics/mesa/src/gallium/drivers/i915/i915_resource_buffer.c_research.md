# Research: sources/graphics/mesa/src/gallium/drivers/i915/i915_resource_buffer.c

Source group: `group-021045-15e235c08b62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/i915/.clang-format`
- **Purpose:** Local formatting override for this driver subtree.
- **Important config:** Inherits parent style, keeps formatting enabled, sets `ColumnLimit: 80`.
- **Integration role:** Ensures i915 files follow Mesa-wide style with a tighter width rule.
- **Risk:** Low; purely tooling, but mixed parent/local rules can cause churn if parent style changes.
- **Study note:** Check parent `.clang-format` to understand the full effective style.

## `sources/graphics/mesa/src/gallium/drivers/i915/TODO`
- **Purpose:** Informal backlog of known functional gaps and optimization ideas in `i915g`.
- **Important items:** depth offset/LIS7 uncertainty, GLX drawable issues, Y-tiling caveats, face support gaps, shader scheduling/constant optimizations, fragment discard, primitive continuation.
- **Integration role:** Captures historical pain points and unresolved architecture limits.
- **Risk:** Several items imply correctness issues (discard, front/back face, viewport updates) and long-standing technical debt.
- **Study note:** Cross-reference listed Mesa issue tracker label `i915g` for current status.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_batch.h`
- **Purpose:** Thin macro front-end for batch emission and flush operations.
- **Important symbols:** `BEGIN_BATCH`, `OUT_BATCH`, `OUT_BATCH_F`, `OUT_RELOC(_FENCED)`, `FLUSH_BATCH`, `i915_flush`.
- **Dependencies:** `i915_batchbuffer.h`, `i915_context.h`.
- **Integration role:** Central convenience layer used across blit/state/prim code to write GPU command streams.
- **Risk:** Macro-based API depends on in-scope `i915` variable; misuse can be subtle.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_batchbuffer.h`
- **Purpose:** Inline helpers over winsys batchbuffer operations.
- **Important symbols:** space/check helpers, dword/float/write emitters, reloc/validate/emit_start/restart wrappers.
- **Dependencies:** `i915_winsys` vtable methods, `util/u_debug.h`.
- **Integration role:** Core low-level command-buffer writing contract between driver and winsys.
- **Risk:** Relies on assertions for bounds; production behavior depends on assert policy and caller discipline.
- **Study note:** Track callsites of `validate_buffers`/`batchbuffer_reloc` to understand residency model.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_blit.c`
- **Purpose:** Implements 2D engine color fill and src-copy blits.
- **Important symbols:** `i915_fill_blit`, `i915_copy_blit`, `XY_COLOR_BLT_CMD`, `XY_SRC_COPY_BLT_CMD`, `BR13` setup by `cpp`.
- **Dependencies:** batch macros, regs, winsys reloc/validation.
- **Integration role:** Fast path for clear/copy-style operations outside 3D shader path.
- **Risks:** limited `cpp` handling; overlapping/negative-pitch caveat; buffer validation loop is delicate; source/dest synchronization correctness depends on winsys.
- **Study note:** Compare with `i915_clear_blitter` path usage and tiling constraints from TODO.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_blit.h`
- **Purpose:** Public prototypes for blit entry points.
- **Important symbols:** `i915_copy_blit`, `i915_fill_blit`.
- **Dependencies:** `i915_context.h` and winsys buffer types.
- **Integration role:** Shared interface used by render/clear/resource paths.
- **Risk:** API is low-level (raw pitches/offsets), so caller validation is critical.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_clear.c`
- **Purpose:** Implements clear via 3D `CLEAR_RECT` packets and fallback blitter-style clear dispatch.
- **Important symbols:** `i915_clear_emit`, `i915_clear_blitter`, `i915_clear_render`, `CLEARPARAM_*`.
- **Dependencies:** framebuffer state, format packing helpers, state emit, batch macros.
- **Integration role:** `pipe_context->clear` backend (selected in context create via debug flag).
- **Risks:** dual-pass clear when color/depth bpp differ adds complexity; explicit async flush heuristic may affect performance/order assumptions.
- **Study note:** Understand `fixup_swizzle` handling and why clear writes both packed native and 8888 values.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_context.c`
- **Purpose:** Creates/destroys `pipe_context`, wires draw/clear/flush/resource/query/state hooks, and implements draw_vbo path.
- **Important symbols:** `i915_create_context`, `i915_destroy`, `i915_draw_vbo`.
- **Dependencies:** draw module, upload manager, blitter, i915 init modules.
- **Integration role:** Main assembly point for driver runtime behavior and frontend Gallium API binding.
- **Risks:** draw path directly maps CPU-side buffer pointers; robustness depends on resource backing assumptions; many subsystems assume dirty-state correctness.
- **Study note:** Context chooses render stage (`vbuf` debug vs direct emit) and clear path (`use_blitter` flag).

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_context.h`
- **Purpose:** Primary driver-private state definitions, flags, and cross-module prototypes.
- **Important symbols:** `struct i915_context`, `struct i915_state`, shader state structs, dirty/hw flags (`I915_NEW_*`, `I915_HW_*`), flush bits.
- **Dependencies:** Gallium pipe/draw/tgsi/util headers, `i915_reg.h`.
- **Integration role:** Shared contract across all i915 driver compilation units.
- **Risks:** High coupling and bitfield-heavy state model; stale/incorrect dirty tracking can desynchronize HW state emission.
- **Study note:** `PIPE_FB_SURFACES; //STOP USING THIS` indicates legacy baggage worth auditing.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_debug.c`
- **Purpose:** Debug option init, batchbuffer packet decoder, and dirty-state dump utilities.
- **Important symbols:** `i915_debug_options`, `i915_debug_init`, `i915_dump_batchbuffer`, `i915_debug_packet`.
- **Dependencies:** util debug option macros, i915 regs, disassembler helper.
- **Integration role:** Diagnostic observability layer for command streams/state transitions.
- **Risks:** Many `assert(0)` paths on unknown packets can crash debug sessions against unexpected command patterns.
- **Study note:** Packet decoders mirror `i915_reg.h`; useful for reverse-tracing emitted state.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_debug.h`
- **Purpose:** Debug flags/macros and diagnostic API declarations.
- **Important symbols:** `DBG_*` bits, `I915_DBG_ON`, `I915_DBG`.
- **Dependencies:** `util/u_debug.h`.
- **Integration role:** Lightweight conditional logging across driver code.
- **Risk:** Varargs logging is runtime-gated; noisy flags can affect performance and log volume.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_debug_fp.c`
- **Purpose:** Disassembles i915 fragment program bytecode into readable instruction text.
- **Important symbols:** opcode/reg name tables, `print_*` helpers, `i915_disassemble_program`.
- **Dependencies:** `i915_reg.h` encoding fields, ralloc string assembly.
- **Integration role:** Shader debugging aid used by batch/debug flow.
- **Risks:** Assumes strict instruction layout and size; malformed program can hit asserts or misleading output.
- **Study note:** Good reference for understanding A0/A1/A2/T0/D0 encoding semantics.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_debug_private.h`
- **Purpose:** Internal debug-only types and private prototype.
- **Important symbols:** `struct debug_stream`, `i915_disassemble_program`.
- **Dependencies:** shared by debug modules only.
- **Integration role:** Encapsulates batch decode cursor state.
- **Risk:** Minimal; private header scope is appropriate.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_flush.c`
- **Purpose:** Implements Gallium flush hook and internal batch flush/reset behavior.
- **Important symbols:** `i915_flush_pipe`, `i915_flush`, `i915_init_flush_functions`.
- **Dependencies:** batch macros, winsys batch flush API, context dirty flags.
- **Integration role:** Synchronization boundary for command submission and dirty-state reinitialization.
- **Risks:** Empty-batch shortcut bypasses flush unless fence requested; correctness relies on that subtle branch.
- **Study note:** After flush, driver forces full hardware state re-emit (`~0` dirty masks).

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_fpc.h`
- **Purpose:** Fragment program compiler interface/state and register encoding macros.
- **Important symbols:** `struct i915_fp_compile`, `UREG` model, emit APIs, optimize/translate APIs, limits (`I915_PROGRAM_SIZE` etc.).
- **Dependencies:** i915 context/reg defs, TGSI/NIR types.
- **Integration role:** Shared backbone for TGSI-to-i915 fragment shader compilation pipeline.
- **Risks:** Hard limits (`constants`, `temps`, `program size`) drive compile-time failure/fallback behavior.
- **Study note:** UREG swizzle/negate encoding is central to most emit logic.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_fpc_emit.c`
- **Purpose:** Emits low-level fragment program instructions/declarations/constants and temp allocation.
- **Important symbols:** `i915_emit_arith`, `i915_emit_texld`, `i915_emit_decl`, `i915_emit_const*`, temp/utemp management.
- **Dependencies:** compiler state (`i915_fp_compile`), register macros.
- **Integration role:** Core instruction builder used by translator.
- **Risks:** Complex constant-source handling and recursive emission can be fragile near resource limits; errors are deferred via `i915_program_error`.
- **Study note:** Tracks phase boundaries for texture indirections (`nr_tex_indirect`) via register dependencies.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_fpc_optimize.c`
- **Purpose:** TGSI token-level peephole optimizer before translation.
- **Important symbols:** op metadata table, liveness analysis, `i915_fpc_optimize_*` transformations, `i915_optimize`.
- **Dependencies:** TGSI parse/dump/exec headers and custom token wrappers.
- **Integration role:** Reduces MOV/indirection overhead and rewrites patterns to hardware-friendlier forms.
- **Risks:** Liveness bookkeeping (`first_write`/`last_read` update conditions) appears suspicious and may invalidate “unused” decisions; optimizer correctness should be verified with tests.
- **Study note:** Pay special attention to MOV-before-TEX and MOV-after-ALU transforms with swizzle/texture-target constraints.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_fpc_translate.c`
- **Purpose:** Translates optimized TGSI fragment shader tokens into i915 fragment program bytecode.
- **Important symbols:** `src_vector`, `emit_tex`, `i915_translate_instruction`, `i915_fixup_depth_write`, `i915_translate_fragment_program`.
- **Dependencies:** optimizer, emitter, TGSI/NIR metadata, debug hooks.
- **Integration role:** Main compiler frontend; on failure uses passthrough shader fallback and records error.
- **Risks:** Some opcodes are approximated/punted (`DDX/DDY` => zero), semantic mapping has tight unit limits, and hardware instruction caps can force fallback.
- **Study note:** Constant/immediate packing strategy (`I915_CONSTFLAG_USER` + downward growth) is key to uniform/immediate coexistence.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_prim_emit.c`
- **Purpose:** Simple draw-stage rasterization backend emitting inline primitive vertices directly to batch.
- **Important symbols:** `emit_hw_vertex`, `emit_prim`, `i915_draw_render_stage`.
- **Dependencies:** draw pipeline stage API, current vertex layout, state emit.
- **Integration role:** Non-vbuf rendering path (used when not on DBG_VBUF route).
- **Risks:** Very basic path; per-primitive emission can be inefficient and depends on prior derived-state correctness.
- **Study note:** Useful baseline for understanding vertex attribute packing from draw module to HW format.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_prim_vbuf.c`
- **Purpose:** vbuf-based draw backend with transient VBO management and indexed/non-indexed primitive emission.
- **Important symbols:** `i915_vbuf_render_*` callbacks, fallback index generators (line loop/quads/quad strip), `i915_draw_vbuf_stage`.
- **Dependencies:** draw_vbuf framework, winsys buffer map/unmap/create/destroy, batch/state emit.
- **Integration role:** Alternate render stage (enabled via debug flag) handling buffered post-transform vertices.
- **Risks:** Complex offset/index accounting; index-bound guard uses non-obvious threshold and deserves validation; buffer lifetime comments indicate known rough edges.
- **Study note:** Fallback primitive expansion is encoded as packed 16-bit index pairs in batch dwords.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_public.h`
- **Purpose:** External entrypoint declaration for screen creation.
- **Important symbols:** `i915_screen_create(struct i915_winsys *iws)`.
- **Dependencies:** winsys and Gallium `pipe_screen`.
- **Integration role:** Public bridge from winsys/loader side into driver.
- **Risk:** Minimal; API surface is intentionally tiny.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_query.c`
- **Purpose:** Stub/fake query implementation.
- **Important symbols:** `i915_create_query`, `i915_begin/end_query`, `i915_get_query_result`, `i915_init_query_functions`.
- **Dependencies:** Gallium query hooks.
- **Integration role:** Prevents crashes by providing non-functional query path.
- **Risks:** Returns fabricated constant result (`512*1024*1024`) and no real query semantics; can mislead apps relying on occlusion/timing correctness.
- **Study note:** Comment explicitly states this is a crash-avoidance shim.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_query.h`
- **Purpose:** Query init declaration header.
- **Important symbols:** `i915_init_query_functions`.
- **Dependencies:** forward declarations only.
- **Integration role:** Links context setup to query stub module.
- **Risk:** None beyond the stubbed behavior in implementation.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_reg.h`
- **Purpose:** Central hardware command/register bitfield definitions and instruction encodings.
- **Important symbols:** Massive set of `_3DSTATE_*`, `PRIM*`, shader op encodings (`A0_*`, `T0_*`, `D0_*`), limits (`I915_MAX_*`), pixel format/blend/stencil constants.
- **Dependencies:** Used by nearly every codegen/state/blit/debug module.
- **Integration role:** Authoritative hardware ABI map for command emission and decode.
- **Risks:** Duplicate/legacy macro blocks and sheer size increase maintenance error risk; any mismatch with hardware docs causes hard-to-debug GPU faults.
- **Study note:** Keep this paired with `i915_debug.c` decoders and `i915_fpc_*` emitters when auditing command correctness.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_resource.c`
- **Purpose:** Hooks resource create/import paths and binds context-level map/subdata ops.
- **Important symbols:** `i915_resource_create`, `i915_resource_from_handle`, `i915_init_resource_functions`, `i915_init_screen_resource_functions`.
- **Dependencies:** buffer/texture helpers and screen/context structs.
- **Integration role:** Dispatch layer between Gallium resource API and i915 buffer/texture implementations.
- **Risks:** `resource_from_handle` rejects buffers; texture tiling decision hinges on `PIPE_BIND_LINEAR` flag only.
- **Study note:** Resource policy split between screen callbacks (create/destroy/import/export) and context callbacks (map/subdata).

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_resource.h`
- **Purpose:** Resource object/type definitions and API for buffer/texture ops.
- **Important symbols:** `struct i915_buffer`, `struct i915_texture`, `struct i915_transfer`, creation/mapping/subdata function declarations.
- **Dependencies:** Gallium transfer/resource types, winsys buffer types.
- **Integration role:** Shared contract for resource modules and users (context/surface/state paths).
- **Risks:** Manual texture layout bookkeeping (`image_offset`, strides, tiling) is error-prone.
- **Study note:** Inline casts (`i915_texture`, `i915_buffer`) enforce target expectations via asserts.

## `sources/graphics/mesa/src/gallium/drivers/i915/i915_resource_buffer.c`
- **Purpose:** Implements buffer resource lifecycle, CPU mapping, subdata, user-buffer wrapping, and generic resource destroy for both buffer/texture.
- **Important symbols:** `i915_resource_destroy`, `i915_buffer_create`, `i915_user_buffer_create`, `i915_buffer_transfer_map/unmap`, `i915_buffer_subdata`.
- **Dependencies:** slab transfer pool from context, screen winsys for texture destroy path.
- **Integration role:** Concrete CPU-side storage path for `PIPE_BUFFER` and shared destroy logic.
- **Risks:** Buffer maps are raw CPU pointers with minimal synchronization logic; caller usage flags are mostly ignored here.
- **Study note:** Textures are freed here too, so full resource lifetime spans both buffer and texture codepaths.

