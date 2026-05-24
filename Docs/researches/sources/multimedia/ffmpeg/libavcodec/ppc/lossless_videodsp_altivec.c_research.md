# Research: sources/multimedia/ffmpeg/libavcodec/ppc/lossless_videodsp_altivec.c

Source group: `group-023459-6ee8ce7e455e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/ppc/Makefile`
- **Purpose:** Build-map for PPC codec DSP objects; conditionally adds `.o` files based on `CONFIG_*`.
- **Important symbols/config:** `OBJS-$(CONFIG_...)` entries for subsystem DSPs and codec-specific DSPs.
- **Dependencies:** Generated `config.h` feature toggles, corresponding source files under `libavcodec/ppc`.
- **Integration role:** Controls which PPC optimizations are linked into `libavcodec`.
- **Risks/study notes:** Duplicate inclusion paths exist (e.g., `hpeldsp_altivec.o` via multiple configs, `vp8dsp_altivec.o` for VP7/VP8); verify linker/object de-dup behavior and config matrix.

## `sources/multimedia/ffmpeg/libavcodec/ppc/asm.S`
- **Purpose:** Shared PPC assembly portability macros for symbol export, GOT/relocation, and ABI differences.
- **Important symbols/config:** `ARCH_PPC64`, `_CALL_ELF`, `CONFIG_PIC`, `HAVE_IBM_ASM`, macros `extfunc`, `movrel`, `get_got`.
- **Dependencies:** Assembler dialect/ABI, `config.h`.
- **Integration role:** Base include for PPC asm routines so one source works across 32/64-bit and ELF variants.
- **Risks/study notes:** ABI-sensitive (`.opd`, TOC setup, localentry); wrong toolchain assumptions will break linking/runtime calls.

## `sources/multimedia/ffmpeg/libavcodec/ppc/audiodsp.c`
- **Purpose:** PPC init for `AudioDSPContext::scalarproduct_int16`.
- **Important symbols/config:** `scalarproduct_int16_altivec`, `scalarproduct_int16_vsx`, `PPC_ALTIVEC`, `PPC_VSX`.
- **Dependencies:** `libavutil/ppc/util_altivec.h` vector helpers, CPU flag runtime checks.
- **Integration role:** Replaces scalar dot-product with SIMD in audio decode paths.
- **Risks/study notes:** Loops step by 8; callers must satisfy expected length behavior. Init flow uses early `return` per feature block, so ordering of Altivec/VSX checks matters.

## `sources/multimedia/ffmpeg/libavcodec/ppc/blockdsp.c`
- **Purpose:** PPC block clear optimizations (`clear_blocks`, `clear_block`).
- **Important symbols/config:** `clear_blocks_dcbz32_ppc`, `clear_blocks_dcbz128_ppc`, `check_dcbzl_effect`, `clear_block_altivec`.
- **Dependencies:** PPC cache-control instructions (`dcbz`, `dcbzl`), `av_malloc/av_free`, `memset`.
- **Integration role:** Fast zeroing of codec transform blocks in block-based video codecs.
- **Risks/study notes:** Highly microarchitecture-sensitive (cache-line semantics); misalignment handling is manual and brittle; fallback path quality should be checked on non-Apple PPC variants.

## `sources/multimedia/ffmpeg/libavcodec/ppc/fdct.h`
- **Purpose:** Declares Altivec FDCT entrypoint.
- **Important symbols/config:** `ff_fdct_altivec(int16_t *block)`.
- **Dependencies:** Included by PPC FDCT init code.
- **Integration role:** Interface boundary between FDCT dispatcher and Altivec implementation.
- **Risks/study notes:** Minimal file; correctness hinges entirely on implementation/ABI consistency.

## `sources/multimedia/ffmpeg/libavcodec/ppc/fdctdsp.c`
- **Purpose:** Altivec 8x8 FDCT implementation and `FDCTDSPContext` hookup.
- **Important symbols/config:** `ff_fdct_altivec`, large macro pipeline (`FDCTROW/FDCTCOL`), constants `W0..WB`, init `ff_fdctdsp_init_ppc`.
- **Dependencies:** Altivec intrinsics, codec context (`dct_algo`, `high_bit_depth`).
- **Integration role:** Used in encoding DCT stage when Altivec is selected/allowed.
- **Risks/study notes:** Macro-heavy float/int packing and transposes are hard to audit; check numeric parity with scalar path and bitexact expectations.

## `sources/multimedia/ffmpeg/libavcodec/ppc/fmtconvert_altivec.c`
- **Purpose:** SIMD int32->float conversion with scalar multiply.
- **Important symbols/config:** `int32_to_float_fmul_scalar_altivec`, `ff_fmt_convert_init_ppc`.
- **Dependencies:** Altivec intrinsics and CPU feature checks.
- **Integration role:** Accelerates audio sample format conversion.
- **Risks/study notes:** Loop processes 8 samples per iteration; tail assumptions should be validated by caller contract.

## `sources/multimedia/ffmpeg/libavcodec/ppc/h264chroma_init.c`
- **Purpose:** Instantiates H.264 chroma MC put/avg Altivec functions and registers them.
- **Important symbols/config:** template inclusion with `OP_U8_ALTIVEC`, `put_h264_chroma_mc8_altivec`, `avg_h264_chroma_mc8_altivec`.
- **Dependencies:** `h264chroma_template.c`, Altivec CPU flag, `bit_depth`.
- **Integration role:** Sets `H264ChromaContext` function tables for 8-bit chroma interpolation.
- **Risks/study notes:** Only enabled for non-high-bit-depth; generated code behavior is template-driven and easy to misread.

## `sources/multimedia/ffmpeg/libavcodec/ppc/h264chroma_template.c`
- **Purpose:** Shared macro-template for H.264/VC-1 chroma interpolation kernels.
- **Important symbols/config:** `CHROMA_MC8_ALTIVEC_CORE`, `GET_VSRC*`, endian-specific load logic, alignment/permutation handling.
- **Dependencies:** Altivec util macros, compile-time `PREFIX_*` and `OP_U8_ALTIVEC`.
- **Integration role:** Produces concrete put/avg/no-rnd MC8 routines via multiple includes.
- **Risks/study notes:** Assumes `stride % 16 == 0`; many alignment branches (`loadSecond`, `reallyBadAlign`) are fragile and architecture-specific.

## `sources/multimedia/ffmpeg/libavcodec/ppc/h264dsp.c`
- **Purpose:** Altivec H.264 core DSP: IDCT variants, deblocking helpers, weighted prediction.
- **Important symbols/config:** `h264_idct_*_altivec`, loop filter macros/functions, `weight_h264_*`, init table assignments.
- **Dependencies:** `h264dec.h`, `h264dsp.h`, scan tables, Altivec intrinsics, endian-conditioned load/store paths.
- **Integration role:** Major acceleration block for H.264 decode operations at 8-bit depth.
- **Risks/study notes:** Very large macro surface and manual unaligned handling; subtle saturation/rounding behavior and edge filtering logic need regression coverage.

## `sources/multimedia/ffmpeg/libavcodec/ppc/h264qpel.c`
- **Purpose:** Builds H.264 qpel interpolation function matrix (put/avg, 16 motion positions).
- **Important symbols/config:** template-generated lowpass functions, `H264_MC` macro-generated `mcXY` routines, init `dspfunc` table writes.
- **Dependencies:** `h264qpel_template.c`, `hpeldsp_altivec.h`, Altivec, bit-depth gating.
- **Integration role:** Populates `H264QpelContext` for quarter-pel motion compensation.
- **Risks/study notes:** Heavy stack temporaries (`half`, `tmp`) in per-call kernels; correctness depends on many generated combinations.

## `sources/multimedia/ffmpeg/libavcodec/ppc/h264qpel_template.c`
- **Purpose:** Implements horizontal/vertical/hv qpel lowpass filters for 16-wide blocks.
- **Important symbols/config:** `PREFIX_h264_qpel16_*_lowpass_altivec`, `load_alignment`, endian branches, 6-tap style arithmetic.
- **Dependencies:** `util_altivec.h`, compile-time generated prefixes/operators.
- **Integration role:** Core filtering logic reused for put and avg paths.
- **Risks/study notes:** Alignment-sensitive and assumption-heavy (`stride % 16 == 0`, aligned `tmp`); complicated intermediate widths increase overflow/packing audit importance.

## `sources/multimedia/ffmpeg/libavcodec/ppc/hevcdsp.c`
- **Purpose:** Altivec HEVC 4x4 IDCT support (8-bit and 10-bit specializations).
- **Important symbols/config:** `transform4x4`, `scale`, constants `trans4`, masks, template include by `BIT_DEPTH`.
- **Dependencies:** `libavcodec/hevc/dsp.h`, Altivec intrinsics.
- **Integration role:** Registers `c->idct[0]` for HEVC decode depending on bit depth.
- **Risks/study notes:** Uses `abort()` in default switch branches (shift invariants assumed); only 4x4 IDCT path shown.

## `sources/multimedia/ffmpeg/libavcodec/ppc/hevcdsp_template.c`
- **Purpose:** Bit-depth-parameterized HEVC 4x4 IDCT function body.
- **Important symbols/config:** `FUNC(ff_hevc_idct_4x4, BIT_DEPTH)`, `shift`, `shift2`, transpose via `mask`.
- **Dependencies:** Helpers from `hevcdsp.c`.
- **Integration role:** Concrete functions `ff_hevc_idct_4x4_{8,10}_altivec`.
- **Risks/study notes:** `col_limit` is unused here; verify if intentional or interface compatibility artifact.

## `sources/multimedia/ffmpeg/libavcodec/ppc/hpeldsp_altivec.c`
- **Purpose:** Half-pel and avg/put pixel ops for motion compensation.
- **Important symbols/config:** `ff_put_pixels16_altivec`, `ff_avg_pixels16_altivec`, `put/avg *_xy2`, no-round variants, init table assignments.
- **Dependencies:** Altivec helpers/macros, `HpelDSPContext`.
- **Integration role:** Baseline motion-comp kernels reused directly and by other DSP modules (e.g., VP8/H264 qpel glue).
- **Risks/study notes:** Strong stride/alignment assumptions (`%8`/`%16`); hand-unrolled loops tuned for old PPC cores.

## `sources/multimedia/ffmpeg/libavcodec/ppc/hpeldsp_altivec.h`
- **Purpose:** Declares exported Altivec pixel ops used across PPC codec files.
- **Important symbols/config:** prototypes for `ff_avg_pixels16_altivec`, `ff_put_pixels16_altivec`.
- **Dependencies:** C types (`uint8_t`, `ptrdiff_t`).
- **Integration role:** Shared header for inter-file reuse.
- **Risks/study notes:** Small API surface; ABI mismatch risk if signatures drift.

## `sources/multimedia/ffmpeg/libavcodec/ppc/idctdsp.c`
- **Purpose:** Altivec MPEG-style IDCT and add/put variants plus context init.
- **Important symbols/config:** `IDCT`/`IDCT_HALF` macros, constants table, `idct_altivec`, `idct_put_altivec`, `idct_add_altivec`.
- **Dependencies:** `IDCTDSPContext`, codec flags (`idct_algo`, `bitexact`, `lowres`), Altivec.
- **Integration role:** Registers PPC IDCT when allowed by codec settings and bit depth.
- **Risks/study notes:** Saturating arithmetic and permutation logic are dense; endianness-specific load path must match memory layout assumptions.

## `sources/multimedia/ffmpeg/libavcodec/ppc/lossless_videodsp_altivec.c`
- **Purpose:** SIMD `add_bytes` for lossless video reconstruction.
- **Important symbols/config:** `add_bytes_altivec`, init `ff_llviddsp_init_ppc`.
- **Dependencies:** `LLVidDSPContext`, Altivec runtime flags.
- **Integration role:** Accelerates line-wise residual accumulation.
- **Risks/study notes:** Tail loop assigns `dst[i] = src[i]` (not add); likely intentional for specific semantics but worth validating against scalar reference.

## `sources/multimedia/ffmpeg/libavcodec/ppc/mathops.h`
- **Purpose:** PPC inline asm math primitives (multiply-high, MAC/MLS 64-bit, PPC4xx helpers).
- **Important symbols/config:** `MULH`, `MAC64`, `MLS64`, optional `MAC16/MUL16` for `HAVE_PPC4XX`.
- **Dependencies:** arch macros (`ARCH_PPC64`), compiler inline asm constraints.
- **Integration role:** Low-level utility header used by codec math code on PPC.
- **Risks/study notes:** Inline asm is compiler/ABI sensitive; 32-bit vs 64-bit behavior differs.

## `sources/multimedia/ffmpeg/libavcodec/ppc/me_cmp.c`
- **Purpose:** Motion estimation comparison kernels (SAD/SSE/Hadamard) with Altivec.
- **Important symbols/config:** `sad*`, `sse*`, `hadamard8_diff*` functions; endianness-specific load macros.
- **Dependencies:** `MECmpContext`, `MPVEncContext`, Altivec.
- **Integration role:** Fills ME cost-function tables for MPEG-family encoders.
- **Risks/study notes:** Complex hand-optimized Hadamard path with manual register allocation; maintenance/debug cost is high.

## `sources/multimedia/ffmpeg/libavcodec/ppc/mpeg4videodsp.c`
- **Purpose:** Altivec global motion compensation (`gmc1`).
- **Important symbols/config:** `gmc1_altivec`, coefficient vector `ABCD`, runtime alignment branches.
- **Dependencies:** `Mpeg4VideoDSPContext`, Altivec, stride assumptions.
- **Integration role:** Optimized GMC step in MPEG-4 decode.
- **Risks/study notes:** Assumes stride multiple of 8; unaligned source handling is delicate.

## `sources/multimedia/ffmpeg/libavcodec/ppc/mpegaudiodsp_altivec.c`
- **Purpose:** Altivec MP3 windowing path (`apply_window_float`).
- **Important symbols/config:** `apply_window`, `apply_window_mp3`, helper macros `SUM8`, `MACS/MLSS`.
- **Dependencies:** `MPADSPContext`, aligned local buffers, Altivec math.
- **Integration role:** Speeds MP3 synthesis/filterbank window operations.
- **Risks/study notes:** Relies on buffer wrap copy (`memcpy(in + 512, ...)`); ensure caller-provided input buffer headroom.

## `sources/multimedia/ffmpeg/libavcodec/ppc/mpegvideo_altivec.c`
- **Purpose:** Altivec H.263 dequantization for MPEG video encode/decode paths.
- **Important symbols/config:** `dct_unquantize_h263_altivec`, intra/inter wrappers, qmul/qadd logic.
- **Dependencies:** `MPVContext`, scan tables, Altivec.
- **Integration role:** Registers PPC unquantize callbacks in `MPVUnquantDSPContext`.
- **Risks/study notes:** Assumes 16-byte-aligned block and vectorized loop by 8 coeffs; intra DC coefficient special-casing is external logic-sensitive.

## `sources/multimedia/ffmpeg/libavcodec/ppc/mpegvideoencdsp.c`
- **Purpose:** Altivec pixel norm/sum helpers for encoder decisions.
- **Important symbols/config:** `pix_norm1_altivec`, `pix_sum_altivec`, VSX and non-VSX variants.
- **Dependencies:** `MpegvideoEncDSPContext`, runtime Altivec feature.
- **Integration role:** Sets encoder DSP metrics used in rate-distortion style heuristics.
- **Risks/study notes:** Different load strategy under `HAVE_VSX`; verify parity across endianness/toolchains.

## `sources/multimedia/ffmpeg/libavcodec/ppc/pixblockdsp.c`
- **Purpose:** Block load/diff kernels (`get_pixels`, `diff_pixels`) with Altivec/VSX options.
- **Important symbols/config:** `get_pixels_altivec`, `diff_pixels_altivec`, `get_pixels_vsx`, `diff_pixels_vsx`.
- **Dependencies:** `PixblockDSPContext`, high-bit-depth gating, CPU flags.
- **Integration role:** Feeds transform/ME stages with int16 pixel blocks.
- **Risks/study notes:** Init order can replace Altivec funcs with VSX funcs when available; check intended precedence and fallback behavior.

## `sources/multimedia/ffmpeg/libavcodec/ppc/svq1enc_altivec.c`
- **Purpose:** Altivec SSD between int8 and int16 vectors for SVQ1 encoder.
- **Important symbols/config:** `ssd_int8_vs_int16_altivec`, big-endian+Altivec guard.
- **Dependencies:** `SVQ1EncDSPContext`, Altivec, big-endian only.
- **Integration role:** Optional metric acceleration in SVQ1 encoding.
- **Risks/study notes:** Disabled on little-endian PPC; tail scalar loop handles remainder.

## `sources/multimedia/ffmpeg/libavcodec/ppc/vc1dsp_altivec.c`
- **Purpose:** VC-1 inverse transforms and chroma MC wiring via shared template.
- **Important symbols/config:** `vc1_inv_trans_8x8_altivec`, `vc1_inv_trans_8x4_altivec`, template-generated `put/avg_no_rnd_vc1_chroma_mc8_altivec`.
- **Dependencies:** `VC1DSPContext`, `h264chroma_template.c`, Altivec.
- **Integration role:** Registers VC-1 specific inverse transform + chroma filtering routines.
- **Risks/study notes:** Mixes large transform macros with template includes; correctness sensitive to rounding/shift constants.

## `sources/multimedia/ffmpeg/libavcodec/ppc/videodsp.c`
- **Purpose:** PPC prefetch helper setup.
- **Important symbols/config:** `prefetch_ppc` using `dcbt`, assigned in `ff_videodsp_init_ppc`.
- **Dependencies:** `VideoDSPContext`.
- **Integration role:** Generic cache prefetch callback used by video paths.
- **Risks/study notes:** Very simple; effectiveness depends on stride/h and CPU prefetch behavior.

## `sources/multimedia/ffmpeg/libavcodec/ppc/vorbisdsp_altivec.c`
- **Purpose:** Altivec Vorbis inverse coupling (`mag/ang` transform).
- **Important symbols/config:** `vorbis_inverse_coupling_altivec`, sign-bit manipulations with vector compares/xor.
- **Dependencies:** `VorbisDSPContext`, Altivec.
- **Integration role:** Replaces scalar coupling step in Vorbis decode.
- **Risks/study notes:** Bit-level float/sign tricks are non-obvious; verify strict-aliasing and endian behavior assumptions.

## `sources/multimedia/ffmpeg/libavcodec/ppc/vp3dsp_altivec.c`
- **Purpose:** Altivec VP3/Theora IDCT put/add.
- **Important symbols/config:** `M15/M16`, `IDCT_1D`, `vp3_idct_put_altivec`, `vp3_idct_add_altivec`.
- **Dependencies:** `VP3DSPContext`, Altivec, endian-specific interleave constants.
- **Integration role:** Hooks IDCT callbacks for VP3 family decode.
- **Risks/study notes:** Custom multiply-high approximations and packing steps require bitexact regression checks against reference.

## `sources/multimedia/ffmpeg/libavcodec/ppc/vp8dsp_altivec.c`
- **Purpose:** Altivec VP8 subpel interpolation (h/v/hv, widths 16/8/4) and base copy path.
- **Important symbols/config:** filter tables, `put_vp8_epel_*_altivec`, macros `EPEL_FUNCS`, `EPEL_HV`, init table population.
- **Dependencies:** `VP8DSPContext`, `hpeldsp_altivec.h`, endian-aware load/permutation logic.
- **Integration role:** Populates VP8 epel function matrix for motion compensation.
- **Risks/study notes:** Many generated function variants and temporary buffers; alignment/edge handling bugs can hide in specific `(mx,my,width)` combinations.

