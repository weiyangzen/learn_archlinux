# Research: sources/graphics/mesa/src/gallium/auxiliary/draw/draw_decompose_tmp.h

Source group: `group-020970-d78bd763ed35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_cliptest_tmp.h`
- **Purpose:** Macro-templated clip-test routine (`TAG(do_cliptest)`) for post-VS vertices; computes per-vertex `clipmask`, optional viewport transform, and edge-flag handling, then reports whether further pipeline clipping/path is needed.
- **Important symbols/config:** `FLAGS` bitmask (`DO_CLIP_XY`, `DO_CLIP_XY_GUARD_BAND`, `DO_CLIP_FULL_Z`, `DO_CLIP_HALF_Z`, `DO_CLIP_USER`, `DO_VIEWPORT`, `DO_EDGEFLAG`), shader output selectors (`draw_current_shader_*` helpers), user clip plane enable mask, clip-distance outputs (`ccdistance_output`), viewport-index output path.
- **Dependencies:** `vertex_header`, `draw_context` shader-output query functions, rasterizer state (`clip_plane_enable`), viewport state (`scale/translate`), `u_bitcast_f2u`, `util_is_inf_or_nan`, `ffs`, and external helpers/macros (`dot4`, `initialize_vertex_header`).
- **Integration role:** Core bridge between shader outputs and fixed-function clipping/window-space conversion in Gallium draw; sets `out->clip_pos`, `out->clipmask`, `out->edgeflag`, and updates `need_pipeline`.
- **Risks:** Heavy macro coupling (easy to misconfigure), subtle NaN/Inf handling in clip-distance/user-plane checks, primitive-leading-vertex viewport-index tracking is index-sensitive, and in-place position overwrite during viewport transform can hide upstream issues.
- **Study notes:** Compare this hardcoded plane math with `draw_init()` plane setup; guard-band XY special-case mask clearing indicates incomplete guard-band path for some primitive types.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_context.c`
- **Purpose:** Main lifecycle/state management implementation for draw module context (creation, init, flush, state setters, shader output queries, statistics toggles).
- **Important symbols/config:** `draw_create*`, `draw_init`, `draw_do_flush`, `draw_update_clip_flags`, `draw_update_viewport_flags`, `draw_current_shader_*` family, extra output allocation (`draw_alloc_extra_vertex_attrib`), env option `DRAW_USE_LLVM`, clip planes `[0..5]` + user planes `[6..]`.
- **Dependencies:** Gallium `pipe_context` callbacks, util helpers/format APIs, draw submodules (`draw_pipeline`, `draw_pt`, `draw_vs`, `draw_gs`, tess/mesh), optional LLVM (`draw_llvm`, gallivm).
- **Integration role:** Central orchestrator between driver state changes and draw pipeline internals; all rasterizer/viewport/buffer/sampler/image bindings and flush boundaries flow through here.
- **Risks:** Flush-on-many-state-changes can be performance-sensitive; correctness depends on strict flush ordering; lifetime/ownership of mapped resources is external; `draw_set_images` clears using `num_sampler_views` bound, which is easy to desync from image count logic.
- **Study notes:** Track which setters use `DRAW_FLUSH_STATE_CHANGE` vs `DRAW_FLUSH_PARAMETER_CHANGE`; shader-output query helpers are the canonical indirection layer across VS/GS/TES/MS.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_context.h`
- **Purpose:** Public interface contract for draw module (context APIs, shader bind/create/delete APIs, vertex/index/mapped resource setup, pipeline controls).
- **Important symbols/config:** Core structs `draw_vertex_info`, `draw_prim_info`, `draw_so_target`; APIs for rasterizer/viewport/clip/samplers/images/textures; shader-stage creation/binding for VS/FS/GS/TCS/TES/MS; statistics and disk-cache callback hooks.
- **Dependencies:** Gallium `pipe_*` state/token types, TGSI semantic enums/info, NIR types, BLAKE3 cache key type.
- **Integration role:** Driver-facing entry points used by state trackers/software backends to feed draw module and query output-slot mapping behavior.
- **Risks:** API requires careful call ordering (documented for rasterizer bind); many functions assume caller provides valid lifetimes and stage-compatible resources.
- **Study notes:** Header comments capture key behavioral contracts (e.g., flatshade/rasterizer handoff ordering, constant buffer stride differences TGSI vs NIR).

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_decompose_tmp.h`
- **Purpose:** Generic macro-template primitive decomposer: converts input primitive topology into callback emissions (`POINT`, `LINE`, `TRIANGLE`, adjacency variants, optional `QUAD`).
- **Important symbols/config:** Expects macro-defined `FUNC`, `FUNC_VARS`, `GET_ELT`, emit macros; uses `prim`, `prim_flags`, `count`, `last_vertex_last`, `quads_flatshade_last`; sets stipple/edge flags (`DRAW_PIPE_*`).
- **Dependencies:** Mesa primitive enums and draw pipeline edge/stipple flags; external emit callbacks define actual behavior.
- **Integration role:** Reused engine for multiple stages (e.g., GS runner wrappers) to normalize complex primitive modes (strips/fans/adjacency/polygon) into simpler per-primitive callbacks.
- **Risks:** Template misuse can silently generate wrong winding/edge flags; `last_vertex_last` orientation logic is intricate; unsupported/default path asserts.
- **Study notes:** Good file to understand Gallium’s primitive restart/split flag effects and flatshade-convention-sensitive index ordering.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_fs.c`
- **Purpose:** Minimal fragment-shader object management for draw module (create/bind/delete plus shader-info scan).
- **Important symbols/config:** `draw_create_fragment_shader`, `draw_bind_fragment_shader`, `draw_delete_fragment_shader`; scans TGSI via `tgsi_scan_shader` or NIR via `nir_tgsi_scan_shader`.
- **Dependencies:** `pipe_shader_state`, TGSI/NIR shader info scanners, draw flush API.
- **Integration role:** Stores FS metadata (`tgsi_shader_info`) in draw context so pipeline stages can reason about fragment-stage semantics without full compilation here.
- **Risks:** Lightweight wrapper only; semantic mismatches are deferred to later stages; bind always flushes state.
- **Study notes:** Mirrors VS/GS management style but with far less execution machinery.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_fs.h`
- **Purpose:** Declares `draw_fragment_shader` private wrapper type.
- **Important symbols/config:** Struct fields: `base` (`pipe_shader_state`) and `info` (`tgsi_shader_info`).
- **Dependencies:** TGSI scan info definitions.
- **Integration role:** Shared type between FS management code and draw context state storage.
- **Risks:** Ownership/lifetime of `base` internals depends on creator/deleter behavior in `draw_fs.c`.
- **Study notes:** Intentionally minimal; behavior lives in `.c`.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_gs.c`
- **Purpose:** Full geometry-shader execution path for draw module, with both TGSI interpreter and LLVM JIT backends; handles input assembly, SOA batching, execution, output compaction, and per-stream primitive metadata.
- **Important symbols/config:** `draw_geometry_shader_run`, `draw_create_geometry_shader`, `draw_bind_geometry_shader`, `draw_delete_geometry_shader`, `draw_geometry_shader_new_instance`; backend hooks (`fetch_inputs`, `run`, `fetch_outputs`, `prepare`); flush policy `draw_gs_should_flush`.
- **Dependencies:** TGSI exec machine/parsing/scanning, NIR scan, optional LLVM JIT infra, draw decomposition template (`draw_gs_tmp.h`), utility primitive decomposition helpers, aligned allocation helpers.
- **Integration role:** Sits between upstream vertex/tess/mesh outputs and downstream clipping/raster pipeline, producing `draw_vertex_info` + `draw_prim_info` per vertex stream with correct primitive lengths/counts.
- **Risks:** Complex memory management across dynamic output sizes and multi-stream/multi-invocation paths; signature mismatch path zero-fills and logs only; hard assumptions (`input_primitives <= 4`) tied to SOA width; overflow scratch handling (`primitive_boundary = max+1`) is subtle and correctness-critical.
- **Study notes:** Follow dataflow: decompose input primitive -> fetch GS inputs -> periodic flush/execute -> fetch/compact outputs -> finalize prim metadata/statistics; compare TGSI vs LLVM fetch/output codepaths for behavioral parity.

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_gs.h`
- **Purpose:** Declares GS runtime structures and public/internal GS APIs.
- **Important symbols/config:** `draw_geometry_shader` struct (shader info, IO semantics, primitive config, stream accounting, invocation counters, backend function pointers), `draw_vertex_stream`, optional LLVM `draw_gs_inputs`.
- **Dependencies:** draw context types, TGSI exec/scan, draw private buffer/resource types, optional LLVM JIT types.
- **Integration role:** Shared contract used by GS creation/bind/run/destruction and by pipeline stages invoking GS.
- **Risks:** Large mutable struct with backend-specific fields increases coupling; function-pointer backend abstraction requires careful initialization.
- **Study notes:** `ccdistance_output[]`, `viewport_index_output`, `clipvertex_output` fields connect directly to clipping logic elsewhere (notably clip-test template).

### `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_gs_tmp.h`
- **Purpose:** Specialization layer that maps generic decomposition template callbacks to GS input fetch/emission functions.
- **Important symbols/config:** Defines `FUNC_VARS`, `FUNC_ENTER`, and macro bindings for `POINT/LINE/TRIANGLE/...`; explicitly rejects quad/polygon primitive kinds for GS path via assert+return.
- **Dependencies:** `draw_decompose_tmp.h`, `gs_point/gs_line/gs_tri*` helpers, rasterizer state (`flatshade_first`) to compute `last_vertex_last`.
- **Integration role:** Generates `gs_run` and `gs_run_elts` entrypoints (linear vs indexed) without duplicating decomposition logic.
- **Risks:** Assumes rasterizer state is present when computing shading order; macro-generated control flow can obscure unsupported topology handling.
- **Study notes:** Key to understanding why GS execution accepts many primitive types but still normalizes through a single decomposition engine.

