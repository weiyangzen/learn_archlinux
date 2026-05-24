# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_sample_aos.c

Source group: `group-020982-fb29f79cf826`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_pack.c`
- **Purpose**: LLVM IR helpers for vector bit-width conversion and lane rearrangement (unpack/pack/interleave/extract/concat/resize/pad) used by Gallivm codegen.
- **Important symbols/config**
  - Shuffle builders: `lp_build_const_unpack_shuffle*`, `lp_build_const_pack_shuffle`.
  - Core transforms: `lp_build_unpack2`, `lp_build_unpack2_native`, `lp_build_pack2`, `lp_build_pack2_native`, `lp_build_resize`.
  - Vector helpers: `lp_build_extract_range`, `lp_build_concat`, `lp_build_concat_n`, `lp_build_pad_vector`.
  - CPU/ISA branches: SSE2/SSE4.1/AVX/AVX2/Altivec/AVX512 and endianness-dependent behavior.
- **Dependencies**: LLVM C API + Gallivm helpers (`lp_bld_type/const/intr/arit/swizzle`) + CPU capability detection.
- **Integration role**: Foundational utility layer reused by sampling, quad ops, and arithmetic pipelines to bridge logical types and hardware-friendly packed representations.
- **Risks**
  - Correctness depends heavily on `lp_type` invariants (`width/length/sign/floating`) and strict asserts.
  - Native pack/unpack ordering intentionally differs in AVX2 paths; callers must pair native unpack with native pack.
  - Saturation behavior is not uniform (`lp_build_packs2` has explicit FIXME for lower bound handling).
- **Study notes**
  - Understand distinction: semantic order (`lp_build_pack2/unpack2`) vs ISA-friendly order (`*_native`).
  - AVX workaround comments document LLVM codegen pathologies; useful for performance debugging.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_pack.h`
- **Purpose**: Public interface for pack/unpack/interleave/resize utilities.
- **Important symbols/config**: Declares all conversion and vector-structure helpers (`lp_build_pack*`, `lp_build_unpack*`, `lp_build_resize`, `lp_build_concat*`, `lp_build_pad_vector`).
- **Dependencies**: `llvm-c/Core.h`, forward declarations for `gallivm_state` and `lp_type`.
- **Integration role**: Contract boundary used by multiple Gallivm modules to avoid duplicating vector-lowering logic.
- **Risks**: API exposes many invariant-sensitive operations; misuse can silently produce wrong lane ordering if caller assumptions are off.
- **Study notes**: Pair header with `.c` comments for ordering guarantees and saturation assumptions.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_passmgr.c`
- **Purpose**: Creates/runs/disposes LLVM optimization pass pipelines for generated modules, handling old and new LLVM pass manager APIs.
- **Important symbols/config**
  - `USE_NEW_PASS` (`LLVM_VERSION_MAJOR >= 15`) gates implementation style.
  - Runtime flags: `gallivm_perf` (`GALLIVM_PERF_NO_OPT`) and `gallivm_debug` (`GALLIVM_DEBUG_PERF`).
  - Pass strings for new PM; explicit pass additions for legacy PM (SROA, CSE, CFG simplify, mem2reg, etc.).
- **Dependencies**: LLVM transform C APIs, Mesa debug/time utilities, Gallivm debug flags.
- **Integration role**: Final IR optimization stage before machine code emission; directly affects compile time and generated code quality.
- **Risks**
  - Pass pipeline divergence across LLVM versions may cause behavior/perf drift.
  - Historical LICM compile-time explosion is documented; changing pass order may regress shader compile latency badly.
  - New PM path currently runs passes in two separate invocations; potential missed optimization opportunities.
- **Study notes**: Compare old/new pipelines when investigating regressions; check `GALLIVM_DEBUG_DUMP_BC` coupling note before edits.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_passmgr.h`
- **Purpose**: API for pass manager lifecycle (`create/run/dispose`).
- **Important symbols/config**: `struct lp_passmgr` is opaque; `lp_passmgr_create` may return `mgr == NULL` on modern PM path while still succeeding.
- **Dependencies**: `llvm-c/ExecutionEngine.h`.
- **Integration role**: Stable interface shielding callers from LLVM pass manager API split.
- **Risks**: Callers must treat boolean success as authoritative, not non-NULL manager pointer.
- **Study notes**: Keep NULL-tolerant handling in call sites.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_printf.c`
- **Purpose**: Builds LLVM IR calls for runtime debug printing (`debug_printf`) and typed value formatting.
- **Important symbols/config**
  - Hook setup: `lp_init_printf_hook`, `lp_build_printf_hook_type`.
  - Generic formatter: `lp_build_printf(fmt, ...)` with internal `%` argument counting.
  - Value dumper: `lp_build_print_value` handles scalar/vector ints/floats/pointers.
- **Dependencies**: LLVM C API + Gallivm const/type helpers; C format macros (`PRId64`).
- **Integration role**: Debug instrumentation utility for generated JIT code paths.
- **Risks**
  - Format parser is intentionally simple; exotic format strings may be unsupported.
  - Fixed `params[50]` bound in `lp_build_printf`.
  - Vector formatting and integer extension rules are manual; mismatch risk if new types are introduced.
- **Study notes**: `lp_build_print_value` is useful for temporary diagnostics without writing per-type code.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_printf.h`
- **Purpose**: Public debug print API for Gallivm IR builders.
- **Important symbols/config**: `lp_init_printf_hook`, `lp_build_printf`, `lp_build_print_value`.
- **Dependencies**: `llvm-c/Core.h`.
- **Integration role**: Lightweight debug surface shared across Gallivm modules.
- **Risks**: Varargs `lp_build_printf` relies on correct caller-provided `LLVMValueRef` count/types.
- **Study notes**: Prefer `lp_build_print_value` for safer ad-hoc introspection.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_quad.c`
- **Purpose**: Quad-lane derivative and layout transforms for fragment-style SIMD quads.
- **Important symbols/config**
  - Derivatives: `lp_build_ddx`, `lp_build_ddy`.
  - Packed derivative helpers: `lp_build_packed_ddx_ddy_onecoord`, `lp_build_packed_ddx_ddy_twocoord`.
  - Layout transform: `lp_bld_quad_twiddle` (quad format ↔ row-oriented arrangement).
- **Dependencies**: Swizzle/arithmetic helpers and pack interleave utilities.
- **Integration role**: Supplies gradient primitives used by texture LOD computation and quad-based sampling logic.
- **Risks**
  - Assumes lane layout in groups of 4 (`top-left/top-right/bottom-left/bottom-right`); invalid input packing breaks derivatives.
  - Uses bitcasts/interleaves; type-width assumptions must hold exactly.
- **Study notes**: Verify lane diagrams first when debugging LOD or derivative anomalies.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_quad.h`
- **Purpose**: Declarations/constants for quad operations and derivatives.
- **Important symbols/config**
  - `enum lp_bld_quad` lane indices.
  - Public APIs for `ddx`, `ddy`, packed derivative builders, and `lp_bld_quad_twiddle`.
- **Dependencies**: LLVM C API + forward declarations.
- **Integration role**: Shared quad semantic contract across sampling and shading helpers.
- **Risks**: Implicit requirement that vectors contain whole quads (length multiple of 4).
- **Study notes**: Header comments are the canonical lane topology reference.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_sample.c`
- **Purpose**: Core shared texture-sampling codegen utilities: static state derivation, LOD/rho computation (including anisotropic path), mip level selection, coordinate transforms (including cube), offsets/strides, sparse-tile offseting, and reduction filters.
- **Important symbols/config**
  - State derivation: `lp_sampler_static_texture_state*`, `lp_sampler_static_sampler_state`.
  - LOD/rho: `lp_build_rho`, `lp_build_rho_aniso`, `lp_build_lod_selector`, `lp_apply_ellipse_transform`.
  - Mip helpers: `lp_build_nearest_mip_level`, `lp_build_linear_mip_levels`, `lp_build_mipmap_level_sizes`.
  - Addressing: `lp_build_get_mipmap_level`, `lp_build_get_mip_offsets`, `lp_build_sample_offset`, `lp_build_tiled_sample_offset`.
  - Cube mapping: `lp_build_cube_lookup`, `lp_build_cube_new_coords`.
  - Filtering reductions: `lp_build_reduce_filter`, `_2d`, `_3d`.
  - Tunables/flags: `BRILINEAR_FACTOR`, `GALLIVM_PERF_NO_LOD_ELLIPSE`, `no_rho_approx`, `no_brilinear`, anisotropy settings.
- **Dependencies**: Pipe enums/state structs, format/math/cpu utilities, and many Gallivm vector/math/controlflow helpers.
- **Integration role**: Central sampling math/logic layer consumed by concrete sampling backends (AoS/SoA/image ops), bridging pipeline state + dynamic resource callbacks to LLVM IR.
- **Risks**
  - Very branchy SIMD-shuffle-heavy code; easy to introduce lane-shape bugs (quad vs per-element vs scalar LOD modes).
  - Numerical edge handling is complex (epsilon checks, NaN/Inf masking, squared-rho paths, optional ellipse transform).
  - ISA-specific performance workarounds (e.g., variable shifts on pre-AVX2 x86) can regress silently with LLVM/CPU changes.
- **Study notes**
  - Track three axes when reading: coordinate dimensionality, LOD granularity (`1`, `length/4`, `length`), and filter mode.
  - Start from `lp_build_lod_selector` and `lp_build_mipmap_level_sizes`; they orchestrate most downstream decisions.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_sample.h`
- **Purpose**: Main API/types for Gallivm texture/image sampling codegen.
- **Important symbols/config**
  - Key structs: `lp_static_texture_state`, `lp_static_sampler_state`, `lp_sampler_dynamic_state`, `lp_build_sample_context`.
  - Operation descriptors: `lp_sampler_params`, `lp_img_params`, `lp_sampler_size_query_params`.
  - Bitfield keys/flags for sample op variants (`LP_SAMPLER_*`, image op constants).
  - Inline helpers: `texture_dims`, `has_layer_coord`, wrap-mode classification, swizzle application.
- **Dependencies**: Gallium `pipe_*`, format defs, Gallivm type/swizzle headers, LLVM types.
- **Integration role**: Defines the full contract between front-end state, backend resource callbacks, and sampling code builders.
- **Risks**
  - Many packed bitfields and flag masks; mismatch between key encoding and decoder logic can cause wrong shader specialization.
  - Callback API surface is large; missing/incorrect driver callback wiring breaks codegen correctness.
- **Study notes**: Treat this as the schema for all sampling-related code; map every runtime callback usage back here.

---

### `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_sample_aos.c`
- **Purpose**: AoS-path texture sampling implementation for common packed formats (notably RGBA8 variants), including wrapping, fetch, filtering, and mip blending.
- **Important symbols/config**
  - Wrap helpers: `lp_build_sample_wrap_nearest_int`, `lp_build_sample_wrap_linear_int`, NPOT helper `lp_build_coord_repeat_npot_linear_int`.
  - Image sampling: `lp_build_sample_image_nearest`, `lp_build_sample_image_linear`, `lp_build_sample_fetch_image_*`.
  - Mip orchestration: `lp_build_sample_mipmap`.
  - Top-level entry: `lp_build_sample_aos`.
- **Dependencies**: Format decode/fetch helpers, gather, swizzle/pack/flow/quad helpers, shared sampling utilities from `lp_bld_sample.c`.
- **Integration role**: Concrete execution path selected for AoS-friendly formats; converts fetched packed texels to SoA outputs expected by later shader stages.
- **Risks**
  - Limited wrap-mode support (asserts on unsupported modes) in this path.
  - Heavy dependence on precise fixed-point (8-bit frac) math and lane shuffles for linear filtering.
  - Mip lerp path mixes scalar/quad/per-lane lod cases; incorrect broadcast/shuffle can corrupt interpolation.
- **Study notes**
  - Follow flow in order: coord scaling/rounding → wrap+offsets → fetch neighbors → reduce filter → convert/swizzle output.
  - RGBA8 fast-path bypasses generic fetch swizzle and swizzles later; important for performance and correctness audits.

