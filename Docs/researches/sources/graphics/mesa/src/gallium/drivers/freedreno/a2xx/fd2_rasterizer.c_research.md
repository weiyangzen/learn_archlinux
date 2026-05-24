# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_rasterizer.c

Source group: `group-021038-24589c42b1f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_blend.c`
- **Purpose:** Builds A2xx hardware blend/ROP/color-mask state from Gallium `pipe_blend_state`.
- **Key symbols/config:** `blend_func()`, `fd2_blend_state_create()`, `rb_blendcontrol`, `rb_colorcontrol`, `rb_colormask`; forces alpha `SRC_ALPHA_SATURATE -> ONE`.
- **Dependencies:** Gallium blend enums, `fd_blend_factor()`, A2xx register field macros.
- **Integration/risk/study notes:** Rejects `independent_blend_enable` (returns `NULL`), only RT0 used; invalid blend funcs log + map to `0` (potential undefined HW behavior if upstream doesn’t validate).

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_blend.h`
- **Purpose:** Defines fd2 blend CSO wrapper used by emit paths.
- **Key symbols/config:** `struct fd2_blend_stateobj` caches prepacked register words; `rb_colorcontrol` must be ORed with ZSA contribution.
- **Dependencies:** Gallium `pipe_blend_state`.
- **Integration/risk/study notes:** Cast helper is unchecked; lifetime/ownership follows Gallium CSO management.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_context.c`
- **Purpose:** Creates/destroys A2xx context and wires stage-specific init hooks.
- **Key symbols/config:** `fd2_context_create()`, `fd2_context_destroy()`, `create_solid_vertexbuf()` with fixed layout (vertices, texcoords, scissor scratch, dummy indices).
- **Dependencies:** Core freedreno context init + fd2 subsystems (`draw/gmem/texture/prog/emit/query`).
- **Integration/risk/study notes:** `solid_vertexbuf` layout is ABI-like across clear/gmem paths (offset-sensitive comments); changes require coordinated updates in draw/gmem code.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_context.h`
- **Purpose:** A2xx context extension over generic `fd_context`.
- **Key symbols/config:** `struct fd2_context { base; solid_vertexbuf; }`.
- **Dependencies:** `freedreno_context.h`.
- **Integration/risk/study notes:** `solid_vertexbuf` is shared infra for clears and GMEM transfer shaders; null/teardown handling depends on base context cleanup.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_draw.c`
- **Purpose:** Main draw and clear execution path, including A20x workarounds and fast clear.
- **Key symbols/config:** `fd2_draw_vbo(s)`, `draw_impl()`, `emit_vertexbufs()`, `fd2_clear()/fd2_clear_fast()`, `clear_state()/restore()`, `emit_cacheflush()`.
- **Dependencies:** Emit/program/zsa/blend tracking, ringpacket macros, GMEM patch enums, primitive trimming helpers.
- **Integration/risk/study notes:** Many hardware-specific hacks (dummy draw, vertex-count split at 32766, A20x/a22x divergence); fast-clear uses patching + solid buffer scratch offsets, fragile if formats/state assumptions drift.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_draw.h`
- **Purpose:** Public draw init and GMEM patch kind constants.
- **Key symbols/config:** `fd2_draw_init()`, `GMEM_PATCH_FASTCLEAR_*`, `GMEM_PATCH_RESTORE_INFO`.
- **Dependencies:** `freedreno_draw.h`.
- **Integration/risk/study notes:** Patch enum values are contract with gmem/clear patching logic.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_emit.c`
- **Purpose:** Emits dirty state to ringbuffers (draw + binning) and context restore defaults.
- **Key symbols/config:** `emit_constants()`, `emit_texture(s)`, `fd2_emit_state()`, `fd2_emit_state_binning()`, `fd2_emit_restore()`, fixed const bases `VS_CONST_BASE=0x20`, `PS_CONST_BASE=0x120`.
- **Dependencies:** Blend/ZSA/rasterizer/program/texture state objects, resource BO reloc helpers.
- **Integration/risk/study notes:** Constant upload avoids clobbering immediates via heuristic break; binning path intentionally emits subset; restore sequence contains magic values/unknown regs with stability risk.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_emit.h`
- **Purpose:** Emit API and shared vertex-buffer descriptor.
- **Key symbols/config:** `struct fd2_vertex_buf`, `fd2_emit_state*`, `fd2_emit_restore()`, `fd2_emit_ib()` wrapper.
- **Dependencies:** `freedreno_context.h`, ringbuffer internals.
- **Integration/risk/study notes:** `fd2_emit_ib()` hardcodes non-chaining behavior via `__OUT_IB(..., false, ...)`.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_gmem.c`
- **Purpose:** Tile/GMEM orchestration: sysmem prep, mem2gmem restore, tile render prep, gmem2mem resolve, HW binning setup.
- **Key symbols/config:** `use_hw_binning()`, `fd2_emit_tile_*`, `prepare_tile_fini_ib()`, `patch_draws()`, fast-clear patch materialization in `fd2_emit_tile_init()`.
- **Dependencies:** Batch/gmem state, solid/blit programs, draw patch/shader patch dynarrays, VSC pipe BO allocation.
- **Integration/risk/study notes:** Highly stateful and patch-heavy; correctness depends on synchronized assumptions about shader CF layout, draw packet forms, and per-tile scratch writes (e.g., scissor BR at byte 60).

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_gmem.h`
- **Purpose:** Declares GMEM init hook.
- **Key symbols/config:** `fd2_gmem_init()`.
- **Dependencies:** `pipe_context`.
- **Integration/risk/study notes:** Minimal; wiring correctness lives in `fd2_context_create()`.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_program.c`
- **Purpose:** Shader CSO creation, IR2 compilation/variant selection, fetch patching, and program emission.
- **Key symbols/config:** `fd2_shader_state_create/delete`, `fd2_program_emit()`, `patch_fetches()`, variant matching via `ir2_frag_linkage`, special solid/blit variant post-patching in `fd2_prog_init()`.
- **Dependencies:** NIR/TGSI conversion, IR2 compiler, texture const-index mapping.
- **Integration/risk/study notes:** Vertex variants are linked to FS inputs; texture/sampler count shifts can force recompile/patch behavior; hardcoded fetch rewrites for solid/blit are brittle but performance-critical.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_program.h`
- **Purpose:** Defines fd2 shader state object and program APIs.
- **Key symbols/config:** `fd2_shader_stateobj` (immediates, flags, up to 8 variants), `fd2_program_emit()`, `fd2_prog_init()`.
- **Dependencies:** IR2 structures, disasm header.
- **Integration/risk/study notes:** Fixed variant/immediate array sizes are pragmatic limits; overflow or unusual shaders would need defensive checks.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_query.c`
- **Purpose:** Implements A2xx perf counter batch queries via accumulator query framework.
- **Key symbols/config:** `fd2_create_batch_query()`, `perfcntr_resume/pause/result`, `fd_batch_query_entry` mapping `(group,countable)`.
- **Dependencies:** `freedreno_query_acc`, perf counter metadata on `fd_screen`, CP `REG_TO_MEM`.
- **Integration/risk/study notes:** Uses 32-bit delta from 48-bit counters (documented limitation); validates per-group counter capacity and query type range.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_query.h`
- **Purpose:** Query-context init declaration.
- **Key symbols/config:** `fd2_query_context_init()`.
- **Dependencies:** `pipe_context`.
- **Integration/risk/study notes:** Thin header; behavior is in provider wiring in `.c`.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_rasterizer.c`
- **Purpose:** Converts Gallium rasterizer state to packed A2xx registers.
- **Key symbols/config:** `fd2_rasterizer_state_create()`, packed `pa_*` fields (point/line/poly/cull/stipple/MSAA).
- **Dependencies:** Gallium util point-size helpers, fd polygon mode helper.
- **Integration/risk/study notes:** `pa_cl_clip_cntl` left TODO/zeroed; polygon offset and mode bits depend on emit path using matching registers.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_rasterizer.h`
- **Purpose:** Rasterizer state object definition + create prototype.
- **Key symbols/config:** cached register words and cast helper.
- **Dependencies:** `pipe_rasterizer_state`.
- **Integration/risk/study notes:** State packing is centralized here but consumed in `fd2_emit_state()`.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_resource.c`
- **Purpose:** A2xx resource layout sizing and tile-mode policy.
- **Key symbols/config:** `fd2_layout_resource()` aligns pitch to 32 pixels, mip slice sizing/power-of-two behavior, 4K alignment; `fd2_tile_mode()`.
- **Dependencies:** freedreno layout helpers, util format/block math.
- **Integration/risk/study notes:** Cube maps force linear (staging path limitation); render-target bind enables tiling, impacting copy/restore assumptions elsewhere.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_resource.h`
- **Purpose:** Resource layout/tile-mode API.
- **Key symbols/config:** `fd2_layout_resource()`, `fd2_tile_mode()`.
- **Dependencies:** `freedreno_resource.h`.
- **Integration/risk/study notes:** Part of screen-level function table setup.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_screen.c`
- **Purpose:** A2xx screen initialization and format/primitive capability policy.
- **Key symbols/config:** `fd2_screen_is_format_supported()`, primtype tables `a20x_primtypes`/`a22x_primtypes`, `fd2_screen_init()`.
- **Dependencies:** fd2 format conversion helpers, `fd2_context_create`, resource/emit init.
- **Integration/risk/study notes:** Strict capability gates (no MSAA yet, sampler format restrictions); incorrect format mapping can silently reject valid Gallium usage.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_screen.h`
- **Purpose:** Screen init declaration.
- **Key symbols/config:** `fd2_screen_init()`.
- **Dependencies:** `pipe_screen`.
- **Integration/risk/study notes:** Minimal API surface.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_texture.c`
- **Purpose:** Sampler state/view creation and binding behavior, including sampler-to-const index model.
- **Key symbols/config:** `fd2_sampler_state_create()`, `fd2_sampler_view_create()`, bind hooks that set `FD_DIRTY_TEXSTATE`, `fd2_get_const_idx()`.
- **Dependencies:** format conversion/swizzle helpers, freedreno sampler binding helpers.
- **Integration/risk/study notes:** Flat sampler namespace (VS offset by FS sampler count) is a core architectural constraint; changes in FS sampler count invalidate VS fetch patching assumptions.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_texture.h`
- **Purpose:** Texture/sampler state object structs and APIs.
- **Key symbols/config:** `fd2_sampler_stateobj`, `fd2_pipe_sampler_view`, `fd2_get_const_idx()`, `fd2_texture_init()`.
- **Dependencies:** freedreno resource/texture headers and context/util.
- **Integration/risk/study notes:** `tex0..tex5` fields are prepacked and combined at emit time with sampler state.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_util.c`
- **Purpose:** Format translation helpers for surface/color encodings and swizzle composition.
- **Key symbols/config:** `fd2_pipe2surface()`, `fd2_pipe2color()`, `fd2_tex_swiz()`, `fd2_vtx_swiz()`.
- **Dependencies:** util format descriptions/swizzle utilities, A2xx enum space.
- **Integration/risk/study notes:** Large mapping tables are correctness hotspots; unsupported formats return sentinel `~0`/`FMT_INVALID` and must be filtered by screen capability checks.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_util.h`
- **Purpose:** Shared A2xx utility declarations and small helpers.
- **Key symbols/config:** `struct surface_format` bitfields, mapping function prototypes, `xy2d()` packing helper.
- **Dependencies:** `fd2_hw.h`, `freedreno_util.h`.
- **Integration/risk/study notes:** `surface_format` bitfield widths are ABI-sensitive to compiler behavior but common in Mesa driver internals.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_zsa.c`
- **Purpose:** Converts depth/stencil/alpha state to packed A2xx register state.
- **Key symbols/config:** `fd2_zsa_state_create()`, `rb_depthcontrol`, stencil ref/mask words, alpha test packing.
- **Dependencies:** stencil op helper `fd_stencil_op`, A2xx macros.
- **Integration/risk/study notes:** Early-Z enable is conditioned against alpha test; emit path further disables early-Z when FS has `kill`, so combined behavior must be read across files.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/fd2_zsa.h`
- **Purpose:** ZSA state object declaration and API.
- **Key symbols/config:** `struct fd2_zsa_stateobj`; `rb_colorcontrol` must be ORed with blend’s colorcontrol.
- **Dependencies:** Gallium ZSA types.
- **Integration/risk/study notes:** Cross-state register sharing (`RB_COLORCONTROL`) is explicit and easy to misuse if emit ordering changes.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/ir2.c`
- **Purpose:** Mid/backend compiler orchestration: scheduling, scalarization tricks, and compile pipeline control.
- **Key symbols/config:** `sched_next()`, `schedule_instrs()`, `scalarize_case1()`, `ir2_compile()` pipeline (`nir compile -> cp -> RA refs -> cp_export -> schedule -> assemble`).
- **Dependencies:** `ir2_private.h` helpers, RA/CP/assemble modules.
- **Integration/risk/study notes:** Heuristic scheduler and insertion logic are complex and fragile; correctness relies on dependency checks and block/predicate constraints rather than formal SSA scheduling.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/ir2.h`
- **Purpose:** Public IR2 compiler interface and shader metadata structs.
- **Key symbols/config:** `ir2_shader_info` (dwords, max reg, fetch patch info, mem export ptr), `ir2_frag_linkage`, `ir2_shader_variant`.
- **Dependencies:** NIR and Gallium headers.
- **Integration/risk/study notes:** `fetch_info[64]` and fixed linkage arrays set hard upper bounds that backend code assumes.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/ir2_assemble.c`
- **Purpose:** Low-level assembler from scheduled IR2 instructions to A2xx CF/ALU/FETCH binary stream.
- **Key symbols/config:** swizzle/write-mask remapping (`alu_swizzle*`, `alu_write_mask`, `fetch_swizzle`), `fill_instr()`, `write_cfs()`, `assemble()`.
- **Dependencies:** ISA structs from `instr-a2xx.h`, scheduler outputs and register allocation metadata.
- **Integration/risk/study notes:** CF packing/address patching and sync/serialize bits are subtle; bugs here cause GPU hangs or silent rendering corruption.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/ir2_cp.c`
- **Purpose:** Copy-propagation passes specialized for this IR (`cp_src`, `cp_export`).
- **Key symbols/config:** `is_mov()`, `src_combine()`, export redirection logic that rewrites producer instructions.
- **Dependencies:** IR graph/model in `ir2_private.h`.
- **Integration/risk/study notes:** Conservative block/local checks reduce risk; export rewrite is powerful but easy to break with unusual swizzle/write-mask patterns.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/ir2_nir.c`
- **Purpose:** NIR lowering/optimization and translation into IR2 instruction graph.
- **Key symbols/config:** compiler `options`, `ir2_optimize_nir()`, `ir2_nir_compile()`, emitters for ALU/intrinsic/tex/CF, special handling for fragcoord/frontfacing/pointcoord/cube sampling and binning exports.
- **Dependencies:** NIR passes, legacy nir helpers, fd2 shader metadata.
- **Integration/risk/study notes:** Many target-specific semantic mappings (predicates, param register use, tile offset constants); unsupported intrinsics/ops assert via `compile_error`, so shader feature coverage is intentionally limited.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/ir2_private.h`
- **Purpose:** Internal IR2 data model, utility macros, and shared inline helpers for compiler stages.
- **Key symbols/config:** `ir2_src/reg/instr/context`, iterator macros, swizzle algebra helpers, source/dest component accounting, export buffer classification.
- **Dependencies:** fd2 program + ISA headers.
- **Integration/risk/study notes:** Defines many invariants assumed by all compiler modules; macro-heavy style boosts speed but increases debugging difficulty.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/a2xx/ir2_ra.c`
- **Purpose:** Reference counting, liveness-driven keep/kill, and simple register allocation/freeing.
- **Key symbols/config:** `has_side_effects()`, `set_need_emit()`, `ra_count_refs()`, `ra_reg()`, `ra_src_free()`, `ra_block_free()`.
- **Dependencies:** IR2 context/instruction model.
- **Integration/risk/study notes:** Allocator is greedy/simple (first free reg, limited packing); relies on scheduler and block-free heuristics, so pathological shaders may hit reg pressure/assert paths.

