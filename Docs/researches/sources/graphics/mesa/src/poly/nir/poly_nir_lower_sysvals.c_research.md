# Research: sources/graphics/mesa/src/poly/nir/poly_nir_lower_sysvals.c

Source group: `group-021761-ee241a008645`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/poly/nir/meson.build`
- Purpose: Defines the `libpoly_nir` static library build unit for Poly/NIR lowering passes.
- Important symbols/configuration:
  - `libpoly_nir_files`: `poly_nir_lower_gs.c`, `poly_nir_lower_sysvals.c`, `poly_nir_lower_tess.c`, `poly_nir_lower_vs.c`.
  - `static_library('libpoly_nir', ...)` with `gnu_symbol_visibility : 'hidden'`.
  - `c_args`: includes `no_override_init_args` and `-Wno-c2x-extensions`.
  - `build_by_default : false` (built when depended on, not standalone default target).
- Dependencies: `idep_nir`, `idep_mesautil`, `idep_libpoly`, plus include dir `inc_poly`.
- Integration role: Packaging boundary for Poly-specific NIR lowering logic used by higher-level Poly pipeline components.
- Risks: Hidden symbols reduce accidental ABI exposure but can obscure link/debug issues; warning suppression may mask portability issues.
- Study notes: Track who pulls `libpoly_nir` transitively; this file is the entry point to understanding compilation and link surface.

## `sources/graphics/mesa/src/poly/nir/poly_nir.h`
- Purpose: Public interface for Poly NIR lowering helpers/passes across VS/GS/TCS/TES/sysvals.
- Important symbols/configuration:
  - APIs: `poly_nir_lower_sw_vs`, `poly_nir_lower_vs_before_gs`, `poly_nir_lower_gs`, `poly_nir_lower_tcs`, `poly_nir_lower_tes`, `poly_nir_lower_sysvals`.
  - I/O helper: `poly_load_per_vertex_input`, ID helper `poly_nir_load_vertex_id`.
  - `struct poly_gs_info`: key GS lowering contract (`mode`, `count_words`, `max_indices`, `xfb`, `prefix_sum`, `multistream`, `shape`, `topology[64]`).
  - TCS helpers: `poly_tcs_per_vertex_outputs`, `poly_tcs_output_stride`.
- Dependencies: `poly/geometry.h`, `nir.h`, `shader_enums.h`, standard integer/bool headers.
- Integration role: Shared contract between lowering implementations and downstream stages consuming generated auxiliary shaders and GS metadata.
- Risks: `topology[64]` is intentionally bounded; callers must handle fallback when static topology exceeds this bound.
- Study notes: `poly_gs_info` is the most important structure to follow through GS pipeline setup.

## `sources/graphics/mesa/src/poly/nir/poly_nir_lower_gs.c`
- Purpose: Core GS lowering pipeline; rewrites GS semantics into Poly’s compute/VS-based execution model and produces auxiliary shaders (`gs_count`, `gs_copy`, `pre_gs`).
- Important symbols/configuration:
  - Intrinsic rewrite flow: `lower_gs_intrinsics`, `rewrite_intrinsics`, `emit_primitive`.
  - Input lowering: `poly_load_per_vertex_input`, `lower_gs_inputs`, topology mapping helpers.
  - ID lowering: `lower_id`, `load_primitive_id`, `load_instance_id`.
  - Auxiliary shader builders:
    - `create_geometry_count_shader` for dynamic counts/XFB count handling.
    - `create_gs_rast_shader` for rasterization copy stage.
    - `create_pre_gs` for indirect draw/XFB/query patch-up compute kernel.
  - Shape/topology optimization: `optimize_static_topology` with `POLY_GS_SHAPE_*` modes.
  - Main entry: `poly_nir_lower_gs(...)` orchestrates passes, cleanup, static count analysis, side-effect stripping, key emission.
  - VS-before-GS lowering: `poly_nir_lower_vs_before_gs`.
- Dependencies:
  - NIR builder/passes/intrinsics (`nir_shader_intrinsics_pass`, many `NIR_PASS` optimizations).
  - Poly CL/libpoly ops (`poly_write_strip`, `poly_pre_gs`, XFB address/count helpers).
  - Mesa/Gallium enums and utilities (`MESA_PRIM_*`, `PIPE_STAT_QUERY_*`, bit utilities).
- Integration role:
  - Converts one GS into a coordinated multi-shader execution strategy.
  - Emits metadata (`poly_gs_info`, `poly_xfb_key`) consumed by runtime scheduling/buffer management.
  - Bridges graphics-style GS behavior into compute-like execution + final raster-friendly VS stage.
- Risks:
  - High complexity and many invariants (stream masks, count buffers, topology assumptions, instancing lowering).
  - Static topology recognition is conservative; misclassification falls back to dynamic indexed path (performance risk).
  - Side-effect stripping must preserve required stores/atomics; mistakes risk silent correctness regressions.
  - Multi-stream and XFB interactions are fragile and query-sensitive.
- Study notes:
  - Read `poly_nir_lower_gs` top-to-bottom as control spine.
  - Then inspect three generators in order: count shader, raster shader, pre-GS shader.
  - Keep an explicit map of where each intrinsic family is consumed/removed/replaced.

## `sources/graphics/mesa/src/poly/nir/poly_nir_lower_sysvals.c`
- Purpose: Lowers Poly-specific sysvalue intrinsics into explicit loads from vertex parameter buffers.
- Important symbols/configuration:
  - `lower_sysvals_intr` handles:
    - `nir_intrinsic_load_index_size_poly` -> `poly_index_size`.
    - `nir_intrinsic_load_vs_outputs_poly` -> `poly_vertex_outputs`.
  - Entry point: `poly_nir_lower_sysvals`.
- Dependencies: `nir_builder`, `poly/cl/libpoly.h`, `poly_nir.h`.
- Integration role: Removes abstract sysval intrinsics early so later lowering stages operate on concrete buffer-derived values.
- Risks: Narrow scope; missing handling for newly introduced sysvals would leave unresolved intrinsics.
- Study notes: Small but critical glue pass; verify ordering relative to passes that expect concrete index/output masks.

## `sources/graphics/mesa/src/poly/nir/poly_nir_lower_tess.c`
- Purpose: Lowers tessellation control/evaluation shader intrinsics to Poly buffer-addressed memory operations and execution IDs.
- Important symbols/configuration:
  - TCS helpers: `tcs_unrolled_id`, `poly_tcs_per_vertex_outputs`, `poly_tcs_output_stride`, `tcs_out_addr`, `tcs_load_input`.
  - TCS lowering core: `lower_tcs_impl` + `lower_tcs`; replaces barriers, IDs, patch/tess defaults, input/output loads/stores.
  - TES lowering core: `lower_tes_impl` + `lower_tes`; handles tess coords, patch IDs, tess level/input loads.
  - TES mode split:
    - `to_hw_vs=true`: convert TES metadata to VS (`tes_poly = true`), optionally ensure point size.
    - `to_hw_vs=false`: `lower_tes_indexing` uses tess index buffer path.
  - Final arithmetic canonicalization: `nir_lower_idiv`.
- Dependencies: NIR intrinsics/builder, Poly libpoly tess address helpers, geometry/shader enums.
- Integration role: Makes tess stages compatible with Poly compute-style data flow while optionally retargeting TES as HW VS.
- Risks:
  - Addressing correctness depends on packed layout params (`patch_outputs_written`, `tcs_vertices_out`, output masks).
  - Barrier removal assumes “patch fits in subgroup”; backend/hardware model must uphold that invariant.
- Study notes: Focus on address constructors (`tcs_out_addr`, `lower_tes_load`) to understand memory layout contracts.

## `sources/graphics/mesa/src/poly/nir/poly_nir_lower_vs.c`
- Purpose: Implements software VS input assembly for Poly prepasses (especially before GS/tess flows).
- Important symbols/configuration:
  - `poly_nir_load_vertex_id`:
    - Conditionally indexes through index buffer when `index_size != 0`.
    - Applies `first_vertex` bias after index resolution.
  - Pass callback `lower` rewrites:
    - `load_vertex_id` from `global_invocation_id.x`.
    - `load_instance_id` from `global_invocation_id.y`.
  - Entry point: `poly_nir_lower_sw_vs`.
- Dependencies: NIR builder/intrinsics and Poly libpoly vertex parameter/index helpers.
- Integration role: Normalizes VS ID semantics for compute-like dispatch model before later topology-aware stages.
- Risks: Incorrect index-size handling or bias order would break base-vertex/index-bias semantics.
- Study notes: This file is compact; pair it with `poly_nir_lower_vs_before_gs` in GS file for full VS-in-Poly path understanding.

