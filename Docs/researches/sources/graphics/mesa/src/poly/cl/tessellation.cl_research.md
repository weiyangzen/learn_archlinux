# Research: sources/graphics/mesa/src/poly/cl/tessellation.cl

Source group: `group-021760-b308260faff0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/poly/cl/geometry.cl`

- **Purpose**: OpenCL helper layer for geometry/primitive processing in Mesa `poly`, especially transform feedback (XFB), topology-specific vertex mapping, and GS prepass counter/buffer updates.
- **Important symbols/config**:
  - XFB helpers: `xfb_prim`, `poly_xfb_vertex_copy_in_strip`, `poly_xfb_vertex_offset`, `poly_xfb_vertex_address`.
  - Topology mapping: `poly_vertex_id_for_*` (`line`, `tri`, adjacency variants), `poly_map_to_*_adj`.
  - GS/XFB accounting: `poly_previous_xfb_primitives`, `setup_xfb_buffer`, `poly_pre_gs`.
  - Buffer/address helpers: `poly_vertex_output_address`, `poly_load_index_buffer`, `poly_load_xfb_count_address`.
- **Dependencies**:
  - `poly/geometry.h`, `poly/prim.h`, `poly/tessellator.h` for enums/layout helpers.
  - `compiler/libcl/libcl_vk.h` and `nir_ro_to_rw_poly` for Vulkan/OpenCL memory model interop.
  - `util/macros.h`, `util/u_math.h` for utility ops (`sub_sat`, `BITFIELD_BIT`, min/max).
- **Integration role**:
  - Shared kernel-side utility code consumed by generated/compiled CL shaders in `libpoly.spv`.
  - Bridges draw/GS invocation bookkeeping with XFB buffer overflow handling and query counters.
- **Risks**:
  - Off-by-one/overflow sensitivity in XFB size math (`setup_xfb_buffer`) and strip copy logic.
  - Correctness tightly depends on primitive mode + `flatshade_first` behavior (provoking vertex remap).
  - Counter updates assume expected prefix-sum/count-buffer contract; mismatch can corrupt offsets.
- **Study notes**:
  - Read `poly_pre_gs` first; it is the orchestration point.
  - Then trace one topology path (`TRIANGLE_STRIP`, adjacency) through `poly_vertex_id_for_*`.
  - Validate assumptions around inclusive prefix sums in `poly_previous_xfb_primitives`.

---

## `sources/graphics/mesa/src/poly/cl/meson.build`

- **Purpose**: Build pipeline for CL sources into SPIR-V and then C/C++ embedded artifacts.
- **Important symbols/config**:
  - `libpoly_shader_files`: `geometry.cl`, `tessellation.cl`.
  - `libpoly_shaders_spv`: `prog_mesa_clc` compiles CL to `libpoly.spv` with include paths and `cl_args`.
  - `libpoly_shaders`: `prog_vtn_bindgen2` emits `libpoly.cpp` + `libpoly.h`.
  - `idep_libpoly`: dependency exposing generated sources/includes.
- **Dependencies**:
  - Build tools `prog_mesa_clc`, `prog_vtn_bindgen2`.
  - Source-tree include roots (`include`, `src/compiler/libcl`, local `poly` paths).
- **Integration role**:
  - Converts kernel sources into host-consumable generated code; central to linking CL kernels into Mesa runtime.
- **Risks**:
  - Include path drift can break CL compile silently at integration time.
  - Shader file list is manual; adding new CL helper files requires updating this list.
- **Study notes**:
  - Any CL symbol changes in headers used by `geometry.cl`/`tessellation.cl` must be reflected before this target runs.
  - Check generated `libpoly.h/cpp` ABI expectations when editing kernel function signatures.

---

## `sources/graphics/mesa/src/poly/cl/restart.h`

- **Purpose**: Primitive-restart unrolling/counting utilities for indexed draws in CL kernels, with subgroup/workgroup-safe restart scanning.
- **Important symbols/config**:
  - Scratch declaration macro: `POLY_DECL_UNROLL_RESTART_SCRATCH`.
  - Subgroup ballot packing/unpacking: `poly_store_local_ballot_arr`, `poly_load_local_ballot_arr`, `poly_ballot_ctz`.
  - Workgroup search primitive: `poly_work_group_first_true`.
  - Main routines: `poly_setup_unroll_for_draw`, `poly_unroll_restart`, `poly_count_restart_prims`.
- **Dependencies**:
  - `compiler/libcl/libcl.h` subgroup builtins and barriers.
  - `poly/geometry.h`, `poly/prim.h` for topology decomposition and index helpers.
- **Integration role**:
  - Preprocesses indexed draws containing restart markers into restart-free decomposed index buffers and updated indirect draw descriptors.
- **Risks**:
  - Subgroup-size-specific storage logic must match hardware-supported subgroup widths (8..128).
  - Barrier/scratch synchronization correctness is critical; misuse causes nondeterministic restart detection.
  - Allocation in `poly_setup_unroll_for_draw` is not atomic for multidraw (explicit TODO).
- **Study notes**:
  - Verify `poly_work_group_first_true` behavior for non-multiple subgroup counts.
  - Compare `poly_unroll_restart` and `poly_count_restart_prims` loops; they intentionally share restart traversal logic.

---

## `sources/graphics/mesa/src/poly/cl/tessellation.cl`

- **Purpose**: Lightweight CL entry/helper functions for tessellation control/evaluation data access and address mapping.
- **Important symbols/config**:
  - Patch sizing/ID helpers: `poly_tcs_patch_vertices_in`, `poly_tes_patch_vertices_in`, `poly_tcs_unrolled_id`, `poly_tes_patch_id`.
  - TES index load with winding flip: `poly_load_tes_index` (`p->ccw` swaps tri vertices 1/2).
  - Buffer addressing: `poly_tcs_out_address`, `poly_tes_in_address`.
  - Coord/default level loads: `poly_load_tess_coord`, `poly_tess_level_outer_default`, `poly_tess_level_inner_default`.
- **Dependencies**:
  - `poly/geometry.h` and `poly/tessellator.h` for structs/constants (`POLY_TES_PATCH_ID_STRIDE`, offset helpers).
- **Integration role**:
  - Glue between tessellator-generated buffers and TES/TCS shader lowering paths in compute-style execution.
- **Risks**:
  - Addressing relies on strict element-size conventions (`<< 2`, fixed-point coord packing).
  - `raw_id` packing assumptions must stay consistent with producer kernels.
- **Study notes**:
  - Track `raw_id` lifecycle across producer/consumer kernels to validate patch/vertex decoding.
  - `poly_load_tes_index` is a good checkpoint for front-face/winding behavior in tess+geom pipelines.

---

## `sources/graphics/mesa/src/poly/cl/tessellator.h`

- **Purpose**: Core fixed-function tessellator implementation (ported/reference-style) generating domain points and index topology for isoline/tri/quad patches.
- **Important symbols/config**:
  - Fixed-point model: `FXP_*` constants, `floatToFixed`, `fxpCeil/fxpFloor`, `PlacePointIn1D`.
  - Tess factor handling: `clamp_factor`, `ComputeTessFactorCtx`, `NumPointsForTessFactor`.
  - Output/control structures: `CHWTessellator`, `INDEX_PATCH_CONTEXT{,2}`.
  - Geometry emission: `DefinePoint`, `DefineIndex`, `DefineTriangle`, `StitchRegular`, `StitchTransition`.
  - Main processors: `poly_tess_isoline_process`, `poly_tess_tri_process`, `poly_tess_quad_process`.
  - Allocation/draw plumbing: `poly_draw`, `poly_draw_points`, `poly_heap_alloc_points`.
- **Dependencies**:
  - `poly/geometry.h`, `poly/tessellator.h`, `util/u_math.h`.
  - Heap/counter/index buffers in `poly_tess_params`.
- **Integration role**:
  - Produces tess domain coordinates + connectivity used by TES execution; supports count-only and with-counts modes for multi-pass allocation flows.
- **Risks**:
  - Very high algorithmic complexity; many edge-case branches (odd/even, degenerate center rings, patch-index remapping).
  - Fixed-point rounding and parity rules are correctness-critical and easy to regress.
  - Patched-index paths (`bUsingPatchedIndices*`) are fragile around ring wraparound and degenerate strips.
- **Study notes**:
  - Read in layers: helpers (`clamp/FXP`) -> stitching primitives -> one topology (`isoline`) -> then `tri` and `quad`.
  - For regression analysis, focus on special cases: all tess factors `1`, fractional odd/even behavior, and center triangulation paths.


