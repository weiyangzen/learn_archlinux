# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format_aos_array.c

Source group: `group-020978-c33a15ccec14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_flow.h`
- **Purpose:** Declares LLVM IR control-flow construction helpers used by Gallivm JIT codegen (skip blocks, masks, loops, if/else, entry-block allocas).
- **Important symbols/config:** `lp_build_skip_context`, `lp_build_mask_context`, `lp_build_loop_state`, `lp_build_for_loop_state`, `lp_build_if_state`; APIs like `lp_build_if/else/endif`, `lp_build_loop_begin/end`, `lp_build_alloca`.
- **Dependencies:** LLVM C API types (`LLVMValueRef`, `LLVMBasicBlockRef`, `LLVMBuilderRef`) and `gallivm_state`/`lp_type`.
- **Integration role:** Foundational utility layer reused by format fetch/store builders and other JIT paths to avoid duplicating low-level block/phi/branch patterns.
- **Risks:** Begin/end API pairs are stateful and easy to misuse; wrong pairing or missing end calls can create malformed IR; mask/loop counter forcing APIs can hide control-flow bugs.
- **Study notes:** Read callsites in `lp_bld_format_soa.c` and `lp_bld_format_s3tc.c` to understand canonical usage patterns.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format.c`
- **Purpose:** Builds LLVM type metadata for the runtime format block cache struct used in compressed texture decode paths.
- **Important symbols/config:** `lp_build_format_cache_elem_type`, `lp_build_format_cache_member_type`, `lp_build_format_cache_type`; uses `LP_BUILD_FORMAT_CACHE_SIZE` and debug-conditional members.
- **Dependencies:** `gallivm->context`, `enum cache_member`, LLVM array/struct type constructors.
- **Integration role:** Keeps generated GEP/load/store typing consistent with `struct lp_build_format_cache` layout from the header.
- **Risks:** Any mismatch between C struct layout and generated LLVM struct/member ordering breaks cached decode behavior; debug macro changes alter ABI shape.
- **Study notes:** Validate with `lp_bld_format_s3tc.c` cache loads/stores (`lookup_cache_member`, `s3tc_store_cached_block`).

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format.h`
- **Purpose:** Main public interface for Gallivm pixel format fetch/pack/convert helpers (AoS, SoA, compressed, special-float, sRGB).
- **Important symbols/config:** `struct lp_build_format_cache` with `alignas(16)` data array; `LP_BUILD_FORMAT_CACHE_SIZE` (128); `enum cache_member`; large API surface for fetch/store/swizzle/float/sRGB conversion.
- **Dependencies:** `lp_bld_init.h`, `util/macros.h`, forward-declared format/type/build contexts.
- **Integration role:** Contract layer tying multiple implementation units (`*_aos.c`, `*_soa.c`, `*_s3tc.c`, `*_float.c`, `*_srgb.c`) together.
- **Risks:** Conditional fields under `LP_BUILD_FORMAT_CACHE_DEBUG` must match all translation units; incorrect alignment/size assumptions affect SIMD and cache decoding correctness.
- **Study notes:** Use this header as the map of where each format path is implemented.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format_aos.c`
- **Purpose:** Implements AoS-side pixel swizzle, unpack/pack, and main `lp_build_fetch_rgba_aos` dispatch across many format/layout cases.
- **Important symbols/config:** `lp_build_format_swizzle_aos`, `format_matches_type`, `scale_bits_up`, `lp_build_unpack_arith_rgba_aos`, `lp_build_pack_rgba_aos`, `lp_build_fetch_rgba_aos`.
- **Dependencies:** Heavy use of util format descriptors/unpack tables and Gallivm helpers (`gather`, `conv`, `swizzle`, `pack`, `flow`, intrinsics).
- **Integration role:** Central fetch path used by higher-level texture sampling code; delegates compressed/subsampled/array formats to specialized modules and performs fallback calls into util C fetch functions.
- **Risks:** Large decision tree has performance cliffs (scalar fallbacks, per-pixel C calls); many assumptions/asserts on format properties and bit widths; vector-width-dependent behavior can regress silently.
- **Study notes:** Build a branch matrix of fetch paths (trivial match, unorm8 bitpath, generic arithmetic, compressed/subsampled, util fallbacks) for debugging.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format_aos_array.c`
- **Purpose:** Fast AoS fetch path for array-like formats where channels share type/layout, minimizing per-channel unpack logic.
- **Important symbols/config:** `lp_build_fetch_rgba_aos_array`; handles fp64 truncation, vector padding, type conversion, swizzle, and pure-integer reinterpret behavior.
- **Dependencies:** `lp_type_from_format_desc`, vector load/bitcast ops, `lp_build_conv`, `lp_build_format_swizzle_aos`.
- **Integration role:** Called from `lp_build_fetch_rgba_aos` when `format_desc->is_array` and RGB colorspace conditions hold.
- **Risks:** Relies on element alignment guarantees that are noted as uncertain; pure-integer “fake float” bitcast mode is subtle and caller-dependent.
- **Study notes:** Compare outputs vs generic AoS path for pure-integer and fp64 formats.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format_float.c`
- **Purpose:** Implements conversion between IEEE float32 and compact float-like packed formats (R11G11B10, shared-exp RGB9E5, generic smallfloat forms).
- **Important symbols/config:** `lp_build_float_to_smallfloat`, `lp_build_smallfloat_to_float`, `lp_build_float_to_r11g11b10`, `lp_build_r11g11b10_to_float`, `lp_build_rgb9e5_to_float`.
- **Dependencies:** Bit arithmetic/logical builder helpers, float/int vector typing, LLVM bitcasts/shifts/selects.
- **Integration role:** Used by SoA fetch/store code for special float formats that cannot use normal normalized integer unpack rules.
- **Risks:** Numerical edge behavior (NaN/Inf/denorm/sign handling) is complex and partly approximation-oriented; rounding is truncation-oriented, not fully IEEE-round-to-nearest.
- **Study notes:** Edge-case tests should cover denormals, negative zero, saturation, NaN propagation, signed/unsigned variant semantics.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format_s3tc.c`
- **Purpose:** JIT decode logic for S3TC/DXT and RGTC/LATC compressed formats, including optional decoded-block cache machinery.
- **Important symbols/config:** Gather helpers (`lp_build_gather_s3tc`, `lp_build_gather_rgtc`), decode kernels (`s3tc_dxt1/3/5_*`, `rgtc*`, `latc*`), cache helpers (`compressed_fetch_cached`, `update_cached_block`, `s3tc_store_cached_block`).
- **Dependencies:** Util format + CPU capability detection, many Gallivm vector helper modules, `lp_bld_flow` for conditional cache update code.
- **Integration role:** Backend for compressed fetch invoked from AoS/SoA paths; returns decompressed RGBA8-style vectors for later conversion/swizzle.
- **Risks:** ISA-conditional code paths (SSE2/SSSE3/AVX2) and variable-shift emulation are fragile/perf-sensitive; direct-mapped cache can thrash; generated helper functions increase JIT complexity.
- **Study notes:** Review separately as two subsystems: decode math and cache lifecycle/hashing/tag checks.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format_soa.c`
- **Purpose:** SoA-side unpack/fetch/store pipeline for many format classes, including optimized gather/shuffle paths and fallback orchestration.
- **Important symbols/config:** `lp_build_unpack_rgba_soa`, `lp_build_fetch_rgba_soa`, `lp_build_store_rgba_soa`, `lp_build_extract_soa_chan`, `lp_build_insert_soa_chan`, `lp_build_pack_rgba_soa`.
- **Dependencies:** Util format metadata, gather/transpose/conv/swizzle helpers, flow helpers for per-lane conditional stores.
- **Integration role:** Primary vectorized interface for sampler/texture code that wants channel-separated vectors; bridges to AoS for compressed/unusual paths.
- **Risks:** Very branchy path selection with many format/property predicates; endian-sensitive bit extraction/insertion; fallback AoS-per-pixel path can be very slow; store loop emits per-lane control flow.
- **Study notes:** Trace fetch/store symmetry per format family (plain <=32b, wide packed, special float, ZS64, compressed fallback).

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_format_srgb.c`
- **Purpose:** Approximate sRGB<->linear conversion builders and packing of linear float SoA into packed sRGB integer layouts.
- **Important symbols/config:** `lp_build_srgb_to_linear`, internal `lp_build_linear_to_srgb`, `lp_build_float_to_srgb_packed`; polynomial/rational approximation constants and thresholds.
- **Dependencies:** Arithmetic/logic builder helpers, format channel metadata (`swizzle`, per-channel bit widths).
- **Integration role:** Used by format unpack/pack paths when colorspace is sRGB, keeping conversions inside generated LLVM IR.
- **Risks:** Approximation constants are empirical; behavior differs based on `fast_rsqrt` availability; accuracy/compliance margins are tight around low-intensity and round-trip constraints.
- **Study notes:** Validate with round-trip tests (`srgb -> linear -> srgb`) and channel bit-depth variants, especially non-8-bit channels.

