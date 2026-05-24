# Research: sources/multimedia/ffmpeg/libavcodec/mips/compute_antialias_float.h

Source group: `group-023438-198f6bf56744`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/Makefile`
- **Purpose:** Build map for MIPS-specific `libavcodec` objects, split by feature macros and ISA buckets (`MIPSFPU`, `MIPSDSP`, `MSA`, `MMI`).
- **Important symbols/config:** `OBJS-*`, `MIPSFPU-OBJS-*`, `MIPSDSP-OBJS-*`, `MSA-OBJS-*`, `MMI-OBJS-*`; `ARCH_HEADERS` exports MIPS-only headers.
- **Dependencies:** FFmpeg `CONFIG_*` codec/DSP toggles and toolchain ISA capability flags.
- **Integration role:** Decides which optimized units are compiled and linked for each enabled codec/path.
- **Risks/study notes:** Overlapping registrations across ISA variants mean runtime init order matters; maintenance risk if `CONFIG_*` coverage drifts from init functions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/ac3dsp_mips.c`
- **Purpose:** MIPS inline-asm accelerations for AC-3 DSP helpers.
- **Important symbols/config:** `ac3_bit_alloc_calc_bap_mips`, `ac3_update_bap_counts_mips`, `float_to_fixed24_mips`, `ac3_downmix_mips` (implemented but not registered), `ff_ac3dsp_init_mips`.
- **Dependencies:** `ac3dsp.h`, `ac3.h`, `ac3tab.h`, global AC-3 tables (`ff_ac3_bin_to_band_tab`, `ff_ac3_band_start_tab`), MIPS asm macros.
- **Integration role:** Function-pointer hookup in `AC3DSPContext` under `HAVE_INLINE_ASM` + ISA guards.
- **Risks/study notes:** Multiple loops assume specific lengths/alignment (e.g., `float_to_fixed24` steps by 8); `downmix` disabled in init suggests known correctness/compat/perf concern.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/acelp_filters_mips.c`
- **Purpose:** MIPS asm versions of ACELP interpolation and order-2 transfer filter.
- **Important symbols/config:** `ff_acelp_interpolatef_mips`, `ff_acelp_apply_order_2_transfer_function_mips`, `ff_acelp_filter_init_mips`.
- **Dependencies:** `acelp_filters.h`, MIPS asmdefs, FPU + non-R6 guard.
- **Integration role:** Populates `ACELPFContext` callbacks for ACELP-based decoders/encoders.
- **Risks/study notes:** Heavily unrolled asm may assume coefficient/layout invariants; verify edge cases for short `n` and non-multiple-of-unroll lengths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/acelp_vectors_mips.c`
- **Purpose:** Optimized weighted vector sum for ACELP vector operations.
- **Important symbols/config:** `ff_weighted_vector_sumf_mips`, `ff_acelp_vectors_init_mips`.
- **Dependencies:** `acelp_vectors.h`, inline asm + non-R6 gating.
- **Integration role:** Registers `weighted_vector_sumf` in `ACELPVContext`.
- **Risks/study notes:** Loop is 2x unrolled but termination is pointer-equality (`in_a == a_end`), so caller must provide consistent `length`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/amrwbdec_mips.c`
- **Purpose:** AMR-WB half-band FIR filter acceleration.
- **Important symbols/config:** `ff_hb_fir_filter_mips`; uses `HB_FIR_SIZE`, `AMRWB_SFR_SIZE_16k`.
- **Dependencies:** `amrwbdata.h`, `amrwbdec_mips.h`, inline asm/FPU/non-R6 guards.
- **Integration role:** Replaces `hb_fir_filter` via macro in header when enabled.
- **Risks/study notes:** Inner FIR is fully unrolled to fixed tap count; correctness depends on `HB_FIR_SIZE` staying matched to unroll.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/amrwbdec_mips.h`
- **Purpose:** Conditional declaration and macro remap for MIPS AMR-WB FIR.
- **Important symbols/config:** `ff_hb_fir_filter_mips`, `#define hb_fir_filter ff_hb_fir_filter_mips`.
- **Dependencies:** `config.h` feature macros (`HAVE_MIPSFPU`, `HAVE_INLINE_ASM`, non-R6).
- **Integration role:** Compile-time dispatch into MIPS implementation.
- **Risks/study notes:** Macro substitution is broad; include order can affect which implementation name is seen.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/blockdsp_init_mips.c`
- **Purpose:** Runtime CPU-based dispatch for block clear/fill primitives.
- **Important symbols/config:** `ff_blockdsp_init_mips`, `have_mmi`, `have_msa`.
- **Dependencies:** `av_get_cpu_flags()`, `blockdsp_mips.h`.
- **Integration role:** Populates `BlockDSPContext` methods for MPEG/video block ops.
- **Risks/study notes:** MSA block runs after MMI and overrides it when both present (intentional priority).

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/blockdsp_mips.h`
- **Purpose:** Prototypes for MSA/MMI blockdsp kernels.
- **Important symbols/config:** `ff_fill_block{8,16}_*`, `ff_clear_block_*`, `ff_clear_blocks_*`.
- **Dependencies:** `mpegvideo.h` types.
- **Integration role:** Shared contract between init and ISA-specific C/asm files.
- **Risks/study notes:** API implies fixed block geometry (e.g., 8x8, six blocks), so misuse outside expected dimensions is risky.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/blockdsp_mmi.c`
- **Purpose:** Loongson MMI implementations for block fill/clear.
- **Important symbols/config:** `ff_fill_block16_mmi`, `ff_fill_block8_mmi`, `ff_clear_block_mmi`, `ff_clear_blocks_mmi`.
- **Dependencies:** `mmiutils.h` store/load helper macros and MIPS asm register constraints.
- **Integration role:** Candidate implementations selected by `ff_blockdsp_init_mips`.
- **Risks/study notes:** Hardcoded store layout assumes standard block sizes and contiguous memory; incorrect stride/shape usage can corrupt buffers.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/blockdsp_msa.c`
- **Purpose:** MSA vectorized block fill and zeroing routines.
- **Important symbols/config:** local helpers `copy_8bit_value_width8_msa`, `copy_8bit_value_width16_msa`, `memset_zero_16width_msa`; exported fill/clear funcs.
- **Dependencies:** `generic_macros_msa.h`.
- **Integration role:** Preferred modern SIMD backend for `BlockDSPContext` on MSA CPUs.
- **Risks/study notes:** Loops divide by fixed factors (`height >> 2`, `>> 3`, `/2`), so callers must pass expected heights.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/cabac.h`
- **Purpose:** MIPS-specialized inline CABAC decode primitives for H.264.
- **Important symbols/config:** macro remaps `get_cabac_inline`, `get_cabac_bypass`, `get_cabac_bypass_sign`; works on `CABACContext` internals (`range`, `low`, `bytestream`).
- **Dependencies:** `cabac.h`, `ff_h264_cabac_tables`, endian + `UNCHECKED_BITSTREAM_READER` compile options.
- **Integration role:** Header-level fast path injected directly into CABAC decode call sites.
- **Risks/study notes:** Very sensitive to bitstream boundary handling and endian branches; small logic drift can cause silent decode corruption.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/celp_filters_mips.c`
- **Purpose:** MIPS asm for CELP LP synthesis and zero synthesis filters.
- **Important symbols/config:** `ff_celp_lp_synthesis_filterf_mips`, `ff_celp_lp_zero_synthesis_filterf_mips`, `ff_celp_filter_init_mips`.
- **Dependencies:** `celp_filters.h`, `FFSWAP`, MIPS asmdefs.
- **Integration role:** Installs optimized DSP callbacks in `CELPFContext`.
- **Risks/study notes:** Mixed unrolled/scalar tails and backward pointer walking are correctness-sensitive; boundary handling around history samples is key.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/celp_math_mips.c`
- **Purpose:** Optimized float dot product for CELP math.
- **Important symbols/config:** `ff_dot_productf_mips`, `ff_celp_math_init_mips`.
- **Dependencies:** `celp_math.h`, inline asm.
- **Integration role:** Sets `CELPMContext::dot_productf`.
- **Risks/study notes:** Straight single-lane accumulation; numerical behavior should match C path but still worth cross-checking for denormal/rounding parity.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/compute_antialias_fixed.h`
- **Purpose:** Fixed-point MIPS implementation of MPEG audio antialias stage.
- **Important symbols/config:** `compute_antialias_mips_fixed`, macro `#define compute_antialias ...`; uses `csa_table`, `SBLIMIT`, `GranuleDef`.
- **Dependencies:** MP3 decode structures from `mpegaudiodec`.
- **Integration role:** Header-injected replacement for antialias routine in fixed-point builds.
- **Risks/study notes:** Extremely long asm with accumulator registers (`$ac0..$ac3`); hard to audit and fragile across toolchains/ABI changes.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/compute_antialias_float.h`
- **Purpose:** Floating-point MIPS implementation of MPEG audio antialias stage.
- **Important symbols/config:** `compute_antialias_mips_float`, macro aliasing to `compute_antialias`.
- **Dependencies:** `asmdefs.h`, `csa_table`, MP3 granule fields.
- **Integration role:** Inline inclusion swaps the generic routine in float decode path.
- **Risks/study notes:** Pointer end logic differs by short/long blocks; verify loop bounds and emitted stores under all block modes.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/constants.c`
- **Purpose:** Defines packed scalar/vector constants shared by MMI kernels.
- **Important symbols/config:** many `ff_pw_*`, `ff_pb_*`, rounding constants, and special masks.
- **Dependencies:** `constants.h`, `intfloat` union type.
- **Integration role:** Central constant pool for MIPS SIMD routines (notably chroma/motion code).
- **Risks/study notes:** Naming consistency matters; one symbol defined as `ff_ff_wm1010` appears inconsistent with header declaration.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/constants.h`
- **Purpose:** Extern declarations for constant pool in `constants.c`.
- **Important symbols/config:** declarations for all `ff_pw_*`, `ff_pb_*`, `ff_rnd*`, `ff_wm1010`, `ff_d40000`.
- **Dependencies:** `intfloat.h`.
- **Integration role:** Enables reuse across multiple MMI/MSA source files.
- **Risks/study notes:** Potential declaration/definition mismatch (`ff_wm1010` vs `ff_ff_wm1010`) should be checked in full tree/build.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/fmtconvert_mips.c`
- **Purpose:** MIPS optimized int32-to-float conversion with scalar multiply.
- **Important symbols/config:** `int32_to_float_fmul_scalar_mips`, `ff_fmt_convert_init_mips`.
- **Dependencies:** `fmtconvert.h`, inline asm.
- **Integration role:** Registers conversion kernel in `FmtConvertContext`.
- **Risks/study notes:** Loop is 8-way unrolled and uses `src_end` equality termination, implying caller must provide compatible `len`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h263dsp_init_mips.c`
- **Purpose:** Runtime init for H.263 loop filter MSA functions.
- **Important symbols/config:** `ff_h263dsp_init_mips`, `have_msa`.
- **Dependencies:** CPU flags API, `h263dsp_mips.h`.
- **Integration role:** Hooks horizontal/vertical loop filter callbacks in `H263DSPContext`.
- **Risks/study notes:** Only loop filters are assigned here; other declared H.263 helpers are likely wired elsewhere.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h263dsp_mips.h`
- **Purpose:** Interface for MIPS H.263 DSP functions.
- **Important symbols/config:** prototypes for loop filters, unquantize helpers, `ff_pix_sum_msa`.
- **Dependencies:** `mpegvideo.h` / `MPVContext`.
- **Integration role:** Header contract for init and implementation modules.
- **Risks/study notes:** Declares more symbols than this snippet’s init uses; track call sites to confirm dead vs externally-initialized paths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h263dsp_msa.c`
- **Purpose:** MSA implementation of H.263 horizontal/vertical loop filtering.
- **Important symbols/config:** `h263_loop_filter_strength_msa` table, internal filter kernels, exported wrappers `ff_h263_{h,v}_loop_filter_msa`.
- **Dependencies:** MSA intrinsics/macros.
- **Integration role:** Active SIMD backend selected by `ff_h263dsp_init_mips`.
- **Risks/study notes:** Relies on `qscale` indexing into fixed 32-entry table; invalid qscale would be unsafe without upstream validation.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h264_deblock_msa.c`
- **Purpose:** MSA implementation for H.264 loop-filter strength derivation.
- **Important symbols/config:** macro `h264_loop_filter_strength_iteration_msa`, exported `ff_h264_loop_filter_strength_msa`.
- **Dependencies:** H.264 DSP headers, MSA macro layer, bit-depth template include.
- **Integration role:** Computes `bS` strengths used by deblock stage in H.264 decode.
- **Risks/study notes:** Large macroized control flow with pointer arithmetic over `ref/mv/nnz/bS`; high maintenance complexity and bug surface.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h264chroma_init_mips.c`
- **Purpose:** Runtime dispatch for H.264 chroma MC put/avg functions.
- **Important symbols/config:** `ff_h264chroma_init_mips`, `have_mmi`, `have_msa`, `bit_depth > 8` gate.
- **Dependencies:** CPU flags and `h264chroma_mips.h`.
- **Integration role:** Populates `H264ChromaContext` function tables for low-bit-depth decode.
- **Risks/study notes:** MSA assignments occur after MMI and override them; high-bit-depth path intentionally falls back to generic code.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h264chroma_mips.h`
- **Purpose:** Declarations for MSA/MMI H.264 chroma MC kernels.
- **Important symbols/config:** `ff_put_*` and `ff_avg_*` for widths 8/4/2 (MSA) and 8/4 (MMI).
- **Dependencies:** `h264dec.h` for context/types.
- **Integration role:** Shared API used by init and backend implementation files.
- **Risks/study notes:** Function matrix differs by ISA (MMI lacks width-2), so init must avoid assigning unavailable entries.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h264chroma_mmi.c`
- **Purpose:** Loongson MMI chroma interpolation/averaging kernels for H.264 MC.
- **Important symbols/config:** `ff_put_h264_chroma_mc8_mmi`, `ff_avg_h264_chroma_mc8_mmi`, `ff_put_h264_chroma_mc4_mmi`, `ff_avg_h264_chroma_mc4_mmi`; uses bilinear weights derived from `x/y`.
- **Dependencies:** `constants.h` (`ff_pw_32` etc.), `mmiutils.h`, packed MMI asm ops.
- **Integration role:** Low-bit-depth chroma MC backend chosen on MMI-capable CPUs.
- **Risks/study notes:** Multiple specialized branches (`x/y` combinations) increase branch-specific correctness risk; verify parity with scalar reference for all subpel positions.

