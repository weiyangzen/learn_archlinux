# Research: sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_mem_access_bit_sizes.c

Source group: `group-020705-343b664e209c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir.c`
- **Purpose:** Core AMD-NIR utility/pass implementation file. Sets compiler options and provides shared lowering/vectorization/memory/culling helpers used by both ACO and LLVM paths.
- **Important symbols/config:**
  - `ac_nir_set_options`: central `nir_shader_compiler_options` policy, heavily keyed by `gfx_level`, `use_llvm`, and hardware feature bits (`has_mad32`, dot-product support, etc.).
  - Arg helpers: `ac_nir_load_arg*`, `ac_nir_store_arg`, `ac_nir_unpack_*`.
  - Indirect lowering: `ac_nir_lower_indirect_derefs_early`, `ac_nir_lower_indirect_derefs`.
  - Memory/vectorization policy callbacks: `ac_nir_mem_vectorize_callback`, `ac_nir_scalarize_overfetching_loads_callback`, `ac_nir_store_may_be_subdword`.
  - Bit-size and ALU vectorization policy: `ac_nir_lower_bit_size_callback`, `ac_nir_might_lower_bit_size`, `ac_nir_opt_vectorize_cb`.
  - NGG/workgroup helper: `ac_nir_repack_invocations_in_workgroup`.
- **Dependencies:** `nir_builder`, NIR passes/intrinsics, AMD arg layout (`ac_shader_args`), GPU generation enums, Mesa util macros.
- **Integration role:** Acts as the policy/control plane for many later AMD passes; downstream passes rely on these options and callbacks to pick legal and performant instruction shapes.
- **Risks:** High complexity of per-GFX/per-backend conditionals; mis-set flags can cause performance cliffs or illegal codegen. Memory vectorization rules are subtle (alignment, overfetch, swizzle boundaries, SMEM/VMEM constraints).
- **Study notes:** Read this first when debugging “why did NIR choose this lowering/vector width?”. Track how `use_llvm` flips behavior in bit tests, SMEM vectorization, and special ops.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir.h`
- **Purpose:** Public interface for AMD common NIR passes and helpers.
- **Important symbols/config:**
  - ABI constants for exports (`AC_EXP_PARAM_*`, export flags).
  - Pass option structs: `ac_nir_lower_*_options` for NGG, PS early/late, tex coords, image/tex, intrinsic lowering, etc.
  - Core pass declarations: IO lowering, GS/VS legacy lowering, global/mem/image transformations, optimization callbacks.
- **Dependencies:** Includes AMD hardware-stage, shader-args, and NIR defines headers.
- **Integration role:** Contract surface between AMD backends/drivers and common NIR transformations.
- **Risks:** Option structs are large and stage-specific; wrong field population can silently miscompile. API surface is broad, so call ordering matters but is not encoded here.
- **Study notes:** Use as pass inventory and to map where each transformation is configured.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_assign_io_locations.c`
- **Purpose:** Computes and assigns final driver IO locations (prefix-bitcount based), mainly for FS inputs.
- **Important symbols/config:**
  - `ac_nir_get_io_driver_location`: location calculation using masks (`inputs_read`, `outputs_written`, 16-bit masks, per-primitive grouping, back-color handling, `PARAM_GEN` slot placement).
  - `ac_nir_assign_fs_input_locations`: rewrites intrinsic base for FS input loads.
- **Dependencies:** `shader_info` masks, varying-slot constants, NIR intrinsics pass infra.
- **Integration role:** Bridges semantic locations to hardware/driver location indexing expected by interpolation/param-load generation.
- **Risks:** Ordering constraints are strict for FS inputs (per-vertex then maybe-per-prim then per-prim; back colors last). TODO comments indicate known edge behavior (mesh + back colors, missing per-primitive 16-bit mask support).
- **Study notes:** Critical when diagnosing wrong FS interpolation source or mismatched linkage offsets.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_create_gs_copy_shader.c`
- **Purpose:** Builds legacy GS copy shader NIR that reads GS outputs from ring and exports/streams them.
- **Important symbols/config:**
  - `ac_nir_create_gs_copy_shader`: creates VS-stage “gs_copy” shader, sets wave size to 64, loads GSVS ring, handles stream filtering, emits streamout and exports.
  - Uses `ac_nir_prerast_out` gathered metadata for per-slot/component behavior.
- **Dependencies:** `nir_builder`, `nir_xfb_info`, helper exports/streamout/clamp functions.
- **Integration role:** Required in legacy GS pipeline to transfer GS-produced data to fixed export path.
- **Risks:** Stream/component packing correctness is essential; wrong `base`/offset calculation corrupts varying exports. Conditional stream logic depends on runtime streamout config.
- **Study notes:** Pair with `ac_nir_lower_legacy_gs.c` to follow producer/consumer of ring layout.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_cull.c`
- **Purpose:** Implements primitive culling logic (triangle/line) in NIR, including face cull, frustum cull, and small-primitive rejection.
- **Important symbols/config:**
  - `ac_nir_cull_primitive` dispatches to triangle/line paths.
  - Triangle path: `analyze_position_w`, `cull_face_triangle`, `cull_frustrum`, `cull_small_primitive_triangle`, optional point-triangle intersection refinement.
  - Line path: diamond-rule-inspired culling via 45° rotation (`rotate_45degrees`), small-line precision tests.
- **Dependencies:** AMD cull state intrinsics (`nir_load_cull_*_amd`), fp math controls, subgroup-safe control flow.
- **Integration role:** Front-end geometry reduction before raster/export in NGG/VS/GS flows.
- **Risks:** Precision-sensitive math and NaN/inf handling; conservative vs aggressive cull balance can cause visual bugs if thresholds/wrapping are off.
- **Study notes:** Good file for understanding AMD’s software-side conservative raster rejection heuristics.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_fixup_smem_loads_null_prt.c`
- **Purpose:** Workaround pass for SMEM loads on NULL sparse residency pages by masking a VA-space control bit.
- **Important symbols/config:**
  - `ac_nir_fixup_smem_loads_null_prt`.
  - Rewrites `nir_intrinsic_load_global_amd` and `nir_intrinsic_load_ssbo` when `ACCESS_SMEM_AMD` is set.
  - `control_bit` governs high/low VA half masking.
- **Dependencies:** NIR intrinsic rewriting, AMD SMEM access flag semantics.
- **Integration role:** Safety/stability workaround for hardware generations where SMEM on NULL PRT can fail/hang.
- **Risks:** Assumes allocator/driver VA split scheme is in effect; wrong bit index or address packing assumptions can misaddress buffers.
- **Study notes:** Hardware workaround pass; keep tied to driver memory-management policy.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_helpers.h`
- **Purpose:** Shared helper macros, structs, and function declarations for preraster outputs, culling, streamout, NGG operations, and utility transforms.
- **Important symbols/config:**
  - Macros `AC_NIR_STORE_IO`, `AC_NIR_LOAD_IO` for 16-bit/high-half-aware IO access shaping.
  - Data carriers: `ac_nir_prerast_per_output_info`, `ac_nir_prerast_out`, `ac_nir_wg_repack_result`.
  - Broad helper API for exports, streamout, LDS/shared GS/xfb storage, repacking, query helpers.
- **Dependencies:** `ac_nir.h`, NIR types, varying-slot constants.
- **Integration role:** Common vocabulary and utility contract used across many AMD NIR source files.
- **Risks:** Macro-based IO helpers can obscure control flow and rely on caller-local names (`store_write_mask`, etc.); misuse can produce subtle packing/offset bugs.
- **Study notes:** Reference while reading lowering files; many transformations rely on these shared containers.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_esgs_io_to_mem.c`
- **Purpose:** Lowers ES↔GS cross-stage IO intrinsics into actual memory accesses (VRAM on GFX6-8, LDS on GFX9+).
- **Important symbols/config:**
  - `ac_nir_lower_es_outputs_to_mem`, `ac_nir_lower_gs_inputs_to_mem`.
  - `lower_es_output_store`: maps ES stores to ring/shared writes, drops layer/viewport ES writes, prunes unused outputs.
  - GS vertex-offset decoding functions differ by generation (`gfx6`, `gfx9`, `gfx12` packing layouts).
  - Split load/store helpers handle non-dword-aligned/partial component transfers.
- **Dependencies:** IO mapping callback, shader-info masks, AMD ring intrinsics.
- **Integration role:** Core stage-linking pass for geometry pipelines.
- **Risks:** Generation-specific vertex offset packing is fragile; wrong decode breaks GS input fetches. Adjacency fix path adds additional conditional complexity.
- **Study notes:** Key file for debugging ES/GS linkage corruption and per-vertex input addressing.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_global_access.c`
- **Purpose:** Converts generic global load/store/atomic intrinsics to AMD-specific forms with split base+offset and improved flags.
- **Important symbols/config:**
  - `ac_nir_lower_global_access`.
  - `try_extract_additions` hoists constant and u2u64 offset components from address expressions.
  - `is_nuw` infers/marks no-unsigned-wrap via range analysis.
- **Dependencies:** NIR scalar/range analysis (`nir_unsigned_upper_bound`), hash table for bounds memoization.
- **Integration role:** Canonicalizes global memory ops for backend-friendly encoding and scheduling.
- **Risks:** Address expression rewriting must preserve overflow semantics; NUW inference mistakes can miscompile.
- **Study notes:** Useful for understanding how pointer arithmetic is normalized before backend lowering.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_image_opcodes_cdna.c`
- **Purpose:** CDNA-specific lowering of selected image/texture ops to typed buffer operations using a custom descriptor format.
- **Important symbols/config:**
  - `ac_nir_lower_image_opcodes`.
  - `lower_image_coords`: computes linear element index with optional OOB-to-`UINT_MAX`.
  - `emulated_image_load/store`, `emulated_tex_level_zero` emulate image/tex behavior (nearest/linear, level 0 only, clamp-to-edge assumptions).
  - Explicit abort on unexpected image/texture ops to avoid silent hangs.
- **Dependencies:** NIR image/tex intrinsics, descriptor extraction, sampler state bit decoding.
- **Integration role:** Compatibility path for specific frontends/workloads (VAAPI/OpenMAX) on some CDNA chips.
- **Risks:** Narrow assumption set (limited op/state coverage). Unexpected ops terminate process intentionally.
- **Study notes:** This is an emulation path, not general-purpose lowering; constraints are documented in-file and must match descriptor producer.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_image_tex.c`
- **Purpose:** Lowers buffer-dimension image/tex loads to formatted `load_buffer_amd` with descriptor fetches.
- **Important symbols/config:**
  - `replace_with_formatted_load_buffer_amd`: central conversion handling sparse, 64-bit packing/unpacking, used-component masking, backend flags.
  - `lower_tex`: handles `txf` on buffer samplers.
  - `lower_image`: handles buffer image load variants (deref/bindless/heap, sparse/non-sparse).
- **Dependencies:** NIR tex builder ops (`descriptor_amd`, `sampler_descriptor_amd`), access qualifiers, type conversions.
- **Integration role:** Unifies buffer image/texture paths into backend-preferred formatted-buffer operations.
- **Risks:** 64-bit and sparse result reshaping is intricate; component-mask mistakes can break data lane placement or sparse flag semantics.
- **Study notes:** Compare with CDNA file: this one is general buffer-image/tex lowering, not full image emulation.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_intrinsics_to_args.c`
- **Purpose:** Replaces many system-value intrinsics with loads from AMD shader argument ABI, including stage/generation-specific decoding.
- **Important symbols/config:**
  - `ac_nir_lower_intrinsics_to_args`.
  - `load_subgroup_id_lowered`, `preload_arg`, and large `lower_intrinsic_to_arg` switch for CS/VS/TCS/TES/GS/FS/MS sysvals.
  - Handles packed IDs, wave/workgroup decoding, tess args, barycentrics, streamout/ring offsets, overwrite intrinsics.
- **Dependencies:** `ac_shader_args` layout contract, hw-stage options (`ac_nir_lower_intrinsics_to_args_options`), NIR builder.
- **Integration role:** Major ABI binding pass from abstract intrinsics to concrete SGPR/VGPR/TTMP argument sources.
- **Risks:** Extremely high branching by stage+gfx+backend; wrong bitfield extraction or upper-bound metadata can cause functional bugs and missed optimizations.
- **Study notes:** Primary file for debugging sysval mismatches and argument ABI regressions.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_legacy_gs.c`
- **Purpose:** Lowers legacy GS control intrinsics into explicit ring writes/sendmsg operations; prepares data for GS copy shader generation.
- **Important symbols/config:**
  - `ac_nir_lower_legacy_gs`.
  - Replaces `store_output`, `emit_vertex_with_counter`, `end_primitive_with_counter`, `set_vertex_and_primitive_count`.
  - Tracks per-stream component counts and emits GS done/query/barrier sequence.
- **Dependencies:** prerast output helpers, GS ring intrinsics, query helper, sendmsg encoding constants.
- **Integration role:** Core legacy GS executable lowering step; pairs with generated copy shader.
- **Risks:** Ordering constraints are strict (stores before emit/cut, final barrier before done message). Stream/component accounting errors break exports/streamout.
- **Study notes:** Follow with `ac_nir_create_gs_copy_shader.c` for complete legacy GS pipeline flow.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_legacy_vs.c`
- **Purpose:** Legacy VS export lowering: gathers output stores, optional primitive ID export insertion, streamout emission, position/param export emission.
- **Important symbols/config:**
  - `ac_nir_lower_legacy_vs`.
  - `gather_outputs` removes `store_output` intrinsics after collecting data into `ac_nir_prerast_out`.
  - Export path uses `ac_nir_export_position` and `ac_nir_export_parameters`.
- **Dependencies:** prerast output helpers, streamout helper, shader-info output masks.
- **Integration role:** Converts VS NIR outputs to hardware export sequence for legacy path.
- **Risks:** Assumes prior lowering conditions (IO vars to temps, no indirects, lowered 64-bit outputs). Violating assumptions can break gather logic.
- **Study notes:** Compact file; good entry point for understanding legacy VS export orchestration.

## `sources/graphics/mesa/src/amd/common/nir/ac_nir_lower_mem_access_bit_sizes.c`
- **Purpose:** Sets/repairs memory access modes and lowers memory access bit-sizes/alignment policies, including old-GFX SMEM safety fixes.
- **Important symbols/config:**
  - `ac_nir_flag_smem_for_loads`: marks uniform reorderable loads with `ACCESS_SMEM_AMD` and optional speculate.
  - `ac_nir_fixup_mem_access_gfx6`: GFX6/7 SMEM NULL/OOB mitigations (`fixup_smem_null_descriptor_gfx6`, `fixup_smem_robust_oob_gfx6`).
  - `ac_nir_lower_mem_access_bit_sizes` with `lower_mem_access_cb`: central per-intrinsic size/align/vectorization policy.
- **Dependencies:** NIR divergence and range analysis, access qualifiers, AMD shader args for dummy descriptor base.
- **Integration role:** Safety + performance tuning pass for memory ops across UBO/SSBO/global/shared/scratch domains.
- **Risks:** Policy tradeoffs between overfetch/splitting/speculation are architecture- and backend-sensitive. GFX6/7 workarounds depend on descriptor/padding assumptions.
- **Study notes:** Critical when investigating memory op legalization, unexpected scalarization/vectorization, or legacy GFX fault avoidance behavior.

