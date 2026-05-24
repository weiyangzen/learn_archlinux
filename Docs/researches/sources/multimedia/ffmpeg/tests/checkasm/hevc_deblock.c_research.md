# Research: sources/multimedia/ffmpeg/tests/checkasm/hevc_deblock.c

Source group: `group-023630-db9f8e4a4e11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/.gitignore`
- **Purpose:** Ignores the built `checkasm` test binary (`/checkasm`) in this directory.
- **Integration role:** Keeps local build artifacts out of source control for the checkasm test suite.
- **Risk/notes:** Minimal; only one explicit artifact is ignored.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/Makefile`
- **Purpose:** Declares all checkasm test object files and links `tests/checkasm/checkasm$(EXESUF)`.
- **Important symbols/config:** `AVCODECOBJS-*`, `AVFILTEROBJS-*`, `SWSCALEOBJS`, `AVUTILOBJS`, aggregated into `CHECKASMOBJS`; heavily gated by `CONFIG_*`, `ARCH_*`, `HAVE_*`.
- **Dependencies:** FFmpeg static libs (`$(FF_STATIC_DEP_LIBS)`) plus per-lib extras (`EXTRALIBS-avcodec`, etc.).
- **Integration role/risk:** Central build wiring for test coverage; missing entries here silently drop tests from build.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/aacencdsp.c`
- **Purpose:** Validates AAC encoder DSP funcs `abs_pow34` and `quant_bands`.
- **Symbols/config:** `AACEncDSPContext`, `ff_aacenc_dsp_init`, tables like `aac_cb_maxval`, `ROUND_TO_ZERO/ROUND_STANDARD`.
- **Dependencies:** `libavcodec/aacencdsp.h`, `aacenc_utils.h`, `aactab.h`, checkasm compare/bench helpers.
- **Risk/notes:** Float tolerance is strict (`ULP=1`) for `abs_pow34`; good target for architecture-specific numerical drift checks.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/aacpsdsp.c`
- **Purpose:** Tests AAC Parametric Stereo DSP operations (analysis/synthesis/interleave/mix).
- **Symbols/config:** `PSDSPContext`, `ff_psdsp_init`, `EPS=0.005`, `clear_less_significant_bits()` for reproducible accumulation behavior.
- **Dependencies:** `aacpsdsp.h`, `intfloat.h`, checkasm float comparators.
- **Risk/notes:** Some cases intentionally hardcode `len=32` and `i={3,5}` to match real decoder usage; coverage is realistic but narrow.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/ac3dsp.c`
- **Purpose:** Checks AC-3 DSP primitives: exponent ops, float->fixed24, butterfly sum-squares.
- **Symbols/config:** `AC3DSPContext`, `ff_ac3dsp_init`, randomized 24-bit-like generators.
- **Dependencies:** `ac3dsp.h`, `mem_internal.h`, checkasm call wrappers.
- **Risk/notes:** `memcmp(dst, dst2, BUF_SIZE)` in `check_float_to_fixed24` compares bytes, not `int32_t` elements (likely under-check).

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/aes.c`
- **Purpose:** Verifies `AVAES.crypt` for encrypt/decrypt and key sizes 128/192/256.
- **Symbols/config:** `av_aes_init`, function pointer `b.crypt`, `MAX_COUNT` block batching.
- **Dependencies:** `libavutil/aes.h` and internal AES context headers.
- **Risk/notes:** Tests both IV and non-IV path and checks IV mutation consistency; strong functional parity coverage.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/af_afir.c`
- **Purpose:** Tests audio FIR complex multiply-accumulate kernels (`fcmul_add`, `dcmul_add`).
- **Symbols/config:** `AudioFIRDSPContext`, `ff_afir_init`, Gaussian-ish random inputs via `av_bmg_get`.
- **Dependencies:** `libavfilter/af_afirdsp.h`, checkasm eps-based numeric checks.
- **Integration/risk:** Uses dynamic tolerance scaling from operand magnitudes; good for SIMD precision differences.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/alacdsp.c`
- **Purpose:** Tests ALAC stereo decorrelation and extra-bit append paths.
- **Symbols/config:** `ALACDSPContext`, `decorrelate_stereo`, `append_extra_bits[ch-1]`, channel modes mono/stereo.
- **Dependencies:** `alacdsp.h`, `mathops.h`, checkasm.
- **Risk/notes:** Uses small randomized lengths and 24-bit sign-extended data; bench call argument mix looks slightly inconsistent but correctness checks are direct.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/apv_dsp.c`
- **Purpose:** Tests APV decoder transform+dequant routine at 10-bit path.
- **Symbols/config:** `APVDSPContext`, `decode_transquant`, fixed `bit_depth=10`, `qp_shift=4`.
- **Dependencies:** `apv_dsp.h`, aligned buffers, checkasm wrappers.
- **Risk/notes:** Only one parameter regime is exercised; good smoke test, limited parameter-space coverage.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/audiodsp.c`
- **Purpose:** Covers generic audio DSP funcs: `scalarproduct_int16`, `vector_clip_int32`, `vector_clipf`.
- **Symbols/config:** `AudioDSPContext`, random bit-width shaping to avoid overflow.
- **Dependencies:** `audiodsp.h`, `intreadwrite.h`, checkasm float/int compare helpers.
- **Risk/notes:** `vector_clipf` check loops redundantly call full-array comparator each iteration (costly but functionally fine).

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/av_tx.c`
- **Purpose:** Validates transform API (`av_tx`) across FFT/MDCT types and many lengths.
- **Symbols/config:** `CHECK_TEMPLATE`, cached `tx_refs` per type/direction/length, `check_lens[]`.
- **Dependencies:** `libavutil/tx.h`, `av_tx_init/uninit`, error handling via `av_err2str`.
- **Integration/risk:** Keeps first implementation as ref baseline for later CPU variants; persistent refs cleaned at `atexit`.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/blockdsp.c`
- **Purpose:** Tests block clear and fill primitives in `BlockDSPContext`.
- **Symbols/config:** `check_clear` macro, `fill_block_tab[t]` for different block sizes/alignments.
- **Dependencies:** `blockdsp.h`, low-level randomization via aligned writes.
- **Risk/notes:** Good side-effect checks via full `memcmp` on whole buffers.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/bswapdsp.c`
- **Purpose:** Verifies byte-swap routines (`bswap_buf`, `bswap16_buf`) over varied widths/alignments.
- **Symbols/config:** `check_bswap(type)` iterates many `w` and offsets.
- **Dependencies:** `bswapdsp.h`, `intreadwrite.h`, checkasm.
- **Risk/notes:** Explicitly tests misalignment handling and source immutability.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/cavsdsp.c`
- **Purpose:** Tests CAVS qpel put/avg interpolation tables for 8x8 and 16x16 cases.
- **Symbols/config:** `CAVSDSPContext` function tables, randomized stride/dxy/dst alignment, optional stride flip.
- **Dependencies:** `cavsdsp.h`, `declare_func_emms` for MMX-state-sensitive calls.
- **Risk/notes:** Strong stress on edge addressing assumptions; useful for out-of-bounds/misalignment regressions.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/checkasm.c`
- **Purpose:** Core checkasm runner: test registry, CPU flag sweeps, benchmarking, reporting, crash handling.
- **Symbols/config:** `tests[]`, `cpus[]`, state machine (`state`), PRNG `checkasm_lfg`, perf plumbing (`bench_runs`, `PERF_START/STOP`).
- **Dependencies:** FFmpeg CPU/runtime libs, OS signal/perf APIs, architecture-specific CPU helpers.
- **Integration/risk:** Central orchestration point; adding a test requires both `tests[]` and FATE make integration (explicitly documented).

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/checkasm.h`
- **Purpose:** Public test harness API/macros for all checkasm test files.
- **Symbols/config:** `check_func`, `declare_func*`, `call_ref/call_new`, arch-specific checked-call wrappers, benchmarking macros.
- **Dependencies:** `config.h`, CPU/timer/lfg/emms helpers, platform-specific context switching (`setjmp/sigjmp/SEH`).
- **Risk/notes:** Macro-heavy and arch-conditional; subtle ABI/stack-clobber behavior is intentional for asm bug detection.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/crc.c`
- **Purpose:** Validates CRC implementations for predefined and randomized custom polynomials.
- **Symbols/config:** `check_key` keyed by table pointer, `AV_CRC_*` enum coverage, dynamic custom contexts.
- **Dependencies:** `libavutil/crc.h`, `av_crc_get_table`, `av_crc_init`.
- **Risk/notes:** Maintains linked list of unique custom tables without cleanup (acceptable in short-lived test process).

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/dcadsp.c`
- **Purpose:** Tests DTS (DCA) LFE FIR kernels: float variants and fixed variant.
- **Symbols/config:** `DCADSPContext`, coeff tables (`ff_dca_lfe_fir_*`), `EPS=0.0005`.
- **Dependencies:** `dcadsp.h`, `dcadata.h`, checkasm.
- **Risk/notes:** Inputs intentionally reduced to int16-ish to keep tighter epsilon bounds.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/diracdsp.c`
- **Purpose:** Tests Dirac OBMC accumulation functions for widths 8/16/32.
- **Symbols/config:** `DiracDSPContext.add_dirac_obmc[]`, unaligned destination testing via offset pointer.
- **Dependencies:** `diracdsp.h`, checkasm wrappers.
- **Risk/notes:** `memcmp(dst0, dst1, yblen * xblen)` appears byte-counted for `uint16_t` buffers (likely partial compare).

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/exrdsp.c`
- **Purpose:** Tests EXR `reorder_pixels` and `predictor` kernels.
- **Symbols/config:** padded buffers using `AV_INPUT_BUFFER_PADDING_SIZE`, fixed `BUF_SIZE=5120`.
- **Dependencies:** `exrdsp.h`, `defs.h`, checkasm.
- **Risk/notes:** Good for SIMD-overread-safe behavior due explicit padding initialization.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/fdctdsp.c`
- **Purpose:** Validates forward DCT implementation (`fdct`) with small tolerated error.
- **Symbols/config:** `FDCTDSPContext`, `ff_fdctdsp_init`, custom comparator allowing ±2 diff.
- **Dependencies:** `avcodec.h` for `AVCodecContext` setup, `fdctdsp.h`.
- **Risk/notes:** Tolerance-based compare reflects expected transform implementation variance.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/fixed_dsp.c`
- **Purpose:** Tests fixed-point DSP vector ops, butterflies, scalar products.
- **Symbols/config:** `AVFixedDSPContext` from `avpriv_alloc_fixed_dsp(1)`.
- **Dependencies:** `fixed_dsp.h`, `common.h`, checkasm.
- **Integration/risk:** Exercises multiple related funcs with shared randomized sources; uses strict `memcmp` for deterministic fixed-point parity.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/flacdsp.c`
- **Purpose:** Covers FLAC decorrelation, LPC reconstructors (`lpc16/32/33`), and wasted-bits restoration.
- **Symbols/config:** `FLACDSPContext`, format variants (`S16`/`S32`), multiple predictor orders.
- **Dependencies:** `flacdsp.h`, `mathops.h`, sample-format defs.
- **Risk/notes:** Broad combinatorial coverage; strict integer compares make regressions obvious.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/float_dsp.c`
- **Purpose:** Tests float/double DSP primitives with epsilon-scaled checks.
- **Symbols/config:** `AVFloatDSPContext`, many ops (`vector_fmul*`, `fmac`, `dmul`, `butterflies`, scalarproducts).
- **Dependencies:** `float_dsp.h`, `mem.h`, checkasm numeric helpers.
- **Risk/notes:** Mixed absolute eps and value-scaled eps; some constants are “arbitrary” and may need tuning for new backends.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/fmtconvert.c`
- **Purpose:** Tests int32->float conversion/multiply kernels (`*_scalar`, `*_array8`).
- **Symbols/config:** `FmtConvertContext`, variable lengths and scaling array.
- **Dependencies:** `fmtconvert.h`, `common.h`, `mem_internal.h`.
- **Risk/notes:** Uses ULP-based float compare (`max_ulp=3`), suitable for SIMD reorder/rounding differences.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/g722dsp.c`
- **Purpose:** Validates G.722 QMF application function across sliding input windows.
- **Symbols/config:** `G722DSPContext.apply_qmf`, `PREV_SAMPLES_BUF_SIZE`.
- **Dependencies:** `g722.h`, `g722dsp.h`, `mathops.h`.
- **Risk/notes:** Iterative pointer-advanced checks are good for state-free window correctness.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/h263dsp.c`
- **Purpose:** Tests H.263 horizontal/vertical loop filters.
- **Symbols/config:** `H263DSPContext`, randomized `qscale`.
- **Dependencies:** `h263dsp.h`, aligned frame buffers.
- **Risk/notes:** Bench invocation uses fixed qscale in bench path (`1`) while test path uses random value.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/h264chroma.c`
- **Purpose:** Tests H.264 chroma MC put/avg functions for 8/9/10-bit and block sizes 8/4/2.
- **Symbols/config:** `H264ChromaContext`, `SIZEOF_PIXEL`, `put_h264_chroma_pixels_tab`/`avg_*`.
- **Dependencies:** `h264chroma.h`, checkasm MMX-aware call path.
- **Risk/notes:** Systematically sweeps `(x,y)` subpel positions and bit depth; strong SIMD parity coverage.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/h264dsp.c`
- **Purpose:** Large H.264 DSP suite: IDCT variants, multi-block IDCT, dequant+IDCT, loop filters (intra/inter, chroma/luma).
- **Symbols/config:** `H264DSPContext`, bit-depth matrix (8/9/10/12/14), internal DCT generators (`dct4x4_impl`, `dct8x8_impl`).
- **Dependencies:** `h264dsp.h`, `h264data.h`, `h264idct.h`, `h264_parse.h`, checkasm image-check macros.
- **Risk/notes:** Very broad; includes alignment/stride variants and nnzc-driven block activity, making it high-value for asm regression detection.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/h264pred.c`
- **Purpose:** Tests intra prediction tables across codecs sharing H.264 predictors (H.264/VP8/RV40/SVQ3).
- **Symbols/config:** mode-name maps (`pred4x4_modes`, etc.), `codec_ids`, chroma-format and bit-depth loops.
- **Dependencies:** `h264pred.h`, `codec_id.h`, checkasm.
- **Risk/notes:** Coverage intentionally codec-conditioned; verifies many function-table entries and neighbor-availability variants.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/h264qpel.c`
- **Purpose:** Tests H.264 qpel put/avg MC tables for 8/9/10-bit and block sizes 16/8/4.
- **Symbols/config:** `H264QpelContext`, `put_h264_qpel_pixels_tab`/`avg_*`, 16 subpel positions.
- **Dependencies:** `h264qpel.h`, checkasm MMX emms path.
- **Risk/notes:** Includes negative source-offset scenario via padded source start; useful for boundary correctness.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/hevc_add_res.c`
- **Purpose:** Tests HEVC residual-add kernels over block sizes 4..32 and bit depths 8/10/12.
- **Symbols/config:** `HEVCDSPContext.add_residual[]`, overflow case injection (`res0[0]=0x8000`).
- **Dependencies:** `hevc/dsp.h`, aligned src/dst buffers.
- **Risk/notes:** `memcmp(dst0, dst1, size)` compares `size` bytes though high-bit-depth stores 2 bytes/sample; may under-check >8-bit output.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/hevc_deblock.c`
- **Purpose:** Tests HEVC deblock filters (luma/chroma, horizontal/vertical, “full” variants) across bit depths.
- **Symbols/config:** `HEVCDSPContext` filter pointers, custom random generators for strong/weak/skip luma cases.
- **Dependencies:** `hevc/dsp.h`, pixel masks by bit depth, checkasm.
- **Risk/notes:** Test-data generation is complex and branch-sensitive; study precedence-heavy expressions carefully when modifying.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/hevc_dequant.c`
- **Purpose:** Tests HEVC dequant function for 4x4..32x32 and bit depths 8/10/12.
- **Symbols/config:** `HEVCDSPContext.dequant`, signed random coefficient generation.
- **Dependencies:** `hevc/dsp.h`, aligned int16 coeff buffers.
- **Risk/notes:** Strict `memcmp` equivalence; straightforward deterministic check.

### FILE: `sources/multimedia/ffmpeg/tests/checkasm/hevc_idct.c`
- **Purpose:** Tests HEVC inverse transforms: `idct`, `idct_dc`, and 4x4 luma transform.
- **Symbols/config:** `HEVCDSPContext.idct[]`, `idct_dc[]`, `transform_4x4_luma`; loops on 8/10/12-bit.
- **Dependencies:** `hevc/dsp.h`, aligned coeff buffers, checkasm wrappers.
- **Risk/notes:** Good block-size sweep with exact integer compare; complements dequant/add_res checks in HEVC pipeline.

