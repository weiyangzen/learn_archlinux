# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_nir_soa.c

Source group: `group-020981-616c71e40772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_nir_soa.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_nir_soa.c)

**Purpose**
- Core NIR-to-LLVM SOA codegen backend for Gallivm/llvmpipe-style execution.
- Translates NIR ALU/intrinsic/texture/control-flow/call instructions into LLVM IR with per-lane execution masking.
- Handles shader-stage-specific IO paths (VS/GS/TCS/TES/FS/Mesh), memory spaces (UBO/SSBO/shared/global/scratch/task payload), and subgroup-like operations.

**Important symbols and configuration**
- `struct lp_build_nir_soa_context`: central state holder for builders (vector + scalar, typed by bit width), shader interfaces, pointers/resources, exec mask state, SSA map (`ssa_defs`), variable/register maps, and system values.
- Divergence and source handling:
  - `lp_nir_instr_src_divergent`, `get_instr_src_vec`, `assign_ssa_dest`.
  - Stores both uniform and divergent forms of SSA values to support mixed-use consumers.
- Masking/execution model:
  - `mask_vec`, `mask_vec_with_helpers`, `group_op_mask_vec`, `first_active_invocation`.
  - Control-flow helpers: `if_cond`, `else_stmt`, `endif_stmt`, `break_stmt`, `continue_stmt`, plus skip-branch flattening.
- Memory and atomic paths:
  - Generic loaders/storers/atomics: `emit_load_mem`, `emit_store_mem`, `emit_atomic_mem`.
  - Address/pointer utilities: `global_addr_to_ptr(_vec)`, `lp_vec_add_offset_ptr`, `lp_offset_in_range`, `ssbo_base_pointer`.
- Texture/image:
  - Texture sample key synthesis: `lp_build_nir_sample_key`.
  - Intrinsic-to-image-op mapping: `lp_img_op_from_intrinsic`, `lp_packed_img_op_from_intrinsic`.
- Entrypoints:
  - `lp_build_nir_soa_prepasses`: NIR lowering/scalarization/divergence prep.
  - `lp_build_nir_soa_func`: per-function IR build.
  - `lp_build_nir_soa`: prepasses + entrypoint compilation.

**Dependencies and integration role**
- Heavily depends on:
  - LLVM C API for IR construction (`LLVMBuild*`, atomics, intrinsics, debug metadata).
  - NIR IR/types/intrinsics/divergence analysis APIs.
  - Gallivm/lp_build helper layers (`lp_bld_*`) for vector math, masking, texture/image hooks, loop/control-flow helpers.
- Integrates with stage backends via interface vtables:
  - `gs_iface`, `tcs_iface`, `tes_iface`, `fs_iface`, `mesh_iface`, plus `sampler` and `image`.
- Uses platform/compile-time switches:
  - Endianness-sensitive pack/unpack (`UTIL_ARCH_LITTLE_ENDIAN`).
  - LLVM version conditionals (debug declare API, shuffle/atomic op availability).
  - CPU-capability fast path (AVX2 shuffle).

**Risks / complexity hotspots**
- Divergence correctness is fragile: many decisions depend on accurate `lp_nir_instr_src_divergent` classification and per-use extraction timing.
- OOB behavior differs by memory class and path (UBO/SSBO/shared/payload/global), with mixed clamp/zero/no-op semantics; easy regression surface.
- Extensive bit-size casts (1/8/16/32/64) and pointer reinterpretation increase risk of subtle type/poison issues.
- Scalar fallback loops for gathers/scatters/atomics can be expensive and are easy places for mask bugs.
- Control-flow flattening heuristic (`<8 instr`) may affect generated IR shape/perf unpredictably.
- Debug path writes gathered shader source to `gallivm->file_name`; side effects depend on runtime debug setup.

**Study notes**
- Read top-down in this order:
  1. Execution-mask model (`mask_vec*`, branch helpers, `first_active_invocation`).
  2. Memory abstraction (`emit_*_mem`, base pointer helpers).
  3. Intrinsic/tex dispatch (`visit_intrinsic`, `visit_tex`) and stage interface callbacks.
  4. SSA plumbing (`get_src*`, `assign_ssa_dest`) to understand uniform/divergent dual storage.
  5. Entrypoint pipeline (`lp_build_nir_soa_prepasses` -> `lp_build_nir_soa_func`).
- For auditing bugs, start with `visit_intrinsic` cases and trace into the specific `visit_*` handler plus mask/bounds decisions.

