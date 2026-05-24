# Research: sources/multimedia/ffmpeg/tests/checkasm/mpegvideo_unquantize.c

Source group: `group-023631-c82f291421e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/checkasm/hevc_pel.c`
- **Purpose:** Validates HEVC interpolation DSP (`qpel`/`epel`) variants: base, uni, weighted-uni, bi, weighted-bi across block sizes and bit depths.
- **Key symbols/config:** `sizes[]`, `weights[]`, `denoms[]`, `offsets[]`, `SIZEOF_PIXEL`, `BUF_SIZE`, `SRC_EXTRA`; `SRC_EXTRA=8` for qpel (negative source reads), then reset to `0` for epel.
- **Dependencies:** `HEVCDSPContext`, `ff_hevc_dsp_init`, `checkasm` call/ref/bench helpers, `PIXEL_RECT`/alignment macros.
- **Integration role:** Architecture SIMD correctness/perf gate for function tables like `put_hevc_qpel[_uni/_uni_w/_bi/_bi_w]` and `put_hevc_epel[...]`.
- **Risks/study notes:** Only tests `(mx,my)` classes via `i,j in {0,1}` (pel/h/v/hv buckets), not full fractional coordinate space; FIXME on `SRC_EXTRA` suggests possible over-read sensitivity worth auditing.

### `sources/multimedia/ffmpeg/tests/checkasm/hevc_pred.c`
- **Purpose:** Tests HEVC intra prediction primitives (DC, planar, angular) plus reference filters (`3tap`, `strong`) for bit depths 8/10.
- **Key symbols/config:** `PRED_SIZE=128`, negative indexing support (`top[-1]`, `left[-1]`, writes from `-4`), angular mode sweep `2..34` with category labels.
- **Dependencies:** `HEVCPredContext`, `ff_hevc_pred_init`, `checkasm`, `mem_internal` aligned buffers.
- **Integration role:** Verifies optimized intra-pred/ref-filter kernels against C reference and benches them with representative mode/size coverage.
- **Risks/study notes:** Bit depth 12 is not covered here; tolerance is strict `memcmp`, so buffer setup around negative indices is critical and deliberately engineered.

### `sources/multimedia/ffmpeg/tests/checkasm/hevc_sao.c`
- **Purpose:** Verifies HEVC SAO band and edge filters for block sizes 8..64.
- **Key symbols/config:** `PIXEL_STRIDE`, `BUF_SIZE`, `OFFSET_THRESH`, `OFFSET_LENGTH=5`, `sao_size[]`; width sweep per size from previous+4.
- **Dependencies:** `HEVCDSPContext`, `ff_hevc_dsp_init`, `sao_band_filter[]`, `sao_edge_filter[]`.
- **Integration role:** Ensures SIMD SAO implementations match reference output with padded/aligned checks.
- **Risks/study notes:** `offset_val` randomization is non-negative (`rnd()%max_offset`), so negative SAO offsets are under-tested.

### `sources/multimedia/ffmpeg/tests/checkasm/hpeldsp.c`
- **Purpose:** Tests MPEG-style half-pel motion compensation tables (`put/avg/no_rnd`) in `HpelDSPContext`.
- **Key symbols/config:** randomized misalignment, random positive/negative stride, fixed saved heights per case for stable benchmarking.
- **Dependencies:** `ff_hpeldsp_init`, `AV_CODEC_FLAG_BITEXACT`, MMX `declare_func_emms`.
- **Integration role:** Regression/perf guard for ISA-specific hpel kernels across block sizes and interpolation modes.
- **Risks/study notes:** Height constraints are synthetic (multiples depending on block size); useful for SIMD validity but not exhaustive codec-path semantics.

### `sources/multimedia/ffmpeg/tests/checkasm/huffyuvdsp.c`
- **Purpose:** Tests Huffyuv decode DSP: `add_int16` and `add_hfyu_left_pred_bgr32`.
- **Key symbols/config:** dynamic random width test and fixed width `16*128` perf case; stateful `left[4]` validation for BGR32 predictor.
- **Dependencies:** `HuffYUVDSPContext`, `ff_huffyuvdsp_init`, `AV_PIX_FMT_YUV422P`.
- **Integration role:** Ensures optimized predictor/add kernels are bitexact vs reference.
- **Risks/study notes:** Heap allocation failure calls `fail()` but continues local flow; fine for checkasm but not a reusable API pattern.

### `sources/multimedia/ffmpeg/tests/checkasm/huffyuvencdsp.c`
- **Purpose:** Tests encoder-side Huffyuv median predictor subtraction (`sub_hfyu_median_pred_int16`).
- **Key symbols/config:** tests bpp `9` and `16`; both aligned and unaligned widths; verifies updated `left`/`left_top` state and output buffer.
- **Dependencies:** `HuffYUVEncDSPContext`, `ff_huffyuvencdsp_init`, `av_cpu_max_align`.
- **Integration role:** Protects SIMD encoder predictor correctness across alignment-sensitive paths.
- **Risks/study notes:** Width is initialized once (static) for benchmark stability, reducing per-run randomness.

### `sources/multimedia/ffmpeg/tests/checkasm/idctdsp.c`
- **Purpose:** Validates IDCT pixel-clamping ops: `add_pixels_clamped`, `put_pixels_clamped`, `put_signed_pixels_clamped`.
- **Key symbols/config:** destination has guard borders (row/column padding) to expose overwrite/overread side effects.
- **Dependencies:** `IDCTDSPContext`, `ff_idctdsp_init`, `AVCodecContext`.
- **Integration role:** Bitexactness + memory-safety-oriented harness for core block output functions.
- **Risks/study notes:** Function pointer type declaration in local cast is terse and easy to misread; test intent is correct.

### `sources/multimedia/ffmpeg/tests/checkasm/jpeg2000dsp.c`
- **Purpose:** Tests JPEG2000 MCT decode paths: integer RCT (`FF_DWT53`) and float ICT (`FF_DWT97`).
- **Key symbols/config:** `BUF_SIZE=512`; strict `memcmp` for int path, epsilon-based float compare (`1e-5`) for ICT.
- **Dependencies:** `Jpeg2000DSPContext`, `ff_jpeg2000dsp_init`.
- **Integration role:** Ensures transform kernels used by JPEG2000 decode remain SIMD-correct.
- **Risks/study notes:** Float randomization scales from RNG range; good broad stress but not distribution-matched to real coefficients.

### `sources/multimedia/ffmpeg/tests/checkasm/llauddsp.c`
- **Purpose:** Verifies lossless audio DSP scalarproduct+multiply-add routines (`int16` and `int32` coefficient variants).
- **Key symbols/config:** fixed `BUF_SIZE=1088` (16-multiple), compares both returned scalar and mutated destination.
- **Dependencies:** `LLAudDSPContext`, `ff_llauddsp_init`.
- **Integration role:** Protects optimized inner loops heavily used in lossless audio decode.
- **Risks/study notes:** Random full-range inputs may hit overflow-prone zones; useful stress but may differ from codec-typical ranges.

### `sources/multimedia/ffmpeg/tests/checkasm/lls.c`
- **Purpose:** Tests low-level linear least squares model kernels: covariance update and evaluation.
- **Key symbols/config:** Gaussian random input via `av_bmg_get`; count set `{8,12,MAX_VARS}`; epsilon tied to `DBL_EPSILON` (plus floor in evaluate).
- **Dependencies:** `libavutil/lls.h`, `LLSModel` function pointers.
- **Integration role:** Validates numerical consistency of optimized LLS math primitives.
- **Risks/study notes:** `evaluate` uses a relatively loose absolute floor (`0.2`), so small regressions may pass.

### `sources/multimedia/ffmpeg/tests/checkasm/llviddsp.c`
- **Purpose:** Tests lossless video decode predictors/adders (`add_bytes`, median/left/gradient, 16-bit left predictor).
- **Key symbols/config:** width fixed once per run for benchmark consistency; validates both output bytes and state accumulators.
- **Dependencies:** `LLVidDSPContext`, `ff_llviddsp_init`.
- **Integration role:** Guards SIMD predictor parity for lossless video decode.
- **Risks/study notes:** In `check_add_left_pred_16`, `memcmp(..., width)` compares bytes not `width*sizeof(uint16_t)`, which can under-detect mismatches.

### `sources/multimedia/ffmpeg/tests/checkasm/llvidencdsp.c`
- **Purpose:** Tests lossless video encoder DSP (`diff_bytes`, `sub_median_pred`, `sub_left_predict`).
- **Key symbols/config:** uses multiple `(w,h,stride)` plane shapes, misalignment case (`+15`) for median predictor.
- **Dependencies:** `LLVidEncDSPContext`, `ff_llvidencdsp_init`.
- **Integration role:** Ensures encoder-side SIMD predictors/diff ops remain bitexact.
- **Risks/study notes:** Good stride/shape variety; no explicit negative-stride scenarios here.

### `sources/multimedia/ffmpeg/tests/checkasm/lpc.c`
- **Purpose:** Validates LPC helper kernels: Welch window application and autocorrelation computation.
- **Key symbols/config:** floating tolerance `EPS=0.005` scaled by `len` for autocorr; tests even/odd lengths (odd autocorr skipped on x86).
- **Dependencies:** `LPCContext`, `ff_lpc_init/end`, `MAX_LPC_ORDER`.
- **Integration role:** Protects optimized DSP used by predictive audio coding paths.
- **Risks/study notes:** Architecture-conditional odd-length exclusion can hide x86-only odd-size issues.

### `sources/multimedia/ffmpeg/tests/checkasm/motion.c`
- **Purpose:** Tests motion estimation compare functions (`pix_abs` table and 1D cmp arrays like `sad/sse/vsad/...`).
- **Key symbols/config:** 64x64 source planes, random positions/heights, look-ahead safety margin `17`.
- **Dependencies:** `MECmpContext`, `ff_me_cmp_init`, `AV_CODEC_FLAG_BITEXACT`.
- **Integration role:** Core validation for ME scoring kernels used in multiple encoders.
- **Risks/study notes:** Iteration count is modest (`16`), so rare edge mismatches may evade one run.

### `sources/multimedia/ffmpeg/tests/checkasm/mpeg4videodsp.c`
- **Purpose:** Tests MPEG-4 GMC warp function (`gmc`) including edge-emulation paths.
- **Key symbols/config:** randomized affine deltas (`dxx/dxy/dyx/dyy`), optional negative stride, controlled fullpel/fractional offsets.
- **Dependencies:** `Mpeg4VideoDSPContext`, `ff_mpeg4videodsp_init`, motion helper math.
- **Integration role:** Verifies complex geometric compensation SIMD paths vs reference.
- **Risks/study notes:** Parameter generation is careful to keep buffers valid; great for safety, but may under-sample extreme affine distortions.

### `sources/multimedia/ffmpeg/tests/checkasm/mpegvideo_unquantize.c`
- **Purpose:** Tests MPEG/H.263 unquantization routines (`mpeg1/2 intra/inter`, `h263 intra/inter`) via `MPVUnquantDSPContext`.
- **Key symbols/config:** random `MPVContext`, randomized scan/permutation selection, codec-specific block initialization, static shared `qscale`/`block_last_index`.
- **Dependencies:** `mpegvideo*` internals, IDCT scantable init, `ff_mpv_unquantize_init`.
- **Integration role:** High-value regression coverage for entropy/dequant pipeline primitives.
- **Risks/study notes:** Static reuse improves benchmark stability but narrows run-to-run coverage; full-struct `memcmp` is strict and can be brittle if unrelated fields change.

### `sources/multimedia/ffmpeg/tests/checkasm/mpegvideoencdsp.c`
- **Purpose:** Tests encoder DSP blocks: `denoise_dct`, `pix_sum`, `pix_norm1`, `draw_edges`, `add_8x8basis`.
- **Key symbols/config:** includes negative-stride cases for pixel stats and varied line widths for edge drawing.
- **Dependencies:** `MpegvideoEncDSPContext`, `ff_mpegvideoencdsp_init`.
- **Integration role:** Protects hot-path encoder primitives and boundary handling behavior.
- **Risks/study notes:** Input ranges for `add_8x8basis` are heuristic (`FIXME` comment), so real-world extremal behavior may differ.

### `sources/multimedia/ffmpeg/tests/checkasm/opusdsp.c`
- **Purpose:** Validates Opus DSP `postfilter` and `deemphasis`.
- **Key symbols/config:** postfilter tested at periods `15`, `512`, `1022`; fixed stable gains; float epsilon `0.005`.
- **Dependencies:** `OpusDSP`, `ff_opus_dsp_init`, `ff_opus_deemph_weights`.
- **Integration role:** Ensures SIMD audio post-processing matches scalar reference.
- **Risks/study notes:** Postfilter is numerically unstable for arbitrary taps, hence constrained gain set; good targeted realism.

### `sources/multimedia/ffmpeg/tests/checkasm/pixblockdsp.c`
- **Purpose:** Tests `get_pixels` and `diff_pixels` (aligned/unaligned variants).
- **Key symbols/config:** macro-driven repeated offset scenarios (`BUF_UNITS`), verifies both source immutability and destination match.
- **Dependencies:** `PixblockDSPContext`, `ff_pixblockdsp_init`.
- **Integration role:** Checks low-level 8x8 block extraction/diff primitives used by codecs.
- **Risks/study notes:** Coverage is 8-bit only (`init(...,8)`).

### `sources/multimedia/ffmpeg/tests/checkasm/pixelutils.c`
- **Purpose:** Tests SAD function selection/execution from `av_pixelutils_get_sad_fn`.
- **Key symbols/config:** dimensions `2^1..2^5`, alignment modes `{0,1,2}`, random (possibly negative) strides.
- **Dependencies:** `libavutil/pixelutils.h`, checkasm harness.
- **Integration role:** Validates generic utility SAD kernels used outside codec-specific DSP contexts.
- **Risks/study notes:** Buffer initialized once (`inited`) to reduce overhead; functional coverage still broad via stride/offset variation.

### `sources/multimedia/ffmpeg/tests/checkasm/png.c`
- **Purpose:** Tests PNG DSP row filters: `add_bytes_l2` and `add_paeth_prediction`.
- **Key symbols/config:** multiple widths (`15`, `2043`, `4096`); paeth tested with `bpp={3,4,6,8}` and intentional pre-offset for `-bpp` reads.
- **Dependencies:** `PNGDSPContext`, `ff_pngdsp_init`.
- **Integration role:** Protects SIMD PNG unfilter operations used in decode.
- **Risks/study notes:** Explicit workaround for known asm behavior (bpp 3/6 tail bytes) mirrors caller contract; test validates integration semantics, not standalone full-write behavior.

### `sources/multimedia/ffmpeg/tests/checkasm/qpeldsp.c`
- **Purpose:** Tests MPEG-4 Qpel DSP tables (`put/avg/put_no_rnd`) in `QpelDSPContext`.
- **Key symbols/config:** randomized stride, misalignment, optional negative stride; checks source unchanged and destination parity.
- **Dependencies:** `ff_qpeldsp_init`, MMXEXT `declare_func_emms`.
- **Integration role:** ISA regression/perf guard for quarter-pel MC primitives.
- **Risks/study notes:** Limited to 16x16 and 8x8 table sets (`j<2`), matching context layout.

### `sources/multimedia/ffmpeg/tests/checkasm/rv34dsp.c`
- **Purpose:** Tests RV34 transform/idct primitives: `rv34_inv_transform_dc`, `rv34_idct_dc_add`, `rv34_idct_add`.
- **Key symbols/config:** includes variable stride (possibly negative) and signed 10-bit random coeff generation.
- **Dependencies:** `RV34DSPContext`, `ff_rv34dsp_init`.
- **Integration role:** Validates RealVideo 3/4 decode hot DSP kernels.
- **Risks/study notes:** Small fixed block sizes make this focused; useful to pair with broader decode integration tests.

### `sources/multimedia/ffmpeg/tests/checkasm/rv40dsp.c`
- **Purpose:** Tests RV40 chroma MC put/avg tables for two block sizes.
- **Key symbols/config:** macro `CHECK_CHROMA_MC`, random non-zero subpel `mx/my` in `1..7`.
- **Dependencies:** `ff_rv40dsp_init`, `RV34DSPContext`; includes `libavcodec/rv40dsp.c` directly.
- **Integration role:** Ensures RV40 chroma interpolation SIMD correctness.
- **Risks/study notes:** Direct `.c` include is atypical and increases coupling to implementation internals.

### `sources/multimedia/ffmpeg/tests/checkasm/sbcdsp.c`
- **Purpose:** Tests SBC analysis filterbank (`sbc_analyze_4/8`) and scalefactor calculation.
- **Key symbols/config:** uses canonical SBC SIMD const tables for analyze (prevents overflow artifacts), variable blocks/channels/subbands.
- **Dependencies:** `SBCDSPContext`, `ff_sbcdsp_init`, `sbcdsp_data` constants.
- **Integration role:** Guards key Bluetooth SBC encode/decode math primitives.
- **Risks/study notes:** `check_sbc_calc_scalefactors` has an early `return` if a variant missing, which may skip remaining combinations.

### `sources/multimedia/ffmpeg/tests/checkasm/sbrdsp.c`
- **Purpose:** Broad SBR DSP validation (QMF shuffles/deinterleave, autocorrelate, HF generation/filter/noise, sums).
- **Key symbols/config:** float comparisons with small eps (`1e-4`/derived), complex-valued buffers represented as `[N][2]`.
- **Dependencies:** `SBRDSPContext`, `ff_sbrdsp_init`, AAC/SBR types (`INTFLOAT`, `AAC_FLOAT`).
- **Integration role:** Critical regression suite for HE-AAC SBR math kernels across SIMD backends.
- **Risks/study notes:** Heavy randomized floating math can produce borderline numeric cases; tolerances seem intentionally tight.

### `sources/multimedia/ffmpeg/tests/checkasm/scene_sad.c`
- **Purpose:** Tests scene SAD kernels for depths `{8,10,12,14,15,16}`.
- **Key symbols/config:** fixed `256x256`, width halved for >8-bit to account for sample size; checks scalar `sum` equality.
- **Dependencies:** `ff_scene_sad_get_fn` from `libavfilter/scene_sad.h`.
- **Integration role:** Ensures scene-change metric primitives used by filters are SIMD-correct.
- **Risks/study notes:** Bench call uses `WIDTH` even for >8-bit width-adjusted path, but correctness call uses adjusted width.

### `sources/multimedia/ffmpeg/tests/checkasm/snowdsp.c`
- **Purpose:** Tests Snow codec `inner_add_yblock`.
- **Key symbols/config:** varying block sizes and border/non-border cases; randomized block pointer selection/order; optional negative stride.
- **Dependencies:** `SnowDWTContext`, `ff_dwt_init`, `ff_obmc_tab`.
- **Integration role:** Verifies OBMC-weighted block accumulation primitive correctness.
- **Risks/study notes:** Harness is complex and stateful; good stress on pointer math, but harder to maintain/read.

### `sources/multimedia/ffmpeg/tests/checkasm/svq1enc.c`
- **Purpose:** Tests SVQ1 encoder DSP `ssd_int8_vs_int16`.
- **Key symbols/config:** input range constrained by `MIN_VAL/MAX_VAL` to mimic expected residual amplitude domain.
- **Dependencies:** `SVQ1EncDSPContext`, `ff_svq1enc_init`.
- **Integration role:** Simple regression/perf check for one core error metric primitive.
- **Risks/study notes:** Single-function file; coverage depth depends on randomization only.

### `sources/multimedia/ffmpeg/tests/checkasm/sw_gbrp.c`
- **Purpose:** Tests swscale planar GBRP-family IO kernels (YUV->GBRP outputs; planar RGB->Y/UV/A inputs) across many formats.
- **Key symbols/config:** large format list including integer and float GBRP/GBRAP variants; filter sizes `{1,4,8,16}`; input sizes up to `512`.
- **Dependencies:** `libswscale` internals (`SwsContext`, `SwsInternal`, `ff_sws_init_scale`, per-op callbacks), pix descriptors.
- **Integration role:** Validates backend-specific swscale paths with realistic API-level contexts.
- **Risks/study notes:** Uses internal APIs, so test fragility can track swscale internals; very broad combinatorics can be runtime-heavy.

### `sources/multimedia/ffmpeg/tests/checkasm/sw_ops.c`
- **Purpose:** Comprehensive validation of swscale “ops” compiler/backends by comparing compiled backend ops against C backend reference.
- **Key symbols/config:** covers read/write, packed/fractional IO, swap, pack/unpack, clear, shift, swizzle, convert, dither, min/max, linear, scale, filter; uses synthetic `SwsOpList`.
- **Dependencies:** `libswscale/ops.h` + internals, backend registry `ff_sws_op_backends`, compiled op execution (`SwsOpExec`).
- **Integration role:** Central conformance/perf framework for new SIMD backends and op fusion logic.
- **Risks/study notes:** High complexity and broad parameter space; great coverage but harder debugging when a single check fails.

### `sources/multimedia/ffmpeg/tests/checkasm/sw_range_convert.c`
- **Purpose:** Tests swscale luma/chroma range conversion kernels to/from JPEG range for YUV444P 8/9/10/12/14/16-bit.
- **Key symbols/config:** invokes `lumConvertRange`/`chrConvertRange` with context-derived coeff/offset; endpoint checks for MPEG->JPEG mapping.
- **Dependencies:** `SwsContext`/`SwsInternal`, `ff_sws_init_scale`, pixel format descriptors.
- **Integration role:** Verifies bitexact range conversion DSP hooks used in color/range pipeline.
- **Risks/study notes:** For 16-bit path uses 32-bit packed intermediates with custom shift logic; correctness depends on matching that representation exactly.

