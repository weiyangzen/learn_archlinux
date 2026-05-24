# Research: sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_fetch_shade_pipeline_llvm.c

Source group: `group-020973-ed23d86ef423`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_fetch_shade_pipeline_llvm.c`
- **Purpose:** LLVM-backed draw middle-end that runs fetch+VS and optionally TCS/TES/GS, stream-output, post-VS clip/viewport, then either direct emit or full pipeline.
- **Important symbols/config:** `struct llvm_middle_end`, `llvm_middle_end_prepare*`, `llvm_pipeline_generic`, `llvm_middle_end_bind_parameters`; flags `PT_SHADE` / `PT_PIPELINE`; variant caps via `DRAW_MAX_SHADER_VARIANTS` with 1/32 LRU eviction.
- **Dependencies:** `draw_context`, `draw_llvm` JIT variants, tess/geometry helpers, `draw_pt_post_vs`, `draw_pt_emit`, `draw_pt_so_emit`, prim assembler, gallivm debug.
- **Integration role:** Created by `draw_pt_fetch_pipeline_or_emit_llvm()`, used by PT frontend (e.g. vsplit) as the core execution path when LLVM is enabled.
- **Risks:** Complex ownership/free paths (`free_prim_info`, TES/GS buffers), possible `current_variant` null failure path, TODO-noted flush behavior during eviction, 16-bit emit limits force fallback, constant-buffer element rounding comment indicates ABI fragility.
- **Study notes:** Compare behavior with non-LLVM `fetch_pipeline_prepare`; this file is the canonical orchestration point for all post-fetch programmable stages.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_mesh_pipeline.c`
- **Purpose:** Mesh-shader-specific middle-end (no frontend here; mesh dispatch is compute-side in llvmpipe).
- **Important symbols/config:** `struct mesh_pipeline_middle_end`, `mesh_middle_end_prepare`, `draw_mesh_middle_end_run`; always prepares post-VS and SO emit, flushes backend.
- **Dependencies:** `draw_mesh`, `draw_pt_post_vs`, `draw_pt_so_emit`, `draw_pipeline_run_linear`.
- **Integration role:** Minimal bridge for mesh shader outputs into standard post-VS + pipeline draw path.
- **Risks:** Little validation; assumes mesh outputs are already in proper `draw_vertex_info`/`draw_prim_info` form.
- **Study notes:** Useful contrast against classic VS/TES/GS path: much thinner because mesh stage already assembled primitives.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_post_vs.c`
- **Purpose:** Post-shader clipping, clipmask generation, edgeflag handling, viewport transform dispatch.
- **Important symbols/config:** flag bits `DO_CLIP_*`, `DO_VIEWPORT`, `DO_EDGEFLAG`; generated specializations via repeated `draw_cliptest_tmp.h` inclusion; `draw_pt_post_vs_prepare()` chooses `pvs->run`.
- **Dependencies:** `draw_context` clip planes/viewports and shader semantic outputs.
- **Integration role:** Called after VS/TES/GS and before emit/pipeline; central place where clip+viewport policy is bound.
- **Risks:** Many flag combinations collapse to generic path (perf), correctness depends on clip plane setup and bitfield masks.
- **Study notes:** This is a codegen-by-include pattern; reading `draw_cliptest_tmp.h` is required for exact math behavior.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_so_emit.c`
- **Purpose:** Stream-output (transform feedback) emission and primitive-generated/emitted accounting.
- **Important symbols/config:** `struct pt_so_emit`, `draw_pt_so_emit_prepare`, `so_emit_prim`, `draw_pt_so_emit`; chooses SO state from VS/TES/GS, supports pre-clip position rewrite for position output.
- **Dependencies:** SO state (`pipe_stream_output_info`), `draw_so_target` mappings, primitive decomposition templates.
- **Integration role:** Invoked before clipping in PT pipeline; also feeds primgen query stats even when no SO buffer writes happen.
- **Risks:** Overflow policy drops whole primitive when buffer space insufficient; assumes target mappings valid; adjacency primitives are treated as unexpected.
- **Study notes:** Stream loop (`num_vertex_streams`) is important for GS multi-stream semantics and rasterization-stream selection.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_util.c`
- **Purpose:** Primitive split/trimming helpers for segmented draw execution.
- **Important symbols/config:** `draw_pt_split_prim()` defines `(first,incr)` per `mesa_prim`; `draw_pt_trim_count()` enforces complete primitive coverage.
- **Dependencies:** `mesa_prim` enums and draw split callers.
- **Integration role:** Used by split templates to keep segment boundaries primitive-valid.
- **Risks:** Unknown primitive falls into assert/default fallback.
- **Study notes:** Small but foundational for every segmented run path.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_vsplit.c`
- **Purpose:** Frontend that splits large draws into bounded chunks and remaps indices to fit middle-end/resource limits.
- **Important symbols/config:** `SEGMENT_SIZE=1024`, `MAP_SIZE=256`; `struct vsplit_frontend` cache (`fetches/draws`), `vsplit_add_cache_*` for 8/16/32-bit indices, `vsplit_prepare()` picks run function by `eltSize`.
- **Dependencies:** split templates (`draw_pt_vsplit_tmp.h`, `draw_split_tmp.h`), middle-end callbacks (`prepare/run/run_linear*`).
- **Integration role:** First-stage scheduler between API draw calls and PT middle-end execution.
- **Risks:** Direct-mapped cache can reduce dedup efficiency, special handling for `DRAW_MAX_FETCH_IDX` sentinel is subtle, overflow/bias logic is easy to regress.
- **Study notes:** `segment_size = min(SEGMENT_SIZE, max_vertices)` ties frontend chunking to backend limits negotiated in middle `prepare`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_vsplit_tmp.h`
- **Purpose:** Template implementing split execution for linear and indexed modes, including fast-path primitive rebasing and fallback segmented cache path.
- **Important symbols/config:** `vsplit_primitive_<ELT_TYPE>()`, `vsplit_segment_cache_<ELT_TYPE>()`, `SEGMENT_*` macros, `PRIMITIVE()` fast path.
- **Dependencies:** draw user index bounds (`min_index/max_index/eltMax/eltBias`), `draw_split_tmp.h`.
- **Integration role:** Generates concrete `vsplit_run_linear/uint8/uint16/uint32`.
- **Risks:** Many boundary/overflow conditions; assumes no instanced vertex elements on the fast path; rebased draws cast to `uint16_t`.
- **Study notes:** Read with macro expansions; behavior differs significantly between `ELT_TYPE` and linear branch.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_so_emit_tmp.h`
- **Purpose:** Template adapter mapping decomposed primitives to SO emit calls.
- **Important symbols/config:** `FUNC_ENTER` sanity checks, `POINT/LINE/TRIANGLE` macros, includes `draw_decompose_tmp.h`.
- **Dependencies:** primitive decomposition framework and `pt_so_emit` helpers.
- **Integration role:** Generates `so_run_linear` and `so_run_elts` in SO module.
- **Risks:** Adjacency primitive types hard-assert as unsupported in this path.
- **Study notes:** Flatshade knobs are fixed in template (`quads_flatshade_last=false`), so behavior is constrained by decomposition logic.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_split_tmp.h`
- **Purpose:** Generic algorithm for splitting long primitive runs into valid segments with overlap/rollback rules.
- **Important symbols/config:** uses `draw_pt_split_prim`, `draw_pt_trim_count`, split flags `DRAW_SPLIT_AFTER/BEFORE`; special strip parity fix for triangle strips.
- **Dependencies:** includer-provided macros for segment handlers and primitive fast-path.
- **Integration role:** Core splitter reused by vsplit template variants.
- **Risks:** Off-by-one/rollback logic is intricate; correctness depends on segment max constraints.
- **Study notes:** This is the main control-flow skeleton; includers provide data movement and execution details.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_tess.c`
- **Purpose:** TCS/TES execution, shader lifecycle, and LLVM variant integration for tessellation stages.
- **Important symbols/config:** `draw_tess_ctrl_shader_run`, `draw_tess_eval_shader_run`, `llvm_fetch_tcs_input`, `llvm_fetch_tes_input`, `llvm_fetch_tess_factors`, `llvm_tes_run`, create/bind/delete APIs, `get_tes_output_prim`.
- **Dependencies:** tessellator (`p_tessellator`), NIR/TGSI shader info scanning, LLVM JIT resources/variants, fpstate utilities.
- **Integration role:** Called from PT LLVM middle-end between VS and GS; produces tessellated verts, index lists, and optional per-patch primitive counts for GS primitive ID semantics.
- **Risks:** Frequent `REALLOC` in per-patch loop (perf/oom handling sensitivity), 16-bit index output (`uint16_t`) may constrain large outputs, signature mismatch path zero-fills and continues, floating-point state toggling is delicate.
- **Study notes:** Default inner/outer tess levels are used when TES inputs omit tess factor semantics.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_tess.h`
- **Purpose:** Tessellation stage data structures and API declarations.
- **Important symbols/config:** `NUM_PATCH_INPUTS`, `NUM_TCS_INPUTS`, `draw_tcs_inputs/outputs`, `draw_tes_inputs`, shader structs with semantic output bookkeeping and LLVM fields.
- **Dependencies:** `draw_context`, `draw_private`, `tgsi_shader_info`.
- **Integration role:** Shared contract across tess execution code and PT middle-end orchestration.
- **Risks:** Fixed-size per-patch arrays (size 32) are an implicit hard limit assumption.
- **Study notes:** Header shows stage interface boundaries clearly; implementation details live entirely in `draw_tess.c`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vbuf.h`
- **Purpose:** Interface for backend vertex-buffer renderer (`vbuf_render`) used by draw module.
- **Important symbols/config:** callbacks for allocate/map/unmap, primitive/view index, draw arrays/elements, SO info reporting, pipeline statistics.
- **Dependencies:** pipe rasterizer/format types, draw context, vertex layout (`vertex_info`).
- **Integration role:** Final handoff boundary from software draw pipeline to concrete backend renderer.
- **Risks:** Contract-heavy API; misuse of limits (`max_indices`, `max_vertex_buffer_bytes`) or callback semantics can break pipeline behavior.
- **Study notes:** `draw_elements` is `uint16_t`-indexed, which explains upstream splitting and fallback behavior.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vertex.c`
- **Purpose:** Utility functions for post-transform vertex layout sizing and debug dumping.
- **Important symbols/config:** `draw_compute_vertex_size`, `draw_dump_emitted_vertex`.
- **Dependencies:** `vertex_info` emit modes and debug printing utilities.
- **Integration role:** Supports emit-path layout setup and debugging of packed vertex outputs.
- **Risks:** Debug dump logic assumes expected padding/layout (notably `EMIT_3F` path).
- **Study notes:** Operationally small; mostly diagnostic and layout bookkeeping.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vertex.h`
- **Purpose:** Defines generic post-transform vertex attribute emit model (`vertex_info`).
- **Important symbols/config:** `enum attrib_emit`, `struct vertex_info`, helpers (`draw_emit_vertex_attr`, compare/copy/size, format/size translation), sentinel `DRAW_ATTR_NONEXIST`.
- **Dependencies:** pipe formats/state, utility macros.
- **Integration role:** Shared schema between VS outputs and backend-specific emitted vertex buffers.
- **Risks:** Compact bitfield encoding and key comparisons rely on consistent initialization of `num_attribs` and fields.
- **Study notes:** This header is foundational for variant key construction and translate-key emit setup.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vertex_header.h`
- **Purpose:** Defines in-memory vertex representation used between programmable stages and vbuf.
- **Important symbols/config:** `DRAW_TOTAL_CLIP_PLANES`, `struct vertex_header` (`clipmask`, `edgeflag`, `vertex_id`, `clip_pos`, flexible `data[][4]`).
- **Dependencies:** clip plane constants (`PIPE_MAX_CLIP_PLANES`).
- **Integration role:** Shared binary layout across VS/TES/GS outputs, post-VS clipping, SO, and emit paths.
- **Risks:** Bitfield packing/width assumptions and 16-bit `vertex_id` limit can constrain behavior.
- **Study notes:** Understanding this struct is key to following stride/size math in multiple files.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vs.c`
- **Purpose:** Vertex shader lifecycle manager (create/bind/delete/init/destroy) and generic variant/cache helpers.
- **Important symbols/config:** `draw_create_vertex_shader`, backend selection (LLVM vs exec), semantic output discovery (`POSITION`, `EDGEFLAG`, `CLIPVERTEX`, `VIEWPORT_INDEX`, `CLIPDIST`), variant lookup and translate cache accessors.
- **Dependencies:** TGSI/NIR conversion/scanning, LLVM availability, translate caches.
- **Integration role:** Owns `draw->vs` state used by PT middle-end, clipping setup, and downstream attribute mapping.
- **Risks:** Non-LLVM variant list has fixed capacity (`variant[16]`) with overwrite strategy; shader IR conversion path depends on screen caps.
- **Study notes:** Binding updates clip/viewport flags, so this file controls several downstream pipeline decisions indirectly.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vs.h`
- **Purpose:** Public/internal interface for VS objects, VS variants, and variant keys.
- **Important symbols/config:** `draw_vs_variant_key` (inputs/outputs, viewport/clip flags, element mappings), `draw_vertex_shader` function-pointer interface, helper key compare/size routines.
- **Dependencies:** draw context/private, vertex layout, TGSI metadata.
- **Integration role:** Contract binding together exec backend, LLVM backend, and generic fetch/emit wrappers.
- **Risks:** Key-size logic depends on valid `nr_elements`; stale/uninitialized fields can cause false cache misses/hits.
- **Study notes:** Read with `draw_vs_variant.c` to see how key fields become translate fetch/emit programs.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vs_exec.c`
- **Purpose:** Interpreter-based VS backend using TGSI exec machine.
- **Important symbols/config:** `vs_exec_prepare`, `vs_exec_run_linear`, handling of system values (`INSTANCEID`, `VERTEXID`, `BASEVERTEX`, `VERTEXID_NOBASE`), color clamping path, batch size `MAX_TGSI_VERTICES`.
- **Dependencies:** TGSI parser/scanner/exec, NIR->TGSI conversion, draw state for constants/system values.
- **Integration role:** Fallback execution backend when LLVM path isn’t used.
- **Risks:** Performance (small execution batches), manual token ownership, semantics correctness tied to basevertex logic and fetch mode.
- **Study notes:** Good reference for semantic behavior independent of LLVM JIT.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vs_llvm.c`
- **Purpose:** LLVM VS object setup/destruction and variant-key sizing; not the runtime execution path itself.
- **Important symbols/config:** `draw_create_vs_llvm`, `vs_llvm_run_linear` (assert unreachable), optional `nir_lower_uniforms_to_ubo`, variant list teardown in `vs_llvm_delete`.
- **Dependencies:** draw LLVM infrastructure, NIR/TGSI scanning.
- **Integration role:** Supplies VS metadata and variant container consumed by fully generated PT LLVM pipeline.
- **Risks:** `run_linear` is hard-assert trap if called incorrectly; shader IR ownership must match delete path.
- **Study notes:** Keep in mind this backend delegates actual execution to `draw_pt_fetch_shade_pipeline_llvm.c`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_vs_variant.c`
- **Purpose:** Generic fetch-shade-emit VS variant implementation using translate helpers around `draw_vertex_shader->run_linear`.
- **Important symbols/config:** `draw_vs_variant_generic`, `vsvg_run_linear`, `vsvg_run_elts`, `do_viewport`, `do_rhw_viewport`, `draw_vs_create_variant_generic`.
- **Dependencies:** translate cache (`draw_vs_get_fetch/emit`), draw viewport state, VS shader interface.
- **Integration role:** Compatibility path for VS backends that do not fuse fetch/emit into one generated shader pipeline.
- **Risks:** Per-call temporary allocations; clipping path is explicitly incomplete (“not really handling clipping”), intended more as generic/legacy glue than high-performance full-feature path.
- **Study notes:** Valuable for understanding how `draw_vs_variant_key` maps to concrete fetch/emit translate keys.

