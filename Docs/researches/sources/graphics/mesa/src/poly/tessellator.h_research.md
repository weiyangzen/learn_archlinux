# Research: sources/graphics/mesa/src/poly/tessellator.h

Source group: `group-021759-0f609cba1c9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/poly/.clang-format`
- Purpose: Local clang-format policy for `src/poly`, inheriting parent style while overriding a few readability/consistency knobs.
- Important configuration:
  - `BasedOnStyle: InheritParentConfig`
  - `ColumnLimit: 80`
  - `AlignConsecutiveBitFields: Consecutive`
  - `BreakStringLiterals: false`
  - `SpaceBeforeParens: ControlStatementsExceptControlMacros`
- Dependencies: Relies on repository parent `.clang-format`; behavior is partial overlay, not standalone.
- Integration role: Keeps poly headers/kernel-facing code formatted consistently with project style plus local exceptions.
- Risks:
  - Parent config changes can silently alter formatting outcomes here.
  - `DisableFormat: false` confirms formatting is active, so mass reformatting churn is possible if tool versions differ.
- Study notes: Treat this as style metadata only; no runtime impact.

### `sources/graphics/mesa/src/poly/geometry.h`
- Purpose: Core shared ABI/util header for poly geometry/tess/vertex pipeline setup across CPU-side packing and OpenCL-side execution paths.
- Important symbols/configuration:
  - Limits: `POLY_MAX_SO_BUFFERS`, `POLY_MAX_VERTEX_STREAMS`.
  - GS dispatch model: `enum poly_gs_shape` + helpers `poly_gs_rast_vertices`, `poly_gs_rast_instances`, `poly_gs_indexed`, `poly_gs_index_size`.
  - Heap ABI: `struct poly_heap` and OpenCL alloc helpers (`poly_heap_alloc_offs`, `poly_heap_alloc`).
  - Draw/setup ABI structs:
    - `poly_vertex_params`
    - `poly_indirect_draw` (layout-compatible intent with `VkDraw[Indexed]IndirectCommand`)
    - `poly_geometry_params`
  - Tess/TCS layout helpers: `poly_tcs_in_*`, `poly_tcs_out_*`, `POLY_TES_PATCH_ID_STRIDE`.
  - Primitive packing helpers: `poly_compact_prim`, `poly_uncompact_prim`.
  - OpenCL-only execution utilities: prefix scan (`poly_work_group_scan_inclusive_add`, `poly_prefix_sum`), counter increments, indirect GS setup, robust index load/store.
  - Many `static_assert(sizeof(...) == N*4)` enforce strict binary layout.
- Dependencies:
  - Mesa/compiler headers: `compiler/libcl/libcl.h`, `compiler/shader_enums.h`, optional `compiler/libcl/libcl_vk.h`.
  - Utility math/bit ops: `util/bitscan.h`, `util/u_math.h`.
  - Runtime primitives/topology enums (`enum mesa_prim`) and decomposition helpers.
  - OpenCL builtins/barriers/subgroup operations under `__OPENCL_VERSION__`.
- Integration role:
  - Defines the contract between setup code and GPU kernels for vertex, geometry, transform feedback, tessellation, and indirect draw handling.
  - Centralizes topology/indexing semantics and memory layout so multiple kernels/shader stages can interoperate.
- Risks:
  - ABI fragility: any field/order/packing change can break CPU↔GPU interoperability.
  - Potential overflow/size issues in products like `max_indices * input_primitives * instance_count`.
  - OpenCL subgroup assumptions (e.g., broadcasting lane `31`) may be portability-sensitive.
  - Robustness behavior is explicit in index load path; subtle semantic mismatches can cause API conformance bugs.
  - Heap overflow handling uses GPU-side `printf+abort`; debugging/recovery may be coarse.
- Study notes:
  - Start by mapping struct fields to producer/consumer stages.
  - Track `__OPENCL_VERSION__` guarded code separately; it contains most execution logic.
  - Verify all `static_assert` sizes against host-side struct definitions if touching ABI.

### `sources/graphics/mesa/src/poly/meson.build`
- Purpose: Build-system entry point for `src/poly`.
- Important configuration:
  - Exposes `inc_poly = include_directories(['.', 'nir'])`.
  - Includes subdirectories: `subdir('cl')`, `subdir('nir')`.
- Dependencies: Meson build graph; downstream users consume `inc_poly`.
- Integration role: Wires poly OpenCL (`cl`) and NIR-related pieces into Mesa’s build.
- Risks:
  - Missing/renamed subdirs would break configuration at Meson time.
  - Include path assumptions (`nir`) are centralized here.
- Study notes: Use as the map for where actual implementation sources live (`cl/`, `nir/`).

### `sources/graphics/mesa/src/poly/prim.h`
- Purpose: Primitive topology vertex-ID remapping utilities, especially for strip/fan/adjacency and provoking-vertex semantics.
- Important symbols/configuration:
  - `poly_map_vertex_in_tri_strip` for odd-triangle winding/provoking handling.
  - Topology-specific helpers:
    - `poly_vertex_id_for_line_loop`
    - `poly_vertex_id_for_tri_fan`
    - `poly_vertex_id_for_tri_strip_adj`
  - Dispatcher: `poly_vertex_id_for_topology(enum mesa_prim mode, bool flatshade_first, ...)`.
- Dependencies:
  - `compiler/libcl/libcl.h`, `compiler/shader_enums.h`.
  - `mesa_vertices_per_prim(mode)` and `enum mesa_prim` values.
  - Vulkan/OpenGL topology/provoking-vertex conventions reflected in comments/logic.
- Integration role:
  - Shared canonical mapping used for vertex fetch/transform-feedback-style indexing correctness across APIs/topologies.
- Risks:
  - Off-by-one/rotation mistakes are easy here and can manifest as subtle rendering corruption.
  - Default `return 0` fallback in dispatcher can mask unsupported topology misuse.
  - Behavior depends on `flatshade_first`; wrong flag propagation yields shading/order bugs.
- Study notes:
  - Validate mappings with small hand-worked primitive sequences.
  - Focus on tri-strip adjacency path; it is the most case-heavy branch.

### `sources/graphics/mesa/src/poly/tessellator.h`
- Purpose: Tessellator parameter/ABI header defining runtime modes, partitioning enums, point representation, and packed parameter block.
- Important symbols/configuration:
  - Enums:
    - `poly_tess_partitioning` (`FRACTIONAL_ODD`, `FRACTIONAL_EVEN`, `INTEGER`)
    - `poly_tess_mode` (`COUNT`, `WITH_COUNTS`)
  - `struct poly_tess_point` (`u`, `v` fixed-size point payload).
  - `struct poly_tess_params` containing heap pointers/buffers, statistics pointer, default tess levels, patch sizing, stride/count metadata, dynamic flags (`partitioning`, `points_mode`, `isolines`, `ccw`).
  - `static_assert(sizeof(struct poly_tess_params) == 34 * 4)` for strict layout.
- Dependencies:
  - `compiler/libcl/libcl.h`.
  - `struct poly_heap` from broader poly headers (referenced via `DEVICE(struct poly_heap)`).
- Integration role:
  - Serves as the runtime control block passed to tessellation kernels and related stages (TCS/TES/GS integration via buffers/counts/index allocations).
- Risks:
  - ABI/layout drift would break kernel parameter decoding.
  - Multiple mode flags (`partitioning`, `points_mode`, `isolines`, `ccw`) increase variant/state-space complexity.
  - Commented API differences (OpenGL defaults vs Vulkan/ES behavior) imply cross-API correctness sensitivity.
- Study notes:
  - Treat as a packed wire format first, algorithm second.
  - Correlate each pointer field with producer/consumer kernels before modifying semantics.

