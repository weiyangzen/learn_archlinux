# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_sample_aos.h

Source group: `group-020983-e8532c7ebdd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_sample_aos.h`
- **Purpose**: Declares the AoS fast-path sampler entrypoint `lp_build_sample_aos(...)`, used by SoA sampler code when format/filter/wrap constraints allow cheaper 8-bit arithmetic sampling.
- **Important symbols/config**:
  - `struct lp_build_sample_context` (opaque here): carries texture/sampler/static+dynamic state and LLVM builders.
  - `lp_build_sample_aos(...)`: consumes coords (`s,t,r`), optional texel offsets, LOD selection (`lod_positive`, `lod_fpart`, `ilevel0/1`), outputs RGBA vectors.
- **Dependencies**: LLVM C API (`LLVMValueRef`) and the sampling context type from gallivm.
- **Integration role**: Called from `lp_bld_sample_soa.c` when `use_aos` heuristic passes; otherwise SoA general path is used.
- **Risks**: Header comment says “SoA” while symbol is AoS; easy to misread when tracing call paths.
- **Study notes**: Pair with `lp_bld_sample_soa_code()` decision logic to understand when AoS is selected.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_sample_soa.c`
- **Purpose**: Core LLVM IR codegen for Gallium texture sampling/image ops in **SoA** form, including filtering, wrapping, mip selection, shadow compare, gather, fetch, sparse residency, image load/store/atomics, and indirect sampler/image switching.
- **Important symbols/config**:
  - Entry points: `lp_build_sample_soa`, `lp_build_sample_soa_code`, `lp_build_size_query_soa`, `lp_build_img_op_soa`.
  - Control bits via `sample_key`: lod control/property, op type (`TEXTURE/FETCH/LODQ/GATHER`), residency, offsets, MS fetch, gather component.
  - Core pipeline helpers:
    - Coord wrapping: `lp_build_sample_wrap_nearest`, `lp_build_sample_wrap_linear`, `lp_build_coord_mirror`.
    - Per-image sampling: `lp_build_sample_image_nearest`, `lp_build_sample_image_linear`.
    - Mipmap/filter orchestration: `lp_build_sample_mipmap`, `_both`, `lp_build_sample_general`.
    - Resource/level queries: `get_first_level`, `get_last_level`, `lp_build_layer_coord`.
    - Fetch path: `lp_build_fetch_texel`.
    - Aniso path: `lp_build_sample_aniso` (Vulkan-style offset formula).
    - Sparse residency: `lp_build_gather_resident`.
  - Function-call vs inline generation: `USE_TEX_FUNC_CALL`, `lp_build_sample_soa_func`, `lp_build_sample_gen_func`.
- **Dependencies**:
  - Heavy use of gallivm builder modules (`lp_bld_*`) and LLVM C API.
  - Gallium/util format + sampler enums (`pipe/p_defines.h`, `util/format/*`, CPU caps, debug/perf flags).
  - Dynamic state callback table (`lp_sampler_dynamic_state`) for width/height/depth/strides/base_ptr/mips/border/etc.
- **Integration role**:
  - Central sampler backend for llvmpipe/softpipe-style JIT shader execution.
  - Bridges static shader key/state + runtime resource descriptors into executable sampling IR.
  - Also provides image ops and indirect texture/image dispatch switch builders.
- **Risks**:
  - Very high branch/feature complexity; easy regressions in wrap/filter/cube/gather corner cases.
  - Multiple “spec nuance” comments indicate known approximation/compat tradeoffs.
  - NaN/overflow handling is intentionally selective in some modes; behavior depends on path.
  - Performance-sensitive heuristics (`use_aos`, per-quad/per-element LOD packing, function-call splitting) may shift codegen quality across CPUs/LLVM versions.
- **Study notes**:
  - Trace top-down: `lp_build_sample_soa` → `lp_build_sample_soa_code` → (`_common` + `_general`/`_fetch_texel`).
  - For correctness work, focus first on wrap/filter combinatorics and cube seamless/corner branches.
  - For perf work, focus on AoS selection, mip/lod vector widths, and generated helper function reuse.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_struct.c`
- **Purpose**: LLVM struct/array/pointer access helpers (GEP + load/store), updated for LLVM opaque-pointer style APIs (`LLVMBuildGEP2`, `LLVMBuildLoad2`).
- **Important symbols/config**:
  - Struct helpers: `lp_build_struct_get_ptr2`, `lp_build_struct_get2`.
  - Array helpers: `lp_build_array_get_ptr2`, `lp_build_array_get2`.
  - Pointer element helpers: `lp_build_pointer_get2`, `_unaligned2`, `lp_build_pointer_set`, `_set_unaligned`.
  - Debug naming via `lp_build_name` (guarded in some paths by `MESA_DEBUG`).
- **Dependencies**: `lp_bld_const.h`, `lp_bld_debug.h`, LLVM C API, util macros.
- **Integration role**: Shared low-level primitive used throughout gallivm codegen to read/write JIT state structs, arrays, and typed memory safely under opaque pointers.
- **Risks**:
  - Type mismatch bugs are subtle (wrong `ptr_type`/`array_type` causes invalid IR or miscompiles).
  - Alignment parameters in unaligned helpers directly affect generated load/store behavior.
- **Study notes**: Validate all callers pass the explicit pointee type they intend; opaque pointers remove implicit type safety.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_struct.h`
- **Purpose**: Declarations/macros for struct/array/pointer helper API in `lp_bld_struct.c`.
- **Important symbols/config**:
  - ABI/layout sanity macros: `LP_CHECK_STRUCT_SIZE`, `LP_CHECK_MEMBER_OFFSET`.
  - Public helper declarations for typed GEP/load/store with opaque-pointer-compatible signatures.
- **Dependencies**: LLVM C API, `struct gallivm_state`.
- **Integration role**: Contract layer used across gallivm modules to centralize typed memory-access IR emission.
- **Risks**:
  - Header doc line says “type conversions” though content is struct/pointer access; minor doc drift.
  - Misuse of layout macros against mismatched target data can assert.
- **Study notes**: Use layout-check macros when mapping C runtime structs into LLVM struct types for JIT interop.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_swizzle.c`
- **Purpose**: Vector swizzle/shuffle/transposition utilities for AoS/SoA data manipulation in LLVM IR.
- **Important symbols/config**:
  - Broadcast/extract: `lp_build_broadcast`, `lp_build_broadcast_scalar`, `lp_build_extract_broadcast`.
  - AoS swizzle paths: `lp_build_swizzle_scalar_aos`, `lp_build_swizzle_aos`, `lp_build_swizzle_aos_n`.
  - SoA swizzle paths: `lp_build_swizzle_soa_channel`, `lp_build_swizzle_soa`, `_inplace`.
  - Layout transforms: `lp_build_transpose_aos`, `_aos_n`.
  - LOD packing helpers reused by sampler: `lp_build_pack_aos_scalars`, `lp_build_unpack_broadcast_aos_scalars`.
  - Dual implementation strategy: LLVM shuffles for constants/wider elems vs bitmask/shift tricks for narrow integer lanes.
- **Dependencies**: LLVM C API + gallivm type/const/logic/pack helpers, endian macros.
- **Integration role**:
  - Fundamental data-lane plumbing for sampler/filter code and other vectorized JIT logic.
  - Critical in converting between per-pixel channel layouts and SIMD-friendly channel vectors.
- **Risks**:
  - Endianness-sensitive shift logic is intricate.
  - `DONTCARE` lanes and partial-vector cases can hide latent undefined-lane bugs.
  - Backend-specific shuffle/codegen quality differences can affect performance.
- **Study notes**: When debugging channel mix-ups, inspect whether caller expects AoS vs SoA semantics before blaming swizzle masks.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_swizzle.h`
- **Purpose**: Public interface for swizzle/broadcast/transpose/pack helpers.
- **Important symbols/config**:
  - `LP_BLD_SWIZZLE_DONTCARE` sentinel.
  - Declarations matching all major implementations in `lp_bld_swizzle.c`.
- **Dependencies**: LLVM C API, Gallium swizzle enums (`u_formats.h`), gallivm forward declarations.
- **Integration role**: Shared API consumed by sampler (`lp_bld_sample_soa.c`) and other vector IR builders.
- **Risks**: Caller must keep `lp_type`/LLVM type consistency; mismatches surface as invalid IR.
- **Study notes**: Good entrypoint header for mapping available lane-manipulation primitives before reading implementation details.

