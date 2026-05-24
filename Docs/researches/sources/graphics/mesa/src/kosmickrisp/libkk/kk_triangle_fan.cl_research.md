# Research: sources/graphics/mesa/src/kosmickrisp/libkk/kk_triangle_fan.cl

Source group: `group-021587-ce4d374d5e27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/kosmickrisp/libkk/kk_draws.cl`
- **Purpose**: Implements a compute kernel used to support generic `drawIndirectCount` by cloning an indirect draw buffer and zeroing entries past the runtime draw count.
- **Important symbols/config**:
  - `libkk_predicate_indirect(...)`: main kernel.
  - `indexed__2`: selects indirect record width (`5` words indexed vs `4` words non-indexed).
  - `stride_el`: input stride in 32-bit elements.
  - `enabled = draw < *draw_count`: predicate for keeping vs zeroing a draw.
- **Dependencies**:
  - `compiler/libcl/libcl_vk.h` for kernel macros/builtins (`KERNEL`, `cl_global_id`).
- **Integration role**: Preprocesses indirect command data so later draw execution can consume a contiguous buffer with disabled draws already neutralized.
- **Risks**:
  - No explicit bounds check on dispatched `draw`; correctness depends on host dispatch size matching allocated `out`.
  - Assumes `stride_el` and `indexed__2` match actual input layout.
- **Study notes**:
  - Kernel is intentionally simple/portable; predication is implemented by data rewrite, not conditional draw execution downstream.

### `sources/graphics/mesa/src/kosmickrisp/libkk/kk_query.cl`
- **Purpose**: Query utility kernels for reset, immediate writes, and Vulkan-style query result copyout.
- **Important symbols/config**:
  - `query_report(...)`: remaps logical query index to physical result slot via `oq_index` (occlusion allocation indirection).
  - `libkk_reset_query(...)`: clears reports and optionally availability; if `availability == NULL`, writes sentinel semantics into `results`.
  - `libkk_write_u32_array(...)`: batched immediate device writes from `{address,value}` pairs.
  - `libkk_copy_queries(...)`: formats query results into destination memory with `VkQueryResultFlagBits` handling:
    - `VK_QUERY_RESULT_PARTIAL_BIT`
    - `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT`
    - uses `vk_write_query(...)` for packing/width/stride behavior.
- **Dependencies**:
  - `compiler/libcl/libcl_vk.h`
  - `kk_query.h` (`libkk_imm_write`, unavailable sentinel)
  - Vulkan query flag enums/helpers from included headers.
- **Integration role**: Acts as GPU-side query-management path: lifecycle reset + host-visible copy formatting compatible with Vulkan query result rules.
- **Risks**:
  - Correctness depends on consistent `reports_per_query` across producer/consumer paths.
  - Availability source differs by query type/path (`availability[]` vs sentinel in `results[]`), so mixed assumptions can break status interpretation.
  - Commented uncertainty (`XXX: is this supposed to happen on the begin?`) flags potential semantic edge in reset timing.
- **Study notes**:
  - Occlusion remap (`oq_index`) is central: logical query ID is not guaranteed to be direct index into `results`.

### `sources/graphics/mesa/src/kosmickrisp/libkk/kk_query.h`
- **Purpose**: Shared query-side definitions consumed by OpenCL kernels.
- **Important symbols/config**:
  - `struct libkk_imm_write { DEVICE(uint32_t) address; uint32_t value; }`
  - `LIBKK_QUERY_UNAVAILABLE` defined as `uint64_t(-1)` sentinel.
- **Dependencies**:
  - `compiler/libcl/libcl.h` for `DEVICE(...)` address-space macro/types.
- **Integration role**: ABI contract between CPU-side setup and GPU-side kernels (`libkk_write_u32_array`, query availability logic).
- **Risks**:
  - Struct layout/packing must remain stable across codegen boundaries.
  - Sentinel choice must stay aligned with all readers that infer availability from `results`.
- **Study notes**:
  - Minimal header, but high coupling point: any change here impacts kernel-call data layout.

### `sources/graphics/mesa/src/kosmickrisp/libkk/kk_triangle_fan.cl`
- **Purpose**: Unrolls/decomposes indexed or non-indexed primitive streams (with primitive-restart handling) into linearized index output suitable for downstream pipeline consumption.
- **Important symbols/config**:
  - `load_index(...)`: abstracts direct ID vs index-buffer fetch (`index_size == 0` supports index promotion path).
  - `kk_setup_unroll_for_non_indexed_draw(...)`: allocates output index space and builds draw descriptor for non-indexed input.
  - `libkk_unroll_geometry_and_restart(...)`: core kernel:
    - allocates output buffer via heap helpers
    - scans for restart boundaries
    - computes decomposed primitive counts via `u_decomposed_prims_for_vertices`
    - maps topology with `poly_vertex_id_for_topology`
    - stores rebuilt indices via `poly_store_index`
    - updates `out_draw[0]` final vertex/index count.
  - `TODO_KOSMICKRISP` markers indicate intended subgroup/parallelization upgrades not yet enabled.
- **Dependencies**:
  - `compiler/libcl/libcl_vk.h`
  - `compiler/shader_enums.h`
  - `poly/cl/restart.h`, `poly/geometry.h`
  - poly heap/index helpers (`poly_heap_alloc_offs`, `poly_setup_unroll_for_draw`, `poly_load_index`, `poly_store_index`).
- **Integration role**: Geometry preprocessing stage that normalizes complex topologies/restart behavior into a canonical index stream and patched draw parameters.
- **Risks**:
  - Currently `KERNEL(1)` and partially serialized loops suggest performance limitations vs intended parallel design.
  - Heap allocation note says multidraw should be atomic but is not wired; future multidraw enablement could introduce races.
  - Restart scan fallback path is scalar due to disabled subgroup logic; correctness likely fine, performance potentially poor.
- **Study notes**:
  - This file mixes correctness path and future optimization scaffolding; TODO blocks are important for understanding current vs target execution model.

### `sources/graphics/mesa/src/kosmickrisp/libkk/meson.build`
- **Purpose**: Build pipeline for compiling `libkk` OpenCL kernels to SPIR-V and generating C/C++ integration artifacts.
- **Important symbols/config**:
  - `libkk_shader_files`: `kk_draws.cl`, `kk_triangle_fan.cl`, `kk_query.cl`.
  - `libkk_spv` (`prog_mesa_clc`): compiles CL sources to `libkk.spv` with include paths and `cl_args`.
  - `libkk` (`prog_vtn_bindgen2`): generates `libkk.cpp` + `libkk.h` from SPIR-V.
  - `libkk_shaders` (`prog_kk_clc`): emits `libkk_shaders.h` + `libkk_shaders.c`.
  - `libkk_shaders_lib`: static library wrapper (temporary per TODO) linked with `libpoly_nir`.
  - `declare_dependency(...)` blocks expose generated outputs/includes to other targets.
- **Dependencies**:
  - Toolchain executables: `prog_mesa_clc`, `prog_vtn_bindgen2`, `prog_kk_clc`.
  - Include roots from project `include`, `src/compiler/libcl`, `src/poly/cl`, local dirs.
  - Link dependencies: `idep_nir`, `idep_mesautil`, `idep_libpoly`, `libpoly_nir`.
- **Integration role**: Connects kernel sources to runtime/driver codegen and linkage, producing both callable entrypoints and shader blobs.
- **Risks**:
  - Generated artifacts are tightly coupled to tool versions/CLI contracts.
  - Include path drift can silently break kernel compilation.
  - TODO indicates transitional build artifact (`libkk_shaders_lib`) that may accumulate tech debt if not removed.
- **Study notes**:
  - Two generation flows exist (`vtn_bindgen2` and `kk_clc` outputs), implying distinct consumers (entrypoints/trampoline vs embedded shader assets).

