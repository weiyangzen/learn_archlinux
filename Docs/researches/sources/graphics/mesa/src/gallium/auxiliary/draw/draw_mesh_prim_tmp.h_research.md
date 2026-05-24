# Research: sources/graphics/mesa/src/gallium/auxiliary/draw/draw_mesh_prim_tmp.h

Source group: `group-020971-7b7576d80f0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_llvm.c`
- **Purpose**: Core LLVM JIT codegen for draw-module shader stages (VS, GS, TCS, TES), including variant creation, execution function generation, caching, fetch/store paths, clip/viewport handling, and JIT resource wiring.
- **Important symbols/config**:
  - Variant lifecycle: `draw_llvm_create_variant`, `draw_gs_llvm_create_variant`, `draw_tcs_llvm_create_variant`, `draw_tes_llvm_create_variant` + corresponding destroy functions.
  - IR cache keying: `draw_get_ir_cache_key()` using NIR serialization + BLAKE3 + variant key + output/input count.
  - JIT ABI builders: `create_*_jit_*_type()` and `LP_CHECK_MEMBER_OFFSET/STRUCT_SIZE` checks.
  - VS execution body: `draw_llvm_generate()` with fetch (`fetch_vector`, `fetch_instanced`), shader eval (`generate_vs`), clipping (`generate_clipmask`), viewport transform (`generate_viewport`), SoA->AoS writeback (`convert_to_aos`).
  - GS/TCS/TES interfaces: `draw_gs_llvm_iface`, `draw_tcs_llvm_iface`, `draw_tes_llvm_iface` callbacks for NIR/TGSI builders.
  - TCS coroutine flow: `draw_tcs_llvm_generate()` builds main + coroutine entry for staged invocation handling.
- **Dependencies**:
  - Gallivm/lp_bld stack (`lp_bld_*`, coroutine helpers, resource helpers, format fetch, mask flow).
  - Shader IR backends: TGSI + NIR (`lp_build_tgsi_soa`, `lp_build_nir_soa`).
  - Draw module state (`draw_context`, shader info, rasterizer flags, stream outputs).
  - Disk cache callbacks from `draw_context`.
- **Integration role**: This is the CPU-side programmable shader backend for draw pipeline fallback/software paths; it bridges draw state to executable JIT functions consumed by raster/assembly stages.
- **Risks**:
  - ABI fragility: many hardcoded struct layout assumptions; mismatch can silently corrupt fetch/store.
  - Complex bounds/overflow handling in fetch path; subtle regressions likely if vertex/index assumptions change.
  - TCS coroutine control flow is intricate; suspend/resume bugs can be hard to diagnose.
  - Multiple stage-specific keys and dynamic key-size math increase cache correctness risk.
- **Study notes**:
  - Trace one stage end-to-end (VS first): key build -> module gen -> `jit_func` signature -> call site.
  - Track SoA/AoS transitions (`lp_build_transpose_aos`, `draw_store_aos_array`) since many semantics bugs surface there.
  - Compare key fields in `.h` with cache key generation to verify variant determinism.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_llvm.h`
- **Purpose**: Public/private interface and data contracts for draw LLVM backend: JIT context structs, function signatures, variant structs/keys, helper accessors, and API entry points.
- **Important symbols/config**:
  - JIT contexts: `draw_vs_jit_context`, `draw_gs_jit_context`.
  - Function pointer ABIs: `draw_jit_vert_func`, `draw_gs_jit_func`, `draw_tcs_jit_func`, `draw_tes_jit_func`.
  - Variable-sized keys: `draw_*_llvm_variant_key` + size helpers + sampler/image pointer helpers.
  - Variant objects store LLVM types, compiled function handles, linked shader + list membership.
- **Dependencies**:
  - Draw core types (`draw_private.h`, `draw_vs.h`, `draw_gs.h`, `draw_tess.h`).
  - Gallivm JIT/resource/sample type definitions.
- **Integration role**: Defines the stable contract between codegen (`draw_llvm.c`) and the rest of draw module.
- **Risks**:
  - Variable-tail struct math must stay exact; any size/helper mismatch corrupts key storage.
  - `draw_*_variant_key_size()` for GS/TCS/TES multiplies `nr_images` by `sizeof(lp_sampler_static_state)` (not image type), which is a maintenance hazard unless sizes are guaranteed equal.
  - Commented ordering constraints in JIT context structs are critical; reordering breaks generated code.
- **Study notes**:
  - Keep this header synchronized with all `create_*_jit_context_type` builders.
  - Verify any new key bitfields are zero-initialized (`memset`) and included in cache hashes.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_mesh.c`
- **Purpose**: Mesh shader object creation/bind/delete in draw module, with output semantic discovery from NIR.
- **Important symbols/config**:
  - `draw_create_mesh_shader()`: scans NIR to `tgsi_shader_info`, records output slots (`POSITION`, `VIEWPORT_INDEX`, `CLIPVERTEX`, `CLIPDIST`) and primitive type.
  - `draw_bind_mesh_shader()`: updates draw context mesh state and output counts, flushes pipeline state.
- **Dependencies**:
  - NIR scan bridge (`nir_tgsi_scan_shader`), TGSI semantic enums, draw context state.
- **Integration role**: Lightweight state object feeding later mesh primitive assembly / pipeline stages.
- **Risks**:
  - `viewport_index_output` has no explicit default init before semantic scan; relies on allocation zeroing and actual usage discipline.
  - Assumes NIR path (`state->ir.nir`) exists.
- **Study notes**:
  - Cross-check how `ms.position_output`, `clipvertex_output`, `ccdistance_output` are consumed downstream.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_mesh.h`
- **Purpose**: Mesh shader state struct declaration for draw module.
- **Important symbols/config**:
  - `struct draw_mesh_shader` fields mirror needed output semantic metadata and primitive type.
- **Dependencies**:
  - Draw context/types and TGSI scan info.
- **Integration role**: Shared contract for mesh state between creation/binding and execution/assembly.
- **Risks**:
  - Output index fields are unsigned; invalid sentinel handling must be consistent with creators/users.
- **Study notes**:
  - Confirm consumers tolerate unset optional outputs (`viewport_index_output`, clip distance entries).

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_mesh_prim.c`
- **Purpose**: Mesh primitive assembler; converts mesh shader outputs (vertex + per-primitive payload) into linear draw-compatible primitive/vertex streams.
- **Important symbols/config**:
  - Core helpers: `add_prim`, `copy_verts`, `cull_prim`, `prim_point/line/tri`.
  - Decomposition dispatch via template inclusion (`draw_mesh_prim_tmp.h`) into `assembler_run_linear` and `assembler_run_elts`.
  - Entry: `draw_mesh_prim_run()` allocates output buffers, iterates input primitive batches, assembles output.
- **Dependencies**:
  - Draw primitive/vertex info structures.
  - `draw_decompose_tmp.h` template behavior.
  - Mesa primitive helpers (`mesa_vertices_per_prim`).
- **Integration role**: Bridge from mesh-shader-style outputs to classic draw pipeline primitive format.
- **Risks**:
  - Reallocation per primitive in `add_prim` is O(n²)-ish for large primitive counts.
  - Per-primitive pointer math uses `added_prim_size * 8`; implicit lane/packing assumption is not self-documented and easy to break.
  - No explicit bounds checks on referenced vertex indices.
- **Study notes**:
  - Validate per-primitive memory layout contract with mesh shader producer.
  - Consider pre-sizing `primitive_lengths` to reduce realloc churn.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_mesh_prim.h`
- **Purpose**: Public entry declaration for mesh primitive assembler.
- **Important symbols/config**:
  - `draw_mesh_prim_run(...)` interface includes per-primitive input blob + optional cull index.
- **Dependencies**:
  - Draw context/primitive/vertex structs.
- **Integration role**: API boundary used by mesh processing path before draw pipeline stages.
- **Risks**:
  - Opaque `void *per_prim_inputs` requires strict external agreement on layout/stride.
- **Study notes**:
  - Document expected per-primitive packing near call sites for maintainability.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_mesh_prim_tmp.h`
- **Purpose**: Template glue for primitive decomposition specialized to mesh assembler callbacks.
- **Important symbols/config**:
  - Defines `POINT/LINE/TRIANGLE` macros mapped to `prim_*` helpers.
  - Restricts supported input primitive classes to points/lines/triangles.
  - Includes shared decomposer template `draw_decompose_tmp.h`.
- **Dependencies**:
  - Compile-time macro protocol of decompose template.
- **Integration role**: Reuses generic decomposition logic for both linear and indexed mesh inputs.
- **Risks**:
  - Unsupported primitive enum paths assert/return; behavior depends on upstream filtering.
- **Study notes**:
  - Good place to extend if mesh path later supports strips/fans adjacency modes.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe.c`
- **Purpose**: Core primitive pipeline orchestration for draw module (stage creation/destruction, primitive emission for indexed/linear draws, flushing).
- **Important symbols/config**:
  - Stage bootstrap: `draw_pipeline_init()` wires ordered stages (`validate` first; wide/clip/cull/etc available).
  - Primitive emitters: `do_point`, `do_line`, `do_triangle`.
  - Decomposition runners:
    - Indexed: `pipe_run_elts` via `draw_pt_decompose.h`.
    - Linear: `pipe_run_linear` via same template.
  - Public runners: `draw_pipeline_run`, `draw_pipeline_run_linear`, plus `draw_pipeline_flush`.
- **Dependencies**:
  - Draw stage implementations (`draw_*_stage` constructors).
  - Shared decomposition templates.
- **Integration role**: Central “primitive conveyor belt” from prepared vertices to raster backend stages.
- **Risks**:
  - Indexed path clamps with `MIN2(elts[idx], max_index)` which masks OOB errors into last vertex usage; safe but may hide upstream bugs.
  - Pipeline stage ordering correctness is critical; subtle rendering differences if changed.
- **Study notes**:
  - Read alongside `draw_validate_stage` to see when `pipeline.first` reroutes.
  - Debug path includes OOB index warning logic worth keeping enabled in dev builds.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe.h`
- **Purpose**: Draw primitive stage interface definitions and utility helpers.
- **Important symbols/config**:
  - `struct prim_header` and `struct draw_stage` callback vtable.
  - Stage constructor prototypes and passthrough helpers.
  - `dup_vert()` utility copies full post-VS vertex payload and resets `vertex_id`.
- **Dependencies**:
  - Draw context and private vertex layout knowledge.
- **Integration role**: Common contract all draw pipeline stages implement.
- **Risks**:
  - `dup_vert` size computation depends on `draw_num_shader_outputs`; mismatch with actual allocated temporary vertex sizes causes overwrite risk.
- **Study notes**:
  - Useful anchor for understanding how AA/cull/clip stages compose.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_aaline.c`
- **Purpose**: Optional AA-line pipeline stage that converts lines to quads/triangles and swaps in an augmented fragment shader for coverage computation.
- **Important symbols/config**:
  - Stage type: `struct aaline_stage`.
  - FS transformation paths:
    - TGSI transform callbacks (`aa_transform_*`) inject generic input/temp/immediate + alpha coverage math.
    - NIR path via `nir_lower_aaline_fs`.
  - Runtime binding override hooks: intercept `pipe->create_fs_state/bind/delete`.
  - First-use lazy setup: `aaline_first_line()` binds AA FS + no-cull rasterizer then switches stage handler to fast path.
- **Dependencies**:
  - Draw stage pipeline + temporary vertex duplication.
  - TGSI transform infra and NIR lowering helper.
  - Driver FS/rasterizer function pointers.
- **Integration role**: Software fallback/augmentation when hardware lacks native smooth lines.
- **Risks**:
  - Overrides driver FS callbacks globally on install; ordering/lifetime bugs can destabilize other paths.
  - Geometric expansion math divides by line length; degenerate zero-length lines are sensitive.
  - State restoration relies on flush path correctness.
- **Study notes**:
  - Compare with point AA stage; same pattern but different shader math and geometry expansion.
  - Validate behavior with/without half-pixel-center rasterization.

## `sources/graphics/mesa/src/gallium/auxiliary/draw/draw_pipe_aapoint.c`
- **Purpose**: Optional AA-point stage that expands points to quads and applies a generated fragment shader to compute circular coverage and alpha modulation.
- **Important symbols/config**:
  - Stage type: `struct aapoint_stage` with radius, point-size slot, texcoord slot.
  - FS transform paths:
    - TGSI transform inserts distance/kill/coverage instructions (`aa_transform_*`).
    - NIR path uses `nir_lower_aapoint_fs`.
  - Geometry expansion in `aapoint_point()` writes quad vertices and synthetic generic coords (`S,T,k,1`).
  - Driver hook override/install mirrors AA-line stage.
- **Dependencies**:
  - Draw stage API, shader info for `PSIZE`, TGSI/NIR transform utilities.
- **Integration role**: Software AA point rendering when smooth points requested and not natively handled.
- **Risks**:
  - Similar global driver-callback override risk as AA lines.
  - Coverage formula depends on `radius`; very small/degenerate sizes can stress numeric assumptions.
  - Requires correct extra-vertex-attrib management across flush/reset.
- **Study notes**:
  - Key runtime branch: per-vertex size (`PSIZE`) vs rasterizer fixed size.
  - Verify bool type handling in NIR lowering (`nir_alu_type bool_type`) for backend compatibility.

