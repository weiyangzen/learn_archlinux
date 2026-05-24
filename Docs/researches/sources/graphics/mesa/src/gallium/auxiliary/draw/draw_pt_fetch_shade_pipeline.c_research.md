# Research: sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_fetch_shade_pipeline.c

Source group: `group-020972-0800c51cd624`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_clip.c`
- **Purpose:** Software clip stage for points/lines/triangles against frustum + user clip planes; emits post-clip primitives downstream.
- **Important symbols/config:** `clip_stage`, `MAX_CLIPPED_VERTICES`, `interp()`, `do_clip_tri()`, `do_clip_line()`, `getclipdist()`, `clip_init_state()`, guard-band variants (`clip_line_guard_xy`, `clip_point_guard_xy`), provoking-vertex/viewport-index handling.
- **Dependencies:** `draw_context` state (`plane`, `viewports`, rasterizer flags), shader metadata (`draw_current_shader_*`), temp-vert utilities (`dup_vert`, `draw_alloc_temp_verts`), TGSI interpolation enums.
- **Integration role:** Runs early in primitive pipeline when `clip_xy/clip_z/clip_user` are enabled; computes/uses edge flags for later unfilled and stipple behavior; triangulates clipped polygons via `emit_poly`.
- **Risks:** Complex edge-flag and provoking-vertex semantics are easy to regress; NaN/Inf handling discards primitives; guard-band path has TODO comments and partial behavior.
- **Study notes:** Compare interpolation classification here with flatshade stage (similar semantic matching logic); verify `flatshade_first` effects through clip + emit ordering.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_cull.c`
- **Purpose:** Face-culling stage for triangles using 2D window-space determinant.
- **Important symbols/config:** `cull_tri()`, `header->det`, `cull_face`, `front_ccw`, `PIPE_FACE_FRONT/BACK`.
- **Dependencies:** `draw_current_shader_position_output()`, rasterizer cull state.
- **Integration role:** Optional but often inserted to both cull and precompute determinant for downstream stages needing orientation.
- **Risks:** Zero-area triangle handling is API-sensitive; determinant sign convention must stay aligned with other stages.
- **Study notes:** `header->det` is foundational for `twoside`, `offset`, `unfilled`.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_flatshade.c`
- **Purpose:** Enforces flat interpolation by duplicating vertices and copying constant-interpolated attrs from provoking vertex.
- **Important symbols/config:** `flat_stage`, `flat_attribs[]`, `flatshade_tri_0/2`, `flatshade_line_0/1`, `flatshade_init_state()`.
- **Dependencies:** FS input interpolation metadata, shader output semantics, rasterizer `flatshade` and `flatshade_first`.
- **Integration role:** Inserted when primitive-transforming stages could break hardware flatshading assumptions.
- **Risks:** Duplicated interpolation-resolution logic (also in clip stage) risks divergence; extra shader outputs must stay indexed correctly.
- **Study notes:** Good candidate for shared helper with clip interpolation classification.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_offset.c`
- **Purpose:** Implements polygon offset in software (especially needed with unfilled rendering paths).
- **Important symbols/config:** `offset_stage{scale,units,clamp}`, `do_offset_tri()`, `offset_first_tri()` chooses fill-mode-specific offset enable.
- **Dependencies:** Rasterizer offset state, `header->det`, depth mode (`floating_point_depth`, `mrd`), current position output slot.
- **Integration role:** Runs on triangles before rasterization; duplicates verts before mutating Z.
- **Risks:** Per-vertex offset is approximation vs ideal per-fragment behavior; determinant near zero can amplify slope terms; floating-depth bias math is subtle.
- **Study notes:** Validate against API conformance edge cases around clamp and extreme depth values.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_pstipple.c`
- **Purpose:** Software polygon stipple by wrapping FS, injecting stipple texture sample + kill logic.
- **Important symbols/config:** `pstip_stage`, `pstip_fragment_shader`, `generate_pstip_fs()`, driver-function overrides (`create_fs_state`, samplers/views, stipple state), `draw_install_pstipple_stage()`.
- **Dependencies:** Pipe context hooks, TGSI/NIR shader transformation helpers (`util_pstipple_*`, `nir_lower_pstipple_fs`), sampler/texture resources.
- **Integration role:** Both a draw stage and driver-call interception layer; swaps modified FS + sampler state on first stippled tri, restores on flush.
- **Risks:** High state-management complexity; incorrect restore order or reference handling can leak/corrupt state; relies on `suspend_flushing` discipline.
- **Study notes:** Treat as cross-cutting subsystem, not just a local stage; track lifetime of `driver_fs` vs generated `pstip_fs`.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_stipple.c`
- **Purpose:** Line stipple by segmenting lines into on/off sub-lines.
- **Important symbols/config:** `stipple_stage{counter,pattern,factor,rectangular}`, `stipple_line()`, `stipple_test()`, `emit_segment()`.
- **Dependencies:** Rasterizer line stipple fields, current position output, temp verts + linear interpolation.
- **Integration role:** Inserted for line prims when software stipple is needed; honors reset flags/counter carry.
- **Risks:** Potential geometry amplification and CPU cost; length quantization (`ceilf`) and NaN handling affect visual exactness.
- **Study notes:** Counter reset propagation is coupled with unfilled stage behavior.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_twoside.c`
- **Purpose:** Two-sided lighting/color emulation by copying back colors to front-color slots for back-facing tris.
- **Important symbols/config:** `twoside_stage{sign,attrib_front*,attrib_back*}`, `twoside_first_tri()`, `twoside_tri()`, `copy_bfc()`.
- **Dependencies:** VS output semantics (`COLOR`/`BCOLOR`), rasterizer `front_ccw`, determinant from cull/earlier stages.
- **Integration role:** Triangle-only stage that rewrites attrs for back faces before rasterization.
- **Risks:** Depends on correct `det` sign; semantic-slot discovery limited to first two front/back colors.
- **Study notes:** Verify with shaders that output partial color sets (missing front/back counterparts).

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_unfilled.c`
- **Purpose:** Implements polygon modes line/point by decomposing triangles.
- **Important symbols/config:** `unfilled_stage.mode[front/back]`, `inject_front_face_info()`, `lines()`, `points()`, `draw_unfilled_prepare_outputs()`.
- **Dependencies:** Rasterizer fill modes + `front_ccw`, edge flags from decomposition/clip, FS `uses_frontface`, extra vertex attrib allocator.
- **Integration role:** Converts tri stream to lines/points while preserving face and edge semantics.
- **Risks:** Front-face semantic injection mutates vertex data and invalidates `vertex_id`; edge-flag correctness depends on upstream stages.
- **Study notes:** `face_slot` allocation is conditional and dynamic; important for `gl_FrontFacing` correctness in unfilled mode.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_user_cull.c`
- **Purpose:** Culls primitives using shader-written `CullDistance` values.
- **Important symbols/config:** `cull_distance_is_out()`, `user_cull_point/line/tri()`, mapping via `draw_current_shader_ccdistance_output()`.
- **Dependencies:** Shader metadata for clip/cull distance counts and packed output layout.
- **Integration role:** Inserted before clip/cull pipeline for primitives when cull distances are present.
- **Risks:** Relies on packed clip+cull index arithmetic; NaN treated as outside.
- **Study notes:** Complements (not replaces) face culling; this stage handles points/lines too.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_util.c`
- **Purpose:** Utility helpers for pass-through stage funcs and temporary vertex storage.
- **Important symbols/config:** `draw_pipe_passthrough_*`, `draw_alloc_temp_verts()`, `draw_free_temp_verts()`, `draw_reset_vertex_ids()`, `MAX_VERTEX_SIZE`.
- **Dependencies:** `vertex_header`, pipeline stage chain, `DRAW_EXTRA_VERTICES_PADDING`.
- **Integration role:** Shared infrastructure used by nearly all pipeline stages.
- **Risks:** Fixed `MAX_VERTEX_SIZE` assumptions and padding strategy are safety-critical; misuse can lead to OOB copies.
- **Study notes:** `draw_reset_vertex_ids()` is key to vbuf dedup correctness across flushes.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_validate.c`
- **Purpose:** Dynamically builds stage chain per draw/rasterizer state.
- **Important symbols/config:** `draw_need_pipeline()`, `validate_pipeline()`, stage ordering logic (`clip`, `user_cull`, `cull`, `twoside`, `offset`, `flatshade`, etc.).
- **Dependencies:** Rasterizer flags, shader outputs (culldistance), driver thresholds/capabilities, pipeline stage pointers in `draw_context`.
- **Integration role:** Entry gate that decides if/which software primitive pipeline stages run.
- **Risks:** Ordering mistakes cause semantic regressions; `need_det`/`precalc_flat` coupling is subtle.
- **Study notes:** Read alongside each stage’s expectations for incoming flags/determinant.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_vbuf.c`
- **Purpose:** Backend stage that converts post-pipeline vertices into driver hardware vertex/index buffers and submits draws.
- **Important symbols/config:** `vbuf_stage`, `emit_vertex()` (`vertex_id` dedup), `vbuf_start_prim()`, `check_space()`, `vbuf_flush_vertices()`.
- **Dependencies:** `vbuf_render` interface, `translate`/`translate_cache`, `vertex_info` emit formats.
- **Integration role:** Terminal stage for pipeline mode; batches indices and translated vertices.
- **Risks:** State transitions between primitive types require flush/reset; incorrect `vertex_id` reset causes stale index reuse.
- **Study notes:** Similar translation-key construction appears in `draw_pt_emit.c`.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_wide_line.c`
- **Purpose:** Emulates wide lines by expanding each line to a quad (two triangles).
- **Important symbols/config:** `wideline_line()`, half-pixel-center adjustments, temporary 4-vertex duplication.
- **Dependencies:** Rasterizer `line_width`, `half_pixel_center`, no-cull rasterizer override via `draw_get_rasterizer_no_cull()`.
- **Integration role:** Line stage that outputs triangles; temporarily binds altered rasterizer state and restores on flush.
- **Risks:** Spec-conformance tweaks are heuristic/sensitive; expands geometry and can affect performance.
- **Study notes:** Works with flatshade pre-stage to keep provoking-vertex semantics after primitive conversion.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_wide_point.c`
- **Purpose:** Emulates wide points/sprites by converting each point into a quad with optional generated sprite coords.
- **Important symbols/config:** `widepoint_stage` fields (`half_point_size`, `texcoord_gen_slot[]`, `psize_slot`), `widepoint_point()`, `set_texcoords()`, `widepoint_first_point()`.
- **Dependencies:** Rasterizer point/sprite state, FS input semantics, extra vertex attrib allocation, optional per-vertex PSIZE.
- **Integration role:** Point stage that outputs triangles and may inject/replace texcoord attributes.
- **Risks:** Dynamic extra-attrib allocation/removal is order-sensitive; per-vertex point size path depends on finding PSIZE output.
- **Study notes:** Closely tied to sprite semantics (`PCOORD` or TEXCOORD/GENERIC depending on caps).

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_prim_assembler.c`
- **Purpose:** Decomposes adjacency primitives and optionally injects `PRIMID` when downstream needs it.
- **Important symbols/config:** `draw_assembler`, `draw_prim_assembler_is_required()`, `draw_prim_assembler_run()`, `needs_primid()`, `inject_primid()`, macro-generated runners from `draw_prim_assembler_tmp.h`.
- **Dependencies:** FS/GS/TES semantic usage, primitive decomposition helpers (`u_decomposed_prims_for_vertices`, `draw_decompose_tmp.h`), extra attrib allocator.
- **Integration role:** Pre-pipeline normalization when GS is absent (or primid propagation needed).
- **Risks:** Realloc-based primitive-length growth can be costly; mutates input vertex data for primid injection.
- **Study notes:** Understand why adjacency must be hidden from later fixed stages per API rules.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_prim_assembler.h`
- **Purpose:** Public interface for primitive assembler lifecycle, requirement check, run, and per-instance reset.
- **Important symbols/config:** `draw_prim_assembler_*` API declarations.
- **Dependencies:** `draw_private.h` for core types.
- **Integration role:** Contract between draw middle-end and assembler implementation.
- **Risks:** Minimal; correctness depends on caller using prepare/reset/run sequence appropriately.
- **Study notes:** Header comments document the motivating adjacency-without-GS crash class.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_prim_assembler_tmp.h`
- **Purpose:** Macro glue that parameterizes generic decomposition template for assembler.
- **Important symbols/config:** `FUNC_VARS`, `FUNC_ENTER`, `POINT/LINE/TRIANGLE/QUAD` macros, includes `draw_decompose_tmp.h`.
- **Dependencies:** Template expansion model used across draw decomposition code.
- **Integration role:** Generates `assembler_run_linear` and `assembler_run_elts`.
- **Risks:** Macro/template coupling is brittle; hard to debug.
- **Study notes:** Follow macro expansion path when behavior seems “hidden.”

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_private.h`
- **Purpose:** Central private definitions for draw module state, pipeline, shader slots, limits, and helper APIs.
- **Important symbols/config:** `draw_context` (major state hub), `DRAW_MAX_EXTRA_SHADER_OUTPUTS`, `DRAW_EXTRA_VERTICES_PADDING`, `UNDEFINED_VERTEX_ID`, pipeline flags (`DRAW_PIPE_EDGE_FLAG_*`, flush flags), shader-query helper declarations.
- **Dependencies:** Gallium pipe types, shader semantics, stage structs.
- **Integration role:** Shared contract across almost all draw module C files.
- **Risks:** Any field/limit change has broad blast radius; extra-output/padding invariants are safety-critical for `dup_vert`.
- **Study notes:** Start here to map ownership of pipeline stages and dynamic state.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt.c`
- **Purpose:** Main draw-vbo orchestration for frontend/middle-end selection, instance loops, restart handling, and dispatch.
- **Important symbols/config:** `draw_pt_arrays()`, `draw_vbo()`, `draw_instances()`, `draw_pt_arrays_restart()`, frontend reuse/flush conditions, `PT_*` opts.
- **Dependencies:** Middle/front-end interfaces, rasterizer/shader state, primitive helpers, fpstate controls.
- **Integration role:** Top-level execution path connecting API draw info to chosen processing pipeline.
- **Risks:** State-change detection for frontend reuse is subtle; primitive-restart splitting correctness is critical.
- **Study notes:** Key file for control-flow understanding before diving into specific middle-end implementations.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt.h`
- **Purpose:** Interface definitions for PT front-end/middle-end and helper subsystems (emit/fetch/post-vs/so emit).
- **Important symbols/config:** `PT_SHADE/PT_CLIPTEST/PT_PIPELINE`, `draw_pt_front_end`, `draw_pt_middle_end` virtual function tables, subsystem factory APIs.
- **Dependencies:** Core draw types and primitive enums.
- **Integration role:** Architectural contract for interchangeable pipeline implementations.
- **Risks:** Interface drift can break multiple implementations.
- **Study notes:** Use as a map of responsibilities between split/fetch/shade/pipeline/emit layers.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_decompose.h`
- **Purpose:** Macro context wrapper for primitive decomposition template use in PT paths.
- **Important symbols/config:** Defines `LOCAL_VARS` (`quads_flatshade_last`, `last_vertex_last`) then includes `draw_decompose_tmp.h`.
- **Dependencies:** Draw context rasterizer settings.
- **Integration role:** Injects state into generic decomposition logic.
- **Risks:** Macro indirection obscures behavior; semantic changes in shared template affect many paths.
- **Study notes:** Small file, but semantically important for quad flatshade behavior.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_emit.c`
- **Purpose:** Emits already-processed vertices/primitives to backend render in hardware format.
- **Important symbols/config:** `pt_emit`, `draw_pt_emit_prepare()`, `draw_pt_emit()`, `draw_pt_emit_linear()`, translate-key construction and cache use.
- **Dependencies:** `vbuf_render`, `translate` cache, `vertex_info`.
- **Integration role:** Non-pipeline middle-end output path (or final emission step after processing).
- **Risks:** Backend allocation/map failures are runtime-critical; primitive coordination with other emit paths requires flush discipline.
- **Study notes:** Compare with `draw_pipe_vbuf.c` to understand two emission strategies.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_fetch.c`
- **Purpose:** Fetches API vertex buffers/elements into internal float/int/uint attribute layout (`vertex_header.data`).
- **Important symbols/config:** `pt_fetch`, `draw_pt_fetch_prepare()`, `draw_pt_fetch_run()`, `draw_pt_fetch_run_linear()`, format-dependent output type selection, instance-id injection.
- **Dependencies:** Vertex element/buffer state, translate library.
- **Integration role:** First transformation step in general middle-end pipeline.
- **Risks:** Format typing mistakes can corrupt shader inputs; bounds rely on `draw->pt.max_index`.
- **Study notes:** Important for debugging attribute decoding and instance-divisor behavior.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_fetch_shade_emit.c`
- **Purpose:** Fast-path middle-end performing fetch + VS + HW-vertex emit directly (no software clipping/pipeline).
- **Important symbols/config:** `fetch_shade_emit` struct, `fse_prepare()`, `fse_run*()`, VS variant key construction (`draw_vs_lookup_variant`).
- **Dependencies:** VS variant infrastructure, render backend, vertex buffer state.
- **Integration role:** Selected when only `PT_SHADE` is needed and conditions permit, for performance.
- **Risks:** Unsupported with GS (asserted); relies on correct variant-key assembly and const-vbuffer handling.
- **Study notes:** Useful baseline for optimized path vs general fetch-pipeline path.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pt_fetch_shade_pipeline.c`
- **Purpose:** General middle-end: fetch -> VS -> optional GS -> optional primitive assembler -> stream output -> post-VS clip/viewport -> pipeline or direct emit.
- **Important symbols/config:** `fetch_pipeline_middle_end`, `fetch_pipeline_prepare()`, `fetch_pipeline_generic()`, `draw_vertex_shader_run()`, `pipeline()/emit()` split.
- **Dependencies:** `pt_fetch`, `pt_post_vs`, `pt_emit`, `pt_so_emit`, `draw_prim_assembler`, VS/GS runners, draw pipeline stages.
- **Integration role:** Core flexible path when clipping/pipeline/GS/complex features are needed.
- **Risks:** Many allocation/free paths and conditional transitions; easy place for leaks, wrong prim-info ownership, or stage ordering mistakes.
- **Study notes:** Central file for end-to-end dataflow comprehension in software draw path.

