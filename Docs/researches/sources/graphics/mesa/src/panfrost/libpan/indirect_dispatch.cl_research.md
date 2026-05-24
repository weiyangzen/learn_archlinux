# Research: sources/graphics/mesa/src/panfrost/libpan/indirect_dispatch.cl

Source group: `group-021741-37ab3c26b65e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/copy.cl`
- Purpose: Tiny GPU fill helpers for libpan shader pack, writing either scalar `uint32_t` or `uint4` values into global buffers.
- Important symbols/configuration: `panlib_fill`, `panlib_fill_uint4` (`KERNEL(32)`), plus scalar variants `panlib_fill_scalar`, `panlib_fill_uint4_scalar` (`KERNEL(1)`); all gated by `#if PAN_ARCH >= 6`.
- Dependencies: `compiler/libcl/libcl.h` for kernel macros/types and `cl_global_id`.
- Integration role: Likely used as generic device-side memset/fill primitives in Vulkan/driver paths where CPU-side fill is not ideal.
- Risks: No bounds checks; correctness depends on dispatch dimensions matching buffer length. Scalar vs vector kernel widths imply scheduling/perf assumptions.
- Study notes: Compare call sites to confirm when `KERNEL(32)` vs `KERNEL(1)` is selected and how launch size is derived.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/draw_helper.cl`
- Purpose: Device-side patching and query math for indirect draw workflows across Panfrost architectures (v10+ query updates; v6/v7 draw descriptor patching).
- Important symbols/configuration:  
  - v10+: `SUBGROUP_SIZE=16`; kernels `panlib_update_prims_generated_query_restart` and `panlib_update_prims_generated_query_indirect` compute primitive counts for pipeline statistics queries.  
  - v6/v7: `struct panlib_draw_info` and patch pipeline (`panlib_patch_draw_*`, `panlib_patch_varying_bufs`, `panlib_patch_attrib_buf`, `panlib_patch_attrib`).  
  - Public kernels: `panlib_draw_indirect_helper`, `panlib_draw_indexed_indirect_helper`, `panlib_draw_index_minmax_search_helper`.
- Dependencies: `libcl`, `libcl_vk`, `shader_enums`, `gen_macros`, `pan_encoder`, `poly/cl/restart.h`, local `draw_helper.h`; heavy use of `pan_pack/pan_unpack`, Mali descriptor structs, atomics, Vulkan indirect command structs.
- Integration role: Core glue between Vulkan indirect draw parameters and low-level Mali job/descriptor state; also computes indexed min/max and primitives-generated query values.
- Risks: Descriptor patching is pointer/offset-sensitive; wrong `pan_section_offset` or layout assumptions can corrupt jobs. Atomic offset allocation in varying buffers can overrun if size/accounting is wrong. Architecture guards are strict; miscompiled `PAN_ARCH` could silently exclude required kernels.
- Study notes: Trace host-side setup of `*_valid` bitmasks and descriptor arrays first; then verify invariants around `vertex_range`, `padded_vertex_count`, and indexed `min/max` prepass.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/draw_helper.h`
- Purpose: Shared ABI definitions for draw helper kernels on PAN_ARCH 6/7.
- Important symbols/configuration: `enum panlib_varying_buf_id`; structs `libpan_draw_helper_index_min_max_result`, `libpan_draw_helper_varying_buf_info`, `libpan_draw_helper_attrib_buf_info`, `libpan_draw_helper_attrib_info`; all behind `#if (PAN_ARCH == 6 || PAN_ARCH == 7)`.
- Dependencies: `stdatomic.h`, `stdint.h`, `libcl.h`, `gen_macros.h`.
- Integration role: Defines binary contract between CPU driver code and CL kernels in `draw_helper.cl`.
- Risks: “Keep in sync” comments indicate coupling to external enums/packing; drift breaks descriptor interpretation.
- Study notes: Verify host code writes `atomic_uint offset` with correct initialization and memory visibility before dispatch.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/indirect_dispatch.cl`
- Purpose: Patches a compute job from `VkDispatchIndirectCommand`, including null-job conversion for zero-sized dispatches.
- Important symbols/configuration: `panlib_indirect_dispatch` (`KERNEL(1)`) for `6 <= PAN_ARCH <= 9`; sets job header type to `NULL` or `COMPUTE`, updates workgroup counts via either `COMPUTE_PAYLOAD` (arch 9) or `INVOCATION` packing (others).
- Dependencies: `libcl`, `libcl_vk`, `gen_macros`, `pan_encoder`; Mali job descriptor macros/functions.
- Integration role: Runtime bridge for Vulkan indirect compute dispatch on job-manager era architectures.
- Risks: Product `num_x * num_y * num_z` for no-op check is 32-bit; overflow could misclassify extreme values. Correctness depends on exact job layout offsets.
- Study notes: Confirm why arch 9 uses payload path while 6/7 use invocation path; this reflects hardware descriptor format differences.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/libpan.h`
- Purpose: Architecture multiplexer header selecting generated `libpan_v*.h` bindings.
- Important symbols/configuration: Compile-time `PAN_ARCH` enforcement; includes for 4,5,6,7,9,10,12,13,14; excluded under `__OPENCL_VERSION__`.
- Dependencies: Generated headers from build pipeline.
- Integration role: Central include for C/C++ side to pick the correct per-arch shader/binding interface.
- Risks: Unsupported/missing arch produces hard compile error; new arch enablement requires updating this switch.
- Study notes: Keep this list aligned with `meson.build` architecture loop to avoid build/include skew.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/libpan_dgc.h`
- Purpose: Small utility API for precompiled dispatch grid metadata and barrier flags (likely for draw/dispatch command generation paths).
- Important symbols/configuration: `enum panlib_barrier`; `struct panlib_precomp_grid` with `count[3]` plus `jm` deps or `csf.dynamic_count`; constructors `panlib_3d`, `panlib_3d_with_jm_deps`, `panlib_dynamic_csf`, `panlib_1d`, `panlib_1d_with_jm_deps`.
- Dependencies: `libpan.h` and fixed-width integer/bool types from included headers.
- Integration role: Normalizes how callers describe static vs dynamic grid dispatch and synchronization hints across JM/CSF execution models.
- Risks: Union field interpretation is mode-dependent; using JM fields in CSF contexts (or reverse) is easy to misuse without strict call-site discipline.
- Study notes: Track consumers of `panlib_precomp_grid` to see where `dynamic_count` maps to SR programming and where barrier bits are consumed.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/libpan_shaders.h`
- Purpose: Architecture multiplexer for generated embedded shader artifacts (`libpan_shaders_v*.h`).
- Important symbols/configuration: Requires `PAN_ARCH`; same arch switch set as `libpan.h`; errors on unsupported arch.
- Dependencies: Generated per-arch shader headers from build.
- Integration role: Entry include for accessing compiled libpan shader blobs/interfaces by architecture.
- Risks: Arch list drift from build generation causes include failures or wrong artifacts.
- Study notes: Validate one-to-one mapping with `meson.build` outputs `libpan_shaders_v<ver>.h/.c`.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/meson.build`
- Purpose: Build pipeline for compiling OpenCL libpan kernels into SPIR-V, then generating per-arch bindings and compiled shader C artifacts.
- Important symbols/configuration:  
  - `libpan_shader_files`: `copy.cl`, `query_pool.cl`, `draw_helper.cl`, `indirect_dispatch.cl`.  
  - Arch loop: `['4','5','6','7','9','10','12','13','14']`.  
  - Targets: `libpan_v<ver>.spv` via `prog_mesa_clc`; NIR/bindgen outputs `libpan_v<ver>.cpp/.h` via `prog_vtn_bindgen2`; shader C/H outputs via `prog_panfrost_compile`.  
  - Aggregation: `idep_libpan_per_arch` map.
- Dependencies: `pan_packers`, include paths across Mesa source/build trees, `cl_args`, toolchain binaries.
- Integration role: Produces generated headers/sources consumed by `libpan.h` and `libpan_shaders.h`.
- Risks: Arch list must stay synchronized with header switches. Any include path/tool mismatch breaks all arch outputs. Multi-output custom targets can complicate incremental rebuild diagnostics.
- Study notes: Inspect generated files naming conventions; they define the ABI that runtime code expects.

### FILE: `sources/graphics/mesa/src/panfrost/libpan/query_pool.cl`
- Purpose: GPU-side query pool result copy/clear helpers, split by architecture generation and query type support.
- Important symbols/configuration:  
  - `PAN_ARCH >= 10`: timestamp reduction path with `compute_timestamp_query_result` and kernel `panlib_copy_ts_query_result`; interprets packed metadata (`op`, `sq_mask`) in last report entry.  
  - `6 <= PAN_ARCH < 10`: occlusion path with `write_occlusion_query_result`, `panlib_copy_query_result`, `panlib_clear_query_result`.
- Dependencies: `libcl`, `libcl_vk`, `gen_macros`, `vulkan/panvk_cmd_ts.h`; uses `vk_write_query`, Vulkan query flags/types, atomics/bitmasks.
- Integration role: Finalization/export of query results into client-visible buffers and reset/clear operations for reusable query slots.
- Risks: Availability handling is subtle (`PARTIAL`/`WITH_AVAILABILITY` flags + subqueue masks). Metadata-in-last-report convention must match producer code exactly. Typo `availaible_value` is cosmetic but signals potential API drift risk.
- Study notes: Verify report layout contract (`report_count`, metadata slot) against timestamp write path; correctness depends on that binary convention.

