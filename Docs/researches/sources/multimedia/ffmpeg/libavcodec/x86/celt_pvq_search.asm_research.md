# Research: sources/multimedia/ffmpeg/libavcodec/x86/celt_pvq_search.asm

Source group: `group-023475-60f87953c0ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/x86/Makefile`
- **Purpose:** Build manifest wiring x86 codec/DSP objects into `libavcodec`, split between C init shims and SIMD asm implementations.
- **Important symbols/config:** `OBJS-*` and `X86ASM-OBJS-*` keyed by `CONFIG_*`; architecture gate `ARCH_X86_64`; license gate `CONFIG_GPL`; CPU-specialized variants (e.g., VP9 bit-depth-specific init/asm objects).
- **Dependencies/integration:** Couples FFmpeg configure-time feature flags to compiled translation units; determines whether each `*_init.c` can assign SIMD function pointers at runtime.
- **Risks/study notes:** Duplicate-looking entries are intentional (init C + asm kernels). Mis-editing a `CONFIG_*` mapping can silently drop optimized paths.

### `sources/multimedia/ffmpeg/libavcodec/x86/aacencdsp.asm`
- **Purpose:** SSE/SSE2/AVX AAC encoder kernels for `abs_pow34` and band quantization.
- **Important symbols/config:** `float_abs_mask`; `abs_pow34`; macro `AAC_QUANTIZE_BANDS`; dual codepaths for `UNIX64` calling conventions and `mmsize` (128/256-bit).
- **Dependencies/integration:** Uses `x86util.asm` macros (`cglobal`, `INIT_XMM`, register abstractions); called via `AACEncDSPContext`.
- **Risks/study notes:** Relies on aligned/packed SIMD behavior and sign-bit tricks (`is_signed<<31`, `xorps`). Tail handling is implicit by vectorized loop size assumptions from caller.

### `sources/multimedia/ffmpeg/libavcodec/x86/aacencdsp_init.c`
- **Purpose:** Runtime CPU dispatch for AAC encoder DSP.
- **Important symbols/config:** `ff_aacenc_dsp_init_x86`; assigns `abs_pow34` and `quant_bands` with SSE/SSE2/AVX priority.
- **Dependencies/integration:** Depends on `av_get_cpu_flags()` and `EXTERNAL_*` macros; integrates with `AACEncDSPContext`.
- **Risks/study notes:** AVX overwrites SSE2 assignment when `EXTERNAL_AVX_FAST` is true; expected precedence pattern in FFmpeg.

### `sources/multimedia/ffmpeg/libavcodec/x86/aacpsdsp.asm`
- **Purpose:** SIMD kernels for MPEG-4 Parametric Stereo decode stages.
- **Important symbols/config:** `ps_add_squares`, `ps_mul_pair_single`, `ps_stereo_interpolate`, `ps_stereo_interpolate_ipdopd`, hybrid analysis/synthesis helpers, SSE/SSE3/SSE4/FMA3 variants.
- **Dependencies/integration:** Heavy macro composition (`PS_HYBRID_*`) from `x86util.asm`; called by `PSDSPContext` function pointers.
- **Risks/study notes:** Many pointer/stride transforms and stack scratch usage; correctness sensitive to data layout (`[2]`, `[32][2]`, `[38][64]`) and cpuflag-specific math paths.

### `sources/multimedia/ffmpeg/libavcodec/x86/aacpsdsp_init.c`
- **Purpose:** CPU-feature-based binding of AAC PS DSP functions.
- **Important symbols/config:** `ff_psdsp_init_x86`; staged overrides SSE → SSE3 → SSE4 → FMA3.
- **Dependencies/integration:** `PSDSPContext` slots (`add_squares`, `hybrid_analysis`, `stereo_interpolate[]`, etc.).
- **Risks/study notes:** Later feature checks intentionally replace earlier assignments; verify fallback coverage when adding new kernels.

### `sources/multimedia/ffmpeg/libavcodec/x86/ac3dsp.asm`
- **Purpose:** Core AC-3 SIMD primitives (exponent min, float→fixed24, mantissa size, exponent extraction).
- **Important symbols/config:** Constants `pf_1_24`, `pw_bap_mul*`, `pd_151`; functions with SSE2/SSSE3/AVX variants.
- **Dependencies/integration:** Uses extern tables (`ac3_bap_bits`, `pd_1`) and AC-3 math semantics.
- **Risks/study notes:** Saturation/packing logic is deliberate (notably exponent extraction comments about float inaccuracy). Length assumptions are vector-chunked.

### `sources/multimedia/ffmpeg/libavcodec/x86/ac3dsp_downmix.asm`
- **Purpose:** Generated SIMD downmix routines for AC-3 (3..6 channels to mono/stereo).
- **Important symbols/config:** Macro-generated `ac3_downmix_<in>_to_<out>` for SSE/AVX/FMA3; coefficient placement between registers vs stack.
- **Dependencies/integration:** Matrix-driven mixing from caller-provided `float **matrix`; uses FMULADD abstractions.
- **Risks/study notes:** Complex macro metaprogramming; easy to break register budgeting or stack offsets when modifying channel logic.

### `sources/multimedia/ffmpeg/libavcodec/x86/ac3dsp_init.c`
- **Purpose:** AC-3 DSP and downmix dispatcher.
- **Important symbols/config:** `ff_ac3dsp_init_x86`, `ff_ac3dsp_set_downmix_x86`; ATOM, AVX slow-path checks.
- **Dependencies/integration:** Populates `AC3DSPContext` core ops and downmix callback according to `in_channels/out_channels`.
- **Risks/study notes:** Dispatch precedence is layered; AVX/FMA3 only used when not `AV_CPU_FLAG_AVXSLOW`.

### `sources/multimedia/ffmpeg/libavcodec/x86/alacdsp.asm`
- **Purpose:** ALAC decode SIMD kernels for stereo decorrelation and extra-bit append (mono/stereo).
- **Important symbols/config:** `alac_decorrelate_stereo` (SSE4 `pmulld`), `alac_append_extra_bits_*` (SSE2 `pslld/por`).
- **Dependencies/integration:** Consumes channel-pointer arrays (`buffer[2]`, `extra_bits_buffer[2]`).
- **Risks/study notes:** In-place channel writes and left-shift-by-extra-bits assume valid range/format from caller.

### `sources/multimedia/ffmpeg/libavcodec/x86/alacdsp_init.c`
- **Purpose:** CPU dispatch for ALAC DSP context.
- **Important symbols/config:** `append_extra_bits[0/1]` on SSE2; `decorrelate_stereo` on SSE4.
- **Dependencies/integration:** `ALACDSPContext`.
- **Risks/study notes:** Mono/stereo selector is array-index based; preserving index semantics is critical.

### `sources/multimedia/ffmpeg/libavcodec/x86/apv_dsp.asm`
- **Purpose:** AVX2 transquant+inverse-transform kernel for APV decode (`ff_apv_decode_transquant_avx2`).
- **Important symbols/config:** Transform matrices (`tmatrix_row`, `tmatrix_col_even/odd`), normalization/clipping pipeline, bit-depth dependent scaling.
- **Dependencies/integration:** x86_64-only; uses shared constants `pd_1`, `pd_64`.
- **Risks/study notes:** Dense integer SIMD math with many normalization stages; bit-depth/qp shift interplay is a high-risk correctness area.

### `sources/multimedia/ffmpeg/libavcodec/x86/apv_dsp_init.c`
- **Purpose:** x86_64 APV DSP init.
- **Important symbols/config:** `EXTERNAL_AVX2_FAST` gate for `decode_transquant`.
- **Dependencies/integration:** `APVDSPContext`.
- **Risks/study notes:** No fallback assignment here; relies on generic C path elsewhere.

### `sources/multimedia/ffmpeg/libavcodec/x86/audiodsp.asm`
- **Purpose:** Generic audio SIMD ops: int16 scalar product, int32 clipping, float clipping.
- **Important symbols/config:** `scalarproduct_int16` (SSE2/AVX2), macro `VECTOR_CLIP_INT32`, `vector_clipf`.
- **Dependencies/integration:** Uses `CLIPD`, `HADDD`, broadcast helpers from `x86util.asm`.
- **Risks/study notes:** Multiple specialized clip variants (including Atom-oriented path in init) imply microarchitecture-sensitive tuning.

### `sources/multimedia/ffmpeg/libavcodec/x86/audiodsp_init.c`
- **Purpose:** Dispatch for audio utility DSP callbacks.
- **Important symbols/config:** ATOM-specific `vector_clip_int32_int_sse2`; SSE4 override; AVX2 scalarproduct override.
- **Dependencies/integration:** `AudioDSPContext`.
- **Risks/study notes:** Function pointer order is intentional for performance; maintain precedence when adding newer ISAs.

### `sources/multimedia/ffmpeg/libavcodec/x86/blockdsp.asm`
- **Purpose:** SIMD block memory ops (`clear_block`, `clear_blocks`, `fill_block_tab_{8,16}`).
- **Important symbols/config:** SSE/AVX clearers; SSE2/AVX2 fillers via macro `FILL_BLOCK_TAB`.
- **Dependencies/integration:** Used widely in codec motion/transform pipelines.
- **Risks/study notes:** Assumes block dimensions/strides compatible with vector store strategy.

### `sources/multimedia/ffmpeg/libavcodec/x86/blockdsp_init.c`
- **Purpose:** Runtime hookup for block DSP primitives.
- **Important symbols/config:** SSE/AVX for clears; SSE2/AVX2 for fill tabs.
- **Dependencies/integration:** `BlockDSPContext`.
- **Risks/study notes:** `fill_block_tab` index mapping (`16` then `8`) must match caller convention.

### `sources/multimedia/ffmpeg/libavcodec/x86/bswapdsp.asm`
- **Purpose:** Byte-swap buffer kernel for 32-bit words.
- **Important symbols/config:** `bswap32_buf` variants (SSE2, SSSE3 `pshufb`, AVX2), aligned/unaligned loop macros.
- **Dependencies/integration:** Uses shared shuffle mask `pb_bswap32`.
- **Risks/study notes:** Tail handling differs by ISA; alignment checks are explicit and performance-sensitive.

### `sources/multimedia/ffmpeg/libavcodec/x86/bswapdsp_init.c`
- **Purpose:** Dispatch `BswapDSPContext::bswap_buf`.
- **Important symbols/config:** SSE2 baseline, SSSE3 override, AVX2 fast override.
- **Dependencies/integration:** Generic byte-order conversion utility.
- **Risks/study notes:** Straight override chain; no mixed-mode logic.

### `sources/multimedia/ffmpeg/libavcodec/x86/cabac.h`
- **Purpose:** x86 inline-asm CABAC decode helpers for H.264 entropy coding.
- **Important symbols/config:** compiler/relocation guards (`BROKEN_COMPILER`, `BROKEN_RELOCATIONS`), macros `BRANCHLESS_GET_CABAC*`, inline funcs `get_cabac_inline_x86`, bypass helpers.
- **Dependencies/integration:** Tied to `CABACContext` offsets, `ff_h264_cabac_tables`, bitstream safety macro (`UNCHECKED_BITSTREAM_READER`).
- **Risks/study notes:** Highly fragile inline asm with many compile-time branches; any ABI/compiler change can break correctness silently.

### `sources/multimedia/ffmpeg/libavcodec/x86/cavs_qpel.asm`
- **Purpose:** SSE2 CAVS quarter-pel interpolation kernels (`put`/`avg`, horizontal and vertical variants).
- **Important symbols/config:** Macros `CAVS_QPEL_H`, `CAVS_QPEL_MC02`, `CAVS_QPEL_MC03`; filter constants (`pw_4/5/7/42/64/96`).
- **Dependencies/integration:** Called through CAVS DSP pixel tables.
- **Risks/study notes:** Border/tap math and saturation behavior are codec-quality critical.

### `sources/multimedia/ffmpeg/libavcodec/x86/cavsdsp.c`
- **Purpose:** x86 CAVS DSP integration layer (IDCT add + qpel table population).
- **Important symbols/config:** `DEF_QPEL`, `QPEL_CAVS_XMM` wrappers for 8/16 widths; `ff_cavsdsp_init_x86`.
- **Dependencies/integration:** Depends on `ff_cavs_idct8_sse2`, generic pixel funcs from `fpel.h`, IDCT perm setting.
- **Risks/study notes:** Table indices (`[0][2]`, `[1][12]`, etc.) encode motion-vector fractional positions; misindexing causes visible artifacts.

### `sources/multimedia/ffmpeg/libavcodec/x86/cavsidct.asm`
- **Purpose:** SSE2 AVS/CAVS 8x8 IDCT transform (`ff_cavs_idct8_sse2`).
- **Important symbols/config:** Macro `CAVS_IDCT8_1D`; two-pass transform with transpose and rounding constants `pw_4`, `pw_64`.
- **Dependencies/integration:** Used by CAVS decoder post-processing before pixel clamp/add.
- **Risks/study notes:** Fixed-point scaling stages (`>>3`, `>>7`) and transpose ordering must remain exact.

### `sources/multimedia/ffmpeg/libavcodec/x86/celt_pvq_init.c`
- **Purpose:** Opus CELT PVQ search dispatcher.
- **Important symbols/config:** SSE2/SSE4 approximate search and AVX exact search selection.
- **Dependencies/integration:** Sets `CeltPVQ::pvq_search`.
- **Risks/study notes:** AVX exact overrides approximations; performance/quality tradeoff is explicit.

### `sources/multimedia/ffmpeg/libavcodec/x86/celt_pvq_search.asm`
- **Purpose:** SIMD PVQ search kernels for Opus encoder (`_approx` and `_exact`).
- **Important symbols/config:** `PVQ_FAST_SEARCH`, `PULSES_SEARCH`, constants for abs/sign/masks/offsets; optional PIC handling macros.
- **Dependencies/integration:** Uses stack scratch buffers (`tmpX/tmpY`) and updates output pulse vector.
- **Risks/study notes:** Complex iterative pulse add/remove loop; sensitive to vector-lane index reduction and write-forwarding considerations noted in comments.

### `sources/multimedia/ffmpeg/libavcodec/x86/cfhddsp.asm`
- **Purpose:** CFHD decoder horizontal/vertical wavelet filter kernels (SSE2), with clip10/clip12 variants.
- **Important symbols/config:** `CFHD_HORIZ_FILTER` macro instantiations; constants `factor_*`, clip bounds `pw_1023/4095`.
- **Dependencies/integration:** Targets int16 low/high bands and output planes.
- **Risks/study notes:** Many scalar edge cases plus SIMD middle loops; boundary formula correctness is critical.

### `sources/multimedia/ffmpeg/libavcodec/x86/cfhddsp_init.c`
- **Purpose:** Initialize CFHD decode DSP function pointers.
- **Important symbols/config:** `horiz_filter`, `vert_filter`, conditional `horiz_filter_clip` by depth and `bayer`.
- **Dependencies/integration:** `CFHDDSPContext`.
- **Risks/study notes:** Clip function intentionally disabled for Bayer; depth gating must stay aligned with codec bit-depth handling.

### `sources/multimedia/ffmpeg/libavcodec/x86/cfhdencdsp.asm`
- **Purpose:** CFHD encoder horizontal/vertical filter SIMD kernels (x86_64 SSE2).
- **Important symbols/config:** `cfhdenc_horiz_filter`, `cfhdenc_vert_filter`; filter coefficient constants `pw_p1_n1`, `pw_p5_n11`, etc.
- **Dependencies/integration:** Produces low/high subbands for encoder pipeline.
- **Risks/study notes:** Uses extensive packed arithmetic and stride math; only built for 64-bit path here.

### `sources/multimedia/ffmpeg/libavcodec/x86/cfhdencdsp_init.c`
- **Purpose:** Dispatcher for CFHD encoder DSP.
- **Important symbols/config:** x86_64 + SSE2 gate for horiz/vert filter assignments.
- **Dependencies/integration:** `CFHDEncDSPContext`.
- **Risks/study notes:** No 32-bit SIMD path; fallback must exist in generic C.

### `sources/multimedia/ffmpeg/libavcodec/x86/constants.c`
- **Purpose:** Centralized aligned SIMD constant definitions shared by many x86 codec kernels.
- **Important symbols/config:** Families `ff_pw_*`, `ff_pb_*`, `ff_ps_neg`, `ff_pd_*` with explicit 16/32-byte alignment.
- **Dependencies/integration:** Declared in `constants.h`, referenced from asm via `cextern`.
- **Risks/study notes:** Alignment/size must match asm expectations exactly; symbol renames ripple broadly.

### `sources/multimedia/ffmpeg/libavcodec/x86/constants.h`
- **Purpose:** External declarations for shared x86 SIMD constants.
- **Important symbols/config:** `extern` declarations grouped by word/byte/dword/float-sign constants.
- **Dependencies/integration:** Included by C and asm-adjacent C glue needing symbol visibility.
- **Risks/study notes:** Declaration type mismatches with `constants.c` would be hard-to-debug ABI issues.

### `sources/multimedia/ffmpeg/libavcodec/x86/dcadsp.asm`
- **Purpose:** DCA (DTS) LFE FIR float kernels with SSE2/SSE3/AVX/FMA3 variants.
- **Important symbols/config:** `lfe_fir0_float`, `lfe_fir1_float`; `FMA3_OFFSET` tuning; dual-block inner-loop math.
- **Dependencies/integration:** Consumes integer LFE samples + float coeffs, writes PCM float blocks.
- **Risks/study notes:** Multiple ISA-specific accumulation orders may have tiny numeric differences; loop geometry tied to block size assumptions.

### `sources/multimedia/ffmpeg/libavcodec/x86/dcadsp_init.c`
- **Purpose:** DCA DSP function pointer setup for FIR variants.
- **Important symbols/config:** separate dispatch for `lfe_fir_float[0/1]`; AVX and FMA3 overrides.
- **Dependencies/integration:** `DCADSPContext`.
- **Risks/study notes:** Only FIR0 gets FMA3 override in this file; intentional asymmetry.

### `sources/multimedia/ffmpeg/libavcodec/x86/dct32.asm`
- **Purpose:** Optimized 32-point DCT transform (SSE2/AVX), used in audio paths.
- **Important symbols/config:** `ff_dct32_float` with staged butterfly passes, scalar final permutation (`PASS6_AND_PERMUTE`).
- **Dependencies/integration:** Uses large cosine tables `ps_cos_vec`; relies heavily on macroized shuffles/transposes.
- **Risks/study notes:** Mixed SIMD+scalar tail pass is complex; high maintenance risk if altering pass order.

### `sources/multimedia/ffmpeg/libavcodec/x86/dirac_dwt.asm`
- **Purpose:** SIMD inverse DWT compose steps for Dirac wavelet types.
- **Important symbols/config:** compose macros (`COMPOSE_53iL0`, `COMPOSE_DD97iH0`), vertical/horizontal instantiations, edge extension logic.
- **Dependencies/integration:** Functions mapped by DWT type in init C wrapper.
- **Risks/study notes:** Boundary extension and leftover handling are key correctness points; SIMD covers aligned part only.

### `sources/multimedia/ffmpeg/libavcodec/x86/dirac_dwt_init.c`
- **Purpose:** C wrappers + runtime binding of Dirac DWT compose functions with scalar tail fallback.
- **Important symbols/config:** `COMPOSE_VERTICAL` macro-generated wrappers; `ff_spatial_idwt_init_x86` switch by `dwt_type`.
- **Dependencies/integration:** Bridges uint8_t buffer API to int16 SIMD kernels; requires SSE2, optional SSSE3 horizontal DD9/7.
- **Risks/study notes:** Wrapper loops for non-aligned widths are critical for correctness outside SIMD-aligned region.

### `sources/multimedia/ffmpeg/libavcodec/x86/diracdsp.asm`
- **Purpose:** Dirac decoder SIMD pixel/filter/dequant/OBMC kernels.
- **Important symbols/config:** `dirac_hpel_filter_{h,v}`, `put/add_rect_clamped`, `add_dirac_obmc*`, `dequant_subband_32`, 10-bit signed rect path.
- **Dependencies/integration:** Uses shared constants and pixel helper macros; feeds Dirac reconstruction pipeline.
- **Risks/study notes:** Mix of 8-bit and 10-bit paths; correct clipping/offset conversion is essential.

### `sources/multimedia/ffmpeg/libavcodec/x86/diracdsp_init.c`
- **Purpose:** Dispatch table population for Dirac DSP context.
- **Important symbols/config:** SSE2 sets hpel/rect/obmc/pixel ops; SSE4 adds dequant and 10-bit put path.
- **Dependencies/integration:** `DiracDSPContext` function arrays/tables.
- **Risks/study notes:** Macro-generated wrappers (`HPEL_FILTER`, `DIRAC_PIXOP`) hide control flow; verify table slot semantics when editing.

### `sources/multimedia/ffmpeg/libavcodec/x86/dnxhdenc.asm`
- **Purpose:** SSE2 helper `get_pixels_8x4_sym` for DNxHD/VC3 encoder.
- **Important symbols/config:** Loads 8x4 luma into 8x8 symmetric block layout.
- **Dependencies/integration:** Called by encoder motion/transform prep.
- **Risks/study notes:** Assumes 8-bit source and specific block mirroring pattern.

### `sources/multimedia/ffmpeg/libavcodec/x86/dnxhdenc_init.c`
- **Purpose:** DNxHD encoder x86 init.
- **Important symbols/config:** Enables SSE2 `get_pixels_8x4_sym` only for 8-bit profiles (`cid_table->bit_depth == 8`).
- **Dependencies/integration:** `DNXHDEncContext`.
- **Risks/study notes:** Bit-depth guard avoids wrong-path use on high bit-depth modes.

### `sources/multimedia/ffmpeg/libavcodec/x86/exrdsp.asm`
- **Purpose:** EXR decode SIMD kernels for pixel reorder and predictor undo.
- **Important symbols/config:** `reorder_pixels` (SSE2/AVX2), `predictor` (SSSE3/AVX/AVX2), constants `pb_15`, `pb_80`.
- **Dependencies/integration:** Works on packed scanline buffers.
- **Risks/study notes:** Predictor is byte-wise cumulative transform; state carry across vector blocks is subtle.

### `sources/multimedia/ffmpeg/libavcodec/x86/exrdsp_init.c`
- **Purpose:** EXR DSP function dispatch.
- **Important symbols/config:** SSE2 reorder baseline; SSSE3/AVX predictor; AVX2 fast override for both.
- **Dependencies/integration:** `ExrDSPContext`.
- **Risks/study notes:** AVX2 path replaces both ops, so regression testing should include mixed CPU feature sets.

### `sources/multimedia/ffmpeg/libavcodec/x86/fdct.c`
- **Purpose:** Inline-asm SSE2 forward DCT implementation (`ff_fdct_sse2`) for 8x8 blocks.
- **Important symbols/config:** Many fixed-point tables (`fdct_tg_all_16`, `tab_frw_01234567_sse2`), shift/round constants, `fdct_col_sse2` + `fdct_row_sse2`.
- **Dependencies/integration:** Enabled only when `HAVE_SSE2_INLINE`; used via FDCTDSP init.
- **Risks/study notes:** Very compiler/ABI-sensitive inline asm; constants and shift values tightly coupled to algorithm precision.

### `sources/multimedia/ffmpeg/libavcodec/x86/fdct.h`
- **Purpose:** Declaration for `ff_fdct_sse2`.
- **Important symbols/config:** Minimal header exposing the SSE2 FDCT entrypoint.
- **Dependencies/integration:** Included by `fdctdsp_init.c`.
- **Risks/study notes:** Simple interface, low risk.

### `sources/multimedia/ffmpeg/libavcodec/x86/fdctdsp_init.c`
- **Purpose:** Conditional hookup of SSE2 inline FDCT into `FDCTDSPContext`.
- **Important symbols/config:** Requires `HAVE_SSE2_INLINE`, non-high-bit-depth, and DCT algorithm preference (`AUTO` or `MMX`).
- **Dependencies/integration:** Uses `AVCodecContext::dct_algo` and `INLINE_SSE2(cpu_flags)`.
- **Risks/study notes:** Conservative gating means SIMD path may be intentionally skipped in many configurations.

### `sources/multimedia/ffmpeg/libavcodec/x86/flac_dsp_gpl.asm`
- **Purpose:** GPL-only FLAC encoder LPC routine (`flac_enc_lpc_16_sse4`).
- **Important symbols/config:** SSE4 implementation, partially unrolled copy/setup, assumes max LPC order 32.
- **Dependencies/integration:** Exposed only when GPL is enabled.
- **Risks/study notes:** Licensing boundary is important; this file must not leak into LGPL-only builds.

### `sources/multimedia/ffmpeg/libavcodec/x86/flacdsp.asm`
- **Purpose:** FLAC decode SIMD kernels: LPC restore, wasted-bits handling, stereo decorrelation, multichannel independent decorrelation.
- **Important symbols/config:** `flac_lpc_{16,32}`, `flac_wasted_{32,33}`, `flac_decorrelate_*`; ISA variants include SSE2/SSE4/SSSE3/AVX/XOP.
- **Dependencies/integration:** Handles both S16 and S32 sample formats and channel-count-specific transforms.
- **Risks/study notes:** Macro combinatorics are high; channel/format-specific transpose logic is easy to regress.

### `sources/multimedia/ffmpeg/libavcodec/x86/flacdsp_init.c`
- **Purpose:** FLAC decode DSP dispatcher.
- **Important symbols/config:** Chooses functions by CPU flags, sample format, and channel count; includes XOP-specific LPC override.
- **Dependencies/integration:** Initializes `FLACDSPContext` function arrays (`decorrelate[]`, `lpc*`, `wasted*`).
- **Risks/study notes:** Dispatch matrix is dense; unsupported channel/format combos fall back to generic code paths.

### `sources/multimedia/ffmpeg/libavcodec/x86/flacencdsp_init.c`
- **Purpose:** FLAC encoder DSP init for x86.
- **Important symbols/config:** Under `CONFIG_GPL`, SSE4 assigns `lpc16_encode`.
- **Dependencies/integration:** `FLACEncDSPContext`.
- **Risks/study notes:** Double GPL guards (`#if CONFIG_GPL` and runtime block) reinforce licensing separation.

### `sources/multimedia/ffmpeg/libavcodec/x86/fmtconvert.asm`
- **Purpose:** SIMD int32→float conversion with scalar multiplier or per-8-sample multiplier array.
- **Important symbols/config:** `int32_to_float_fmul_scalar`, `int32_to_float_fmul_array8` (SSE2).
- **Dependencies/integration:** Uses calling-convention branches (`UNIX64`, `WIN64`, x86_32).
- **Risks/study notes:** Tail behavior assumes length in vector-friendly units from caller context.

### `sources/multimedia/ffmpeg/libavcodec/x86/fmtconvert_init.c`
- **Purpose:** Dispatcher for format-conversion SIMD functions.
- **Important symbols/config:** SSE2 assigns both scalar and array multiplier paths.
- **Dependencies/integration:** `FmtConvertContext`.
- **Risks/study notes:** No higher-ISA override here; SSE2 path is the top optimized path in this unit.

