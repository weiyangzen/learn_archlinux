# Research: sources/multimedia/ffmpeg/libavcodec/x86/lossless_videoencdsp_init.c

Source group: `group-023477-c5cd240dc9b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_qpel_10bit.asm`
- **Purpose:** 10-bit H.264 quarter-pel motion compensation kernels (put/avg) for 4/8/16 widths across MMXEXT/SSE2/SSSE3 paths.
- **Important symbols/config:** `FILT_H`, `FILT_V`, `MCxx` macro families (`MC00/10/11/12/20/21/22/...`), constants `pw_1023`, `pad20`, `tap1/2/3`, `depad`, `unpad`; `cglobal_mc` generates ABI/CPU variants.
- **Dependencies:** `x86util.asm` macro framework (`INIT_*`, `cglobal`, `CLIPW`, `PALIGNR`, calling conventions); external tables (`pw_16`, `pb_0`, etc.).
- **Integration role:** Provides core luma interpolation/averaging functions that `h264dsp_init.c` can wire into `H264DSPContext` for 10-bit decode paths.
- **Risks:** Heavy macro indirection and ABI split logic (`ARCH_X86_32`, `UNIX64`) make maintenance error-prone; stack-temp usage in HV paths must stay aligned; subtle rounding/clip constants are correctness-critical.
- **Study notes:** Track one path end-to-end (e.g., `mc22`) to understand vertical prefilter buffer + horizontal pass + depadding; compare to 8-bit file for algorithm parity.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_qpel_8bit.asm`
- **Purpose:** 8-bit H.264 qpel helpers: lowpass horizontal/vertical/HV filters, l2 averaging/packing helpers, and pixel blend primitives.
- **Important symbols/config:** `QPEL*_H_LOWPASS*`, `QPEL*_V_LOWPASS*`, `FILT_V`, `FILT_HV`, `HV2_LOWPASS`, `PIXELS*_L2_SHIFT5`; `op_put/op_avg` macro abstraction.
- **Dependencies:** `x86util.asm`; constants `pw_5`, `pw_16`, `pb_0`; SSSE3 `palignr`/`lddqu` optimized paths.
- **Integration role:** Supplies 8-bit luma subpel building blocks used by H.264 DSP selection and internal MC composition.
- **Risks:** Many same-named functions specialized per ISA (SSE2 vs SSSE3) can be confusing; exact-vs-rounded behavior differs by `put_no_rnd` variants.
- **Study notes:** Group functions by stage: horizontal filter, vertical filter, HV temp generation, final pack/avg; this clarifies naming.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_weight.asm`
- **Purpose:** 8-bit weighted and biweighted H.264 prediction (`weight` and `biweight`) in MMXEXT/SSE2/SSSE3.
- **Important symbols/config:** `WEIGHT_SETUP/OP`, `BIWEIGHT_SETUP/STEPA/STEPB`, special SSSE3 path using `pmaddubsw`; block-width families 4/8/16.
- **Dependencies:** `x86util.asm`; CPU feature guards (`cpuflag(ssse3)` branch in macros).
- **Integration role:** Backing functions for `H264DSPContext` weighted prediction tables in `h264dsp_init.c`.
- **Risks:** Offset/rounding normalization path (`.normal/.nonnormal`) is subtle; signed saturation behavior (`paddsw`) impacts edge cases.
- **Study notes:** Verify equations against H.264 spec form: `(w*pix + round) >> denom + offset`.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_weight_10bit.asm`
- **Purpose:** 10-bit H.264 weighted/biweighted prediction kernels (4/8/16 wide) for SSE2/SSE4.
- **Important symbols/config:** `WEIGHT_PROLOGUE/SETUP/OP`, `BIWEIGHT_PROLOGUE/SETUP`, use of `pw_1023` clamp and SSE4 `packusdw` fast path.
- **Dependencies:** `x86util.asm`; external `pw_1`, `pw_1023`; register-temp abstraction via `DECLARE_REG_TMP`.
- **Integration role:** Selected by `h264dsp_init.c` for 10-bit decode paths (`weight_pixels_tab`, `biweight_pixels_tab`).
- **Risks:** Bit math is dense (`shl r5,19`, packed coeff construction); easy to break if argument layout changes.
- **Study notes:** Compare SSE2 and SSE4 branches to isolate only packing/clipping differences.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264chroma_init.c`
- **Purpose:** Runtime CPU/bit-depth dispatch for H.264 chroma MC function pointers.
- **Important symbols/config:** `ff_h264chroma_init_x86`; tables `put_h264_chroma_pixels_tab[]`, `avg_h264_chroma_pixels_tab[]`; feature checks `EXTERNAL_MMXEXT/SSE2/SSSE3/AVX`.
- **Dependencies:** `libavutil` CPU flag APIs, `H264ChromaContext`, external asm entry points.
- **Integration role:** Central binding layer between generic decoder and x86-specialized chroma MC.
- **Risks:** Order of assignments matters (later ISA overrides earlier); only supports high bit depth up to 10 in this file.
- **Study notes:** Follow per-index semantics (`tab[0]=8px`, `[1]=4px`, `[2]=2px`) when tracing callers.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264dsp_init.c`
- **Purpose:** Main x86 init for H.264 DSP: IDCT, deblock, weighted pred, and loop-filter strength hooks.
- **Important symbols/config:** `ff_h264dsp_init_x86`; large function pointer matrix (`idct_*`, `weight_pixels_tab`, `biweight_pixels_tab`, `v/h_loop_filter_*`); split by `bit_depth` and `chroma_format_idc`.
- **Dependencies:** Many asm symbols across IDCT/deblock/weight files; CPU flags and compile-time guards (`HAVE_ALIGNED_STACK`, `ARCH_X86_64`).
- **Integration role:** Authoritative per-platform specialization point for H.264 decode primitives.
- **Risks:** Very high branching complexity; one suspicious line `c->idct_dc_add = c->idct_add = ff_h264_idct_add_10_avx;` style chaining can hide mistakes.
- **Study notes:** Build a table by `(bit_depth, chroma_format, ISA)` to reason about final pointer outcomes.

### `sources/multimedia/ffmpeg/libavcodec/x86/hpeldsp.asm`
- **Purpose:** SIMD halfpel interpolation and averaging primitives (`x2`, `y2`, `xy2`, no-round variants) for 8/16-pixel blocks.
- **Important symbols/config:** macros `PUT_PIXELS*`, `AVG_PIXELS*`, `NO_RND_PIXELS_*`, `SET_PIXELS*_XY2`; constants `pb_1`, `pw_1`, `pw_2`, `pw_8192`.
- **Dependencies:** `x86util.asm`; SSSE3 shuffle-heavy paths and SSE2 general paths.
- **Integration role:** Implements low-level motion-comp interpolation used by multiple codecs via `HpelDSPContext`.
- **Risks:** Rounding semantics differ intentionally between exact/no-rnd/avg variants; wrong function assignment breaks bitexact behavior.
- **Study notes:** Distinguish “interpolate only” vs “interpolate then blend with dst”.

### `sources/multimedia/ffmpeg/libavcodec/x86/hpeldsp.h`
- **Purpose:** Declares selected x86 hpel function prototypes used by C init/dispatch code.
- **Important symbols/config:** prototypes for `ff_*pixels*xy2*` in SSE2/SSSE3/MMX.
- **Dependencies:** Standard integer headers; included by `hpeldsp_init.c`.
- **Integration role:** Compile-time linkage contract between asm and C initializer.
- **Risks:** Partial declaration set; missing/renamed symbols can fail link silently only on specific config permutations.
- **Study notes:** Keep header and asm symbol names in lockstep when refactoring.

### `sources/multimedia/ffmpeg/libavcodec/x86/hpeldsp_init.c`
- **Purpose:** CPU-based wiring of hpel put/avg/no-rnd tables for 8x/16x blocks.
- **Important symbols/config:** `hpeldsp_init_mmxext/sse2/ssse3`; `AV_CODEC_FLAG_BITEXACT` gate for exact no-round kernels.
- **Dependencies:** `HpelDSPContext`, `av_get_cpu_flags`, external asm symbols.
- **Integration role:** Populates interpolation function-pointer grids consumed by motion compensation code.
- **Risks:** Bitexact flag changes function selection materially; mixed table dimensions (`[0]` 16px, `[1]` 8px) are easy to misindex.
- **Study notes:** Confirm fallback precedence: SSSE3 overrides only xy2 entries, not whole table.

### `sources/multimedia/ffmpeg/libavcodec/x86/huffyuvdsp.asm`
- **Purpose:** HuffYUV decode-side SIMD ops: masked int16 add, left predictor for BGR32, median predictor add for int16 streams.
- **Important symbols/config:** includes shared `huffyuvdsp_template.asm`; functions `add_int16`, `add_hfyu_left_pred_bgr32`, `add_hfyu_median_pred_int16`.
- **Dependencies:** template macro `INT16_LOOP`; MMXEXT/SSE2/AVX2 variants.
- **Integration role:** Codec-specific DSP acceleration for HuffYUV decode reconstruction.
- **Risks:** Predictor state updates (`left`, `left_top`) must stay exact across blocks; mask handling assumes valid bit depth mask.
- **Study notes:** The median predictor routine mirrors lossless video predictor logic but on 16-bit lanes.

### `sources/multimedia/ffmpeg/libavcodec/x86/huffyuvdsp_init.c`
- **Purpose:** Initializes HuffYUV decode DSP function pointers based on CPU and pixel depth.
- **Important symbols/config:** `ff_huffyuvdsp_init_x86`; `pix_desc->comp[0].depth < 16` gate for MMXEXT median path; AVX2_FAST override for `add_int16`.
- **Dependencies:** `AVPixFmtDescriptor`, CPU flags, asm symbols.
- **Integration role:** Selects fastest safe HuffYUV decode kernels.
- **Risks:** `pix_desc` null check is present; depth-based gating is critical to avoid wrong arithmetic width.
- **Study notes:** AVX2 only replaces `add_int16`, not predictor functions.

### `sources/multimedia/ffmpeg/libavcodec/x86/huffyuvdsp_template.asm`
- **Purpose:** Reusable macro (`INT16_LOOP`) for aligned/unaligned vectorized 16-bit add/sub with mask and scalar tail handling.
- **Important symbols/config:** parameters `%1` alignment (`a/u`), `%2` op (`add/sub`); mixed scalar pre-loop for misaligned heads.
- **Dependencies:** consumed by both decode (`huffyuvdsp.asm`) and encode (`huffyuvencdsp.asm`) files.
- **Integration role:** Avoids duplicated lane-processing logic across HuffYUV paths.
- **Risks:** Template assumes specific arg register naming (`srcq/src1q/src2q/dstq/wq`); misuse causes silent wrong codegen.
- **Study notes:** Good entry point to understand width loop structure before reading larger files.

### `sources/multimedia/ffmpeg/libavcodec/x86/huffyuvencdsp.asm`
- **Purpose:** HuffYUV encode-side SIMD: int16 diff and median-predictor subtraction.
- **Important symbols/config:** `diff_int16` built from template; `sub_hfyu_median_pred_int16` macro with signed (SSE2) and unsigned (AVX2) max/min selection.
- **Dependencies:** `huffyuvdsp_template.asm`; SSE2/AVX2 feature builds.
- **Integration role:** Produces residuals for HuffYUV encoding.
- **Risks:** Tail path and predictor carry (`left/left_top`) correctness is bitstream-critical; AVX2 variant changes compare flavor.
- **Study notes:** Compare `sub_*` here with decode `add_*` for inverse relationship.

### `sources/multimedia/ffmpeg/libavcodec/x86/huffyuvencdsp_init.c`
- **Purpose:** HuffYUV encoder DSP dispatch.
- **Important symbols/config:** `ff_huffyuvencdsp_init_x86`; SSE2 base setup; AVX2_FAST override if `width >= 16`; `bpp < 16` condition for SSE2 median subtract.
- **Dependencies:** CPU flags and asm symbols.
- **Integration role:** Connects encoder hot loops to ISA-tuned implementations.
- **Risks:** Width guards affect which algorithm runs; small widths may intentionally stay on SSE2.
- **Study notes:** Observe asymmetry with decoder init (different eligibility checks).

### `sources/multimedia/ffmpeg/libavcodec/x86/idctdsp.asm`
- **Purpose:** SSE2 routines for packing/clamping IDCT output blocks into 8-bit destination planes.
- **Important symbols/config:** `put_signed_pixels_clamped`, `put_pixels_clamped`, `add_pixels_clamped`; uses `pb_80` bias for signed conversion.
- **Dependencies:** `x86util.asm`; expected 8x8 block memory layout.
- **Integration role:** Generic IDCT output staging for multiple codecs, called by IDCT DSP context.
- **Risks:** Assumes contiguous block organization and proper stride; pack/clamp operations must match codec expectations.
- **Study notes:** Straightforward data-path file; good for verifying saturation semantics.

### `sources/multimedia/ffmpeg/libavcodec/x86/idctdsp.h`
- **Purpose:** Prototypes for SSE2 clamped pixel write/add primitives.
- **Important symbols/config:** declarations for `ff_add_pixels_clamped_sse2`, `ff_put_pixels_clamped_sse2`, `ff_put_signed_pixels_clamped_sse2`.
- **Dependencies:** used by `idctdsp_init.c`.
- **Integration role:** header contract for x86 IDCTDSP specializations.
- **Risks:** Minimal; mostly linkage hygiene.
- **Study notes:** Keep consistent with asm symbol suffixes.

### `sources/multimedia/ffmpeg/libavcodec/x86/idctdsp_init.c`
- **Purpose:** x86 init for IDCTDSP function pointers and permutation tables.
- **Important symbols/config:** `ff_init_scantable_permutation_x86`, `simple_mmx_permutation`, `idct_sse2_row_perm`; runtime selects simple IDCT variants by CPU/algo/bitdepth.
- **Dependencies:** AVCodecContext fields (`idct_algo`, `lowres`, `bits_per_raw_sample`, `codec_id`), asm/simple_idct symbols.
- **Integration role:** Chooses transform core and postprocessing hooks.
- **Risks:** Complex platform-specific branching (`ARCH_X86_32` vs `64`); 10/12-bit paths set `idct_add = NULL`.
- **Study notes:** Separate “permutation init” from “function pointer init” when reasoning.

### `sources/multimedia/ffmpeg/libavcodec/x86/imdct36.asm`
- **Purpose:** SIMD IMDCT(36) kernels for MP3-like synthesis (`imdct36_float`, `four_imdct36_float`) across SSE/SSE2/SSE3/SSSE3/AVX.
- **Important symbols/config:** many constant tables (`ps_val*`, `ps_cosh*`, `costabs`), butterfly macros, store/load helpers; `SBLIMIT=32`.
- **Dependencies:** `x86util.asm` macro set and ISA-specific shuffle instruction availability.
- **Integration role:** Core spectral-to-time transform used in MP audio decode DSP.
- **Risks:** Numerically sensitive; heavy shuffle/macro logic is difficult to audit; 32-bit spill logic differs substantially.
- **Study notes:** Start with scalar-equivalent flow comments inside `DEFINE_IMDCT` before diving into register permutations.

### `sources/multimedia/ffmpeg/libavcodec/x86/jpeg2000dsp.asm`
- **Purpose:** SIMD JPEG2000 MCT decode transforms: floating ICT and integer RCT.
- **Important symbols/config:** `ICT_FLOAT` macro emits SSE/AVX/FMA3/FMA4 variants; `RCT_INT` emits SSE2/AVX2 variants; constants `pf_ict*`.
- **Dependencies:** `x86util.asm`; FMA feature guards for fused paths.
- **Integration role:** Speeds reversible/irreversible color transforms in JPEG2000 decode.
- **Risks:** FMA and non-FMA codepaths should remain numerically consistent enough for codec tolerance; pointer arithmetic assumes contiguous channels.
- **Study notes:** Compare AVX/FMA blocks to non-FMA block to understand algebraic equivalence.

### `sources/multimedia/ffmpeg/libavcodec/x86/jpeg2000dsp_init.c`
- **Purpose:** Dispatches JPEG2000 MCT decode functions by CPU feature.
- **Important symbols/config:** `mct_decode[FF_DWT97]` gets progressively upgraded SSE→AVX→FMA4→FMA3; `mct_decode[FF_DWT53]` SSE2→AVX2.
- **Dependencies:** CPU flags and asm entry points.
- **Integration role:** Final binding from codec to best transform implementation.
- **Risks:** Override order is intentional; FMA3 supersedes FMA4 if both enabled by checks order.
- **Study notes:** Distinguish “FAST” flag use (AVX/AVX2/FMA3) vs plain availability.

### `sources/multimedia/ffmpeg/libavcodec/x86/lossless_audiodsp.asm`
- **Purpose:** SIMD scalar-product + multiply-add kernels for lossless audio predictors.
- **Important symbols/config:** `scalarproduct_and_madd_int16` (SSE2 + SSSE3 misalignment-optimized), `scalarproduct_and_madd_int32` (SSE4).
- **Dependencies:** `x86util.asm`; macros like `HADDD`, `palignr`.
- **Integration role:** Hot inner loops for residual reconstruction/prediction in lossless audio codecs.
- **Risks:** SSSE3 variant includes alignment-offset dispatch tree; incorrect offset logic breaks results subtly.
- **Study notes:** SSSE3 version is optimization of same math, not different algorithm.

### `sources/multimedia/ffmpeg/libavcodec/x86/lossless_audiodsp_init.c`
- **Purpose:** Initializes lossless audio DSP context with x86 SIMD routines.
- **Important symbols/config:** SSSE3 int16 function used only when not `SSE42|3DNOW` “cachesplit” condition; SSE4 enables int32 path.
- **Dependencies:** CPU flags and asm symbols.
- **Integration role:** Chooses best predictor dot-product kernels.
- **Risks:** The “cachesplit” heuristic is non-obvious and platform-tuned; may surprise maintainers.
- **Study notes:** Verify fallback remains SSE2 when SSSE3 heuristic fails.

### `sources/multimedia/ffmpeg/libavcodec/x86/lossless_videodsp.asm`
- **Purpose:** Lossless video decode helpers: median/left/gradient predictors and byte-add operations (8-bit and int16 variants).
- **Important symbols/config:** `add_median_pred`, `add_left_pred_unaligned`, `add_left_pred_int16_unaligned`, `add_bytes`, `add_gradient_pred`; AVX2 lane handling.
- **Dependencies:** `x86util.asm`; many shuffle masks in rodata.
- **Integration role:** Predictor reconstruction primitives used by lossless video decoders.
- **Risks:** Prefix-sum style predictor kernels are fragile; lane-crossing behavior differs in AVX2 and must preserve continuity.
- **Study notes:** Pay attention to how “left” state is extracted at end of loops.

### `sources/multimedia/ffmpeg/libavcodec/x86/lossless_videodsp_init.c`
- **Purpose:** Dispatch for lossless video decode DSP context.
- **Important symbols/config:** SSE2 sets `add_bytes`/`add_median_pred`; SSSE3 adds left/int16/gradient predictors; AVX2_FAST overrides `add_bytes`, `add_left_pred`, `add_gradient_pred`.
- **Dependencies:** CPU flags, asm symbols.
- **Integration role:** Runtime selection layer for predictor/accumulation kernels.
- **Risks:** AVX2 does not override `add_left_pred_int16`; mixed ISA set is expected.
- **Study notes:** Useful map when benchmarking per-function speedups.

### `sources/multimedia/ffmpeg/libavcodec/x86/lossless_videoencdsp.asm`
- **Purpose:** Lossless video encode-side SIMD: byte differencing, median predictor subtraction, and left-predict subtraction.
- **Important symbols/config:** macroized `diff_bytes` with aligned/unaligned loops and scalar tail, `sub_median_pred`, `sub_left_predict` (AVX).
- **Dependencies:** `x86util.asm`; constants like `pb_80`.
- **Integration role:** Produces residuals for entropy coding in lossless encoders.
- **Risks:** Multi-path tail code and alignment branches are complex; AVX left-predict depends on width modulo handling.
- **Study notes:** `diff_bytes` has reusable loop-prep/core macros worth reusing carefully for similar kernels.

### `sources/multimedia/ffmpeg/libavcodec/x86/lossless_videoencdsp_init.c`
- **Purpose:** Encoder-side lossless video DSP dispatch.
- **Important symbols/config:** SSE2 enables `sub_median_pred` + `diff_bytes`; AVX adds `sub_left_predict`; AVX2_FAST upgrades `diff_bytes`.
- **Dependencies:** CPU flags and asm exports.
- **Integration role:** Binds codec encode pipeline to SIMD residual generators.
- **Risks:** Function mix across ISAs can complicate regression analysis.
- **Study notes:** AVX path is additive, AVX2 mostly a replacement for one primitive.

### `sources/multimedia/ffmpeg/libavcodec/x86/lpc.asm`
- **Purpose:** SIMD Welch window application for LPC preprocessing (SSE2 and AVX2).
- **Important symbols/config:** `lpc_apply_welch_window`; tables `one_tab`, `seq_tab_*`, `add/dec/sub` constants; separate odd/even length flows and scalar cleanup.
- **Dependencies:** `x86util.asm`; AVX2 FMA usage via `fnmaddpd` when available through cpuflag branch.
- **Integration role:** Prepares weighted samples for autocorrelation in LPC analysis.
- **Risks:** Many length-dependent branches (`len=0/1/2`, odd/even, scalar tail) make boundary bugs likely.
- **Study notes:** Validate with short lengths first; odd-path includes explicit center zeroing.

### `sources/multimedia/ffmpeg/libavcodec/x86/lpc_init.c`
- **Purpose:** LPC x86 init for Welch window and optional inline autocorrelation.
- **Important symbols/config:** `ff_lpc_apply_welch_window_sse2/avx2`; inline `lpc_compute_autocorr_sse2` gated by `HAVE_SSE2_INLINE` and `INLINE_SSE2_SLOW`.
- **Dependencies:** CPU flags, inline asm capability macros, external const `pd_1`.
- **Integration role:** Selects preprocessing and autocorr implementations for LPCContext.
- **Risks:** Inline asm path is toolchain-sensitive and only compiled in specific builds.
- **Study notes:** AVX2 overrides only Welch window function, not inline autocorr path.

### `sources/multimedia/ffmpeg/libavcodec/x86/mathops.h`
- **Purpose:** Inline x86 math primitives/macros (mostly 32-bit) used by codec codepaths.
- **Important symbols/config:** `MULL`, `MULH`, `MUL64`, `mid_pred`, `MASK_ABS`, `NEG_SSR32`, `NEG_USR32`, `COPY3_IF_LT`.
- **Dependencies:** `config.h`, `libavutil/x86/asm.h`, inline-asm availability macros.
- **Integration role:** Low-level helper layer for arithmetic-heavy C code.
- **Risks:** Arch/compiler-constraint sensitive; mostly guarded to x86-32/i686 conditions.
- **Study notes:** Treat as portability-sensitive header; small constraint changes can break builds.

### `sources/multimedia/ffmpeg/libavcodec/x86/me_cmp.asm`
- **Purpose:** SIMD motion-estimation comparison metrics: SAD/SSE/VSAD/Hadamard/hf-noise and helpers.
- **Important symbols/config:** `hadamard8_diff*`, `sse8/16`, `sad*` variants (`x2/y2/xy2/approx`), `vsad*`, `hf_noise*`, `sum_abs_dctelem`; heavy macro reuse.
- **Dependencies:** `x86util.asm`; constants `pb_1`, `pb_80`, `pw_2`; MMXEXT/SSE2/SSSE3 variants.
- **Integration role:** Core cost functions for block motion search in encoder ME.
- **Risks:** Saturating reductions (`HSUM` note about 64k saturation) can theoretically overflow extreme synthetic cases.
- **Study notes:** Different codecs may require aligned/unaligned variants (`u` suffix); do not unify blindly.

### `sources/multimedia/ffmpeg/libavcodec/x86/me_cmp_init.c`
- **Purpose:** Runtime assignment of ME comparison functions based on CPU flags, codec, and bitexact mode.
- **Important symbols/config:** `ff_me_cmp_init_x86`; NSSE wrappers `nsse16_ssse3/nsse8_ssse3`; codec-specific Snow alignment handling.
- **Dependencies:** `MECmpContext`, `MPVEncContext`, `AVCodecContext`, asm cost functions.
- **Integration role:** Final policy layer deciding which metric implementation and approximation mode to use.
- **Risks:** Bitexact flag changes `xy2` and `vsad` choices; Snow special-case must remain preserved.
- **Study notes:** Map table indices (`pix_abs[size][interp]`, `sad[]`, `vsad[]`) before editing.

### `sources/multimedia/ffmpeg/libavcodec/x86/mlpdsp.asm`
- **Purpose:** x86-64 MLP rematrix kernel with SSE4 and AVX2/BMI2 variants.
- **Important symbols/config:** `mlp_rematrix_channel`; macros `REMATRIX`, `LOOP_END`, `LOOP_SHIFT_END`, optional `SHLX` for BMI2.
- **Dependencies:** `x86util.asm`; relies on argument layout and `MAX_CHANNELS` stepping semantics.
- **Integration role:** Fast per-channel rematrixing in MLP/TrueHD decode.
- **Risks:** Complex register remapping for WIN64/UNIX64 and shift/noise modes; subtle index math (`index2`, `ausp`) is easy to regress.
- **Study notes:** Two execution modes: with/without matrix noise shift; test both when modifying.

### `sources/multimedia/ffmpeg/libavcodec/x86/mlpdsp_init.c`
- **Purpose:** MLP DSP initialization for filter/rematrix hooks.
- **Important symbols/config:** optional inline-asm `mlp_filter_channel_x86` with jump tables (`firtable`, `iirtable`); selects `mlp_rematrix_channel_{sse4,avx2_bmi2}` on x86-64.
- **Dependencies:** CPU flags, inline asm nonlocal labels support, MLPDSPContext.
- **Integration role:** Binds MLP decode core to optimized filtering/rematrixing implementations.
- **Risks:** Inline-asm jump-table filter path is highly toolchain/platform dependent.
- **Study notes:** Rematrix selection requires both AVX2_FAST and BMI2.

### `sources/multimedia/ffmpeg/libavcodec/x86/mpeg4videodsp.c`
- **Purpose:** SSSE3 inline GMC (global motion compensation) implementation and init hook.
- **Important symbols/config:** `gmc_ssse3`; checks for unsupported cases and falls back to `ff_gmc_c`; uses `pw_0to7` and edge emulation when needed.
- **Dependencies:** CPU flags, inline asm, `ff_emulated_edge_mc_sse2` (if needed), `Mpeg4VideoDSPContext`.
- **Integration role:** Replaces generic GMC for valid parameter subsets on SSSE3 CPUs.
- **Risks:** Many constraints before SIMD path; incorrect bounds logic would cause memory issues at frame edges.
- **Study notes:** Fallback conditions are part of correctness, not only performance.

### `sources/multimedia/ffmpeg/libavcodec/x86/mpegaudiodsp.c`
- **Purpose:** x86 MP audio DSP init and glue for IMDCT36/DCT32/apply_window optimized implementations.
- **Important symbols/config:** `imdct36_blocks_*` wrappers, `ff_mpadsp_init_x86_tabs` window interleave prep, optional inline `apply_window_mp3`, `ff_four_imdct36_float_*`, `ff_dct32_float_*`.
- **Dependencies:** CPU flags, asm IMDCT/DCT functions, global MDCT window tables.
- **Integration role:** Central performance dispatch for MP3 decode transform stage.
- **Risks:** Multiple ISA override order (SSE2→SSE3→SSSE3→AVX) can change numerics slightly; table prep must match asm expectations.
- **Study notes:** Understand `switch_point`/`block_type` handling in block wrappers for short/long windows.

