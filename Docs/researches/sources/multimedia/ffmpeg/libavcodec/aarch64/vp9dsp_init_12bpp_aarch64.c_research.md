# Research: sources/multimedia/ffmpeg/libavcodec/aarch64/vp9dsp_init_12bpp_aarch64.c

Source group: `group-023412-776c08f83880`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/mpegvideoencdsp_neon.S`
- **Purpose:** AArch64 NEON kernels for MPEG encoder pixel reductions: `ff_pix_sum16_neon` (sum of 16x16 block bytes) and `ff_pix_norm1_neon`/`_dotprod` (sum of squares).
- **Key symbols/config:** `#if HAVE_DOTPROD` gates `ff_pix_norm1_neon_dotprod`; uses `ENABLE_DOTPROD`/`DISABLE_DOTPROD`.
- **Dependencies:** `libavutil/aarch64/asm.S` macros, runtime dispatch from C init layer elsewhere.
- **Integration role:** Hot inner-loop primitives for motion estimation / cost calculations in encoder paths.
- **Risks & notes:** Correctness depends on fixed block geometry (hardcoded 16 rows). Dot-product variant changes instruction requirements; fallback path must remain selected on non-dotprod CPUs.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/neon.S`
- **Purpose:** Shared macro library for AArch64 NEON, mainly clipping and matrix/transposition helpers.
- **Key symbols/config:** `clip`, `transpose_*` macro family for 4x4/4x8/8x8 layouts and element widths (`B/H`).
- **Dependencies:** Included by many `.S` files (e.g., VP8 DSP).
- **Integration role:** Reduces duplicated SIMD shuffle logic and keeps codec kernels consistent.
- **Risks & notes:** Macro misuse can silently reorder data incorrectly; validating transpose assumptions is critical when changing lane widths or block sizes.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/neontest.c`
- **Purpose:** Wrappers around public libavcodec APIs to test NEON register clobbering.
- **Key symbols/config:** `wrap(...)` and `testneonclobbers(...)` around functions like `avcodec_open2`, `avcodec_send_frame`, etc.
- **Dependencies:** `libavutil/aarch64/neontest.h`, `libavcodec/avcodec.h`.
- **Integration role:** QA/debug instrumentation to catch ABI violations in optimized assembly paths.
- **Risks & notes:** Wrapper-only test scaffold; coverage equals wrapped entrypoints, not all internal asm calls.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/opusdsp_init.c`
- **Purpose:** Runtime CPU dispatch for Opus DSP on AArch64.
- **Key symbols/config:** `ff_opus_dsp_init_aarch64`, assigns `ctx->postfilter` and `ctx->deemphasis` when `have_neon`.
- **Dependencies:** `av_get_cpu_flags()`, `have_neon()`, `libavcodec/opus/dsp.h`.
- **Integration role:** Connects generic Opus decoder pipeline to NEON implementations.
- **Risks & notes:** No finer feature gating beyond NEON; assumes NEON kernels are universally valid across AArch64 NEON-capable targets.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/opusdsp_neon.S`
- **Purpose:** NEON implementations of Opus deemphasis and postfilter stages.
- **Key symbols/config:** `ff_opus_deemphasis_neon`, `ff_opus_postfilter_neon`.
- **Dependencies:** Called via function pointers from `opusdsp_init.c`.
- **Integration role:** Audio post-processing hotpath acceleration.
- **Risks & notes:** Loop counters use `w3` length semantics (blocks of 8 / 4 floats); incorrect caller length assumptions can break tails.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/pixblockdsp_init_aarch64.c`
- **Purpose:** Initializes pixel block helper functions for codecs using `PixblockDSPContext`.
- **Key symbols/config:** Sets `get_pixels{,_unaligned}` only when `!high_bit_depth`; always sets `diff_pixels` on NEON.
- **Dependencies:** `libavcodec/pixblockdsp.h`, CPU flags.
- **Integration role:** Dispatch layer between generic code and byte-oriented 8-bit NEON kernels.
- **Risks & notes:** Explicitly avoids `get_pixels` NEON for high-bit-depth paths; important to keep bit-depth checks aligned with kernel data types.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/pixblockdsp_neon.S`
- **Purpose:** 8x8 block load/convert and block difference kernels.
- **Key symbols/config:** `ff_get_pixels_neon` (u8→u16 widen), `ff_diff_pixels_neon` (unsigned subtract widen).
- **Dependencies:** Assigned by `pixblockdsp_init_aarch64.c`.
- **Integration role:** Feeds transform/motion-estimation stages with 16-bit block buffers.
- **Risks & notes:** Hardcoded 8-row behavior; relies on caller stride validity and non-overlapping output where assumed.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/pngdsp_init.c`
- **Purpose:** PNG DSP dispatch for AArch64.
- **Key symbols/config:** Assigns `add_bytes_l2` and `add_paeth_prediction` NEON callbacks.
- **Dependencies:** `libavcodec/pngdsp.h`, CPU flags.
- **Integration role:** Hooks optimized filter reconstruction into PNG decode pipeline.
- **Risks & notes:** Feature-flag only on NEON; correctness for all `bpp` cases is delegated to asm implementation.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/pngdsp_neon.S`
- **Purpose:** NEON for PNG row reconstruction: bytewise add and Paeth predictor.
- **Key symbols/config:** `ff_png_add_bytes_l2_neon`; complex macro `add_paeth_prediction` with specialized flows for `bpp=3/4/6/8` plus scalar tail.
- **Dependencies:** Called through `PNGDSPContext`.
- **Integration role:** Performance-critical PNG unfiltering.
- **Risks & notes:** Paeth path has deliberate overwrite/tail-fix logic; boundary math (`w5/w7`) is subtle and high-risk for off-by-one regressions.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/rv40dsp_init_aarch64.c`
- **Purpose:** RV40 chroma motion-compensation dispatch to NEON.
- **Key symbols/config:** Fills put/avg chroma MC tables for 8- and 4-wide blocks.
- **Dependencies:** `RV34DSPContext`, CPU flags.
- **Integration role:** Enables optimized chroma interpolation in RealVideo decoder paths.
- **Risks & notes:** Only init file shown; correctness/perf depend on external NEON MC kernels not included here.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/sbrdsp_init_aarch64.c`
- **Purpose:** AArch64 NEON dispatch for AAC SBR DSP operations.
- **Key symbols/config:** Populates many callbacks (`sum`, QMF shuffle/deinterleave, HF generation/filter/noise).
- **Dependencies:** `libavcodec/sbrdsp.h`, NEON CPU check.
- **Integration role:** Central hookup for SBR synthesis/analysis acceleration.
- **Risks & notes:** Large callback surface increases mismatch risk if signatures or layout contracts evolve.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/sbrdsp_neon.S`
- **Purpose:** Extensive NEON implementations for SBR math and QMF dataflow.
- **Key symbols/config:** Const tables (`factors`, `phi_noise_*`), functions like `ff_sbr_sum64x5_neon`, `ff_sbr_autocorrelate_neon`, `ff_sbr_hf_apply_noise_*`.
- **Dependencies:** Uses external `ff_sbr_noise_table`; dispatched from `sbrdsp_init_aarch64.c`.
- **Integration role:** Core SIMD backend for SBR decoding pipeline.
- **Risks & notes:** Many pointer/stride assumptions and packed complex-value operations; numerical drift and lane-order bugs are key regression vectors.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/simple_idct_neon.S`
- **Purpose:** NEON implementations of simple 8x8 IDCT variants (`put`, `add`, in-place).
- **Key symbols/config:** Fixed-point constants (`Z1..Z7`, shifts), heavy macro factoring (`idct_row4_neon`, `declare_idct_col4_neon`).
- **Dependencies:** Used by codecs relying on “simple_idct” backend.
- **Integration role:** Transform stage acceleration for block-based video codecs.
- **Risks & notes:** Mixed precision/narrowing (`sqshrun`, shifts) is sensitive; tiny constant/shift changes can produce visible artifacts.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/synth_filter_init.c`
- **Purpose:** Dispatch for floating-point synthesis filter NEON implementation.
- **Key symbols/config:** Assigns `s->synth_filter_float`.
- **Dependencies:** `SynthFilterContext`, NEON CPU flag.
- **Integration role:** Enables optimized audio synthesis post-IMDCT.
- **Risks & notes:** Single-function dispatch; ABI/signature stability with `av_tx_fn` callback is key.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/synth_filter_neon.S`
- **Purpose:** NEON implementation of `ff_synth_filter_float_neon`, including IMDCT callback invocation and synthesis window accumulation.
- **Key symbols/config:** `inner_loop` macro, stack frame saves/restores, `AARCH64_SIGN_LINK_REGISTER`/`VALIDATE` usage.
- **Dependencies:** Caller passes `imdct_fn`; uses window/synth buffers with specific layout.
- **Integration role:** High-throughput audio synthesis kernel.
- **Risks & notes:** Complex pointer rotation and stack usage; easy area for subtle bugs in offset wraparound and LR integrity.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vc1dsp_init_aarch64.c`
- **Purpose:** VC-1 DSP dispatch and C wrapper for unescape helper integration.
- **Key symbols/config:** Assigns inverse transforms (normal/DC), loop filters, chroma MC, and `vc1_unescape_buffer`.
- **Dependencies:** CPU flags, `AV_RL32`, asm helper `ff_vc1_unescape_buffer_helper_neon`.
- **Integration role:** Bridge between VC-1 decoder framework and multiple NEON primitives.
- **Risks & notes:** Unescape wrapper mixes scalar and SIMD phases; correctness depends on escape-pattern boundary handling.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vc1dsp_neon.S`
- **Purpose:** Large NEON backend for VC-1: inverse transforms (8x8/8x4/4x8/4x4 + DC-only), deblocking filters, and unescape scan helper.
- **Key symbols/config:** Coeff tables `.Lcoeffs_it8/.Lcoeffs_it4/.Lcoeffs`; many filter variants by block width/orientation.
- **Dependencies:** Dispatched via `vc1dsp_init_aarch64.c`.
- **Integration role:** Main performance engine for VC-1 decode pixel-domain processing.
- **Risks & notes:** Very branch-heavy SIMD logic (especially filters/unescape); high maintenance cost and high risk of corner-case regressions with alignment/tail conditions.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/videodsp.S`
- **Purpose:** Generic AArch64 prefetch helper.
- **Key symbols/config:** `ff_prefetch_aarch64(mem, stride, h)` prefetches two rows per loop iteration.
- **Dependencies:** Hooked by `videodsp_init.c`.
- **Integration role:** Micro-optimization utility used by higher-level video DSP code.
- **Risks & notes:** Pure hinting (`prfm`), no functional effect expected; wrong loop semantics could still waste bandwidth.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/videodsp_init.c`
- **Purpose:** Dispatches `VideoDSPContext::prefetch`.
- **Key symbols/config:** Uses `have_armv8` (not just NEON) to set `ctx->prefetch`.
- **Dependencies:** `libavcodec/videodsp.h`, CPU feature detection.
- **Integration role:** Plugs architecture-specific prefetch into generic context.
- **Risks & notes:** `bpc` currently unused here; future bit-depth-specific prefetch policy would need changes.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vorbisdsp_init.c`
- **Purpose:** AArch64 dispatch for Vorbis inverse coupling.
- **Key symbols/config:** Sets `c->vorbis_inverse_coupling` on NEON.
- **Dependencies:** `libavcodec/vorbisdsp.h`, CPU flags.
- **Integration role:** Connects Vorbis decoder DSP stage to SIMD implementation.
- **Risks & notes:** Single-path optimization; any ABI or blocksize contract mismatch hits decode correctness directly.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vorbisdsp_neon.S`
- **Purpose:** NEON inverse coupling kernel for Vorbis channels (`mag`/`ang` transform).
- **Key symbols/config:** `ff_vorbis_inverse_coupling_neon`; sign-bit manipulation via XOR with `0x80000000`.
- **Dependencies:** Dispatched from `vorbisdsp_init.c`.
- **Integration role:** Audio decode hotpath acceleration.
- **Risks & notes:** Loop unrolling around `blocksize` with special-case tail (`x2-4`) is sensitive to size assumptions.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp8dsp.h`
- **Purpose:** Macro-generated declarations for VP8 NEON loop-filter and MC function families.
- **Key symbols/config:** `VP8_LF_*`, `VP8_MC`, `VP8_EPEL`, `VP8_BILIN`.
- **Dependencies:** Included by VP8 init C file and matched by asm symbol naming.
- **Integration role:** Keeps large symbol matrix consistent without manual prototypes.
- **Risks & notes:** Macro naming contracts are strict; one mismatch breaks linking silently until build stage.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp8dsp_init_aarch64.c`
- **Purpose:** Dispatch tables for VP8/VP7+8 DSP on AArch64 NEON.
- **Key symbols/config:** `ff_vp78dsp_init_aarch64` fills epel/bilinear MC matrices; `ff_vp8dsp_init_aarch64` fills IDCT, WHT, and loop-filter callbacks.
- **Dependencies:** `vp8dsp.h` macro prototypes, CPU NEON detection.
- **Integration role:** Central binding from codec logic to many NEON kernels.
- **Risks & notes:** Dense table assignments; indexing mistakes can route wrong interpolation kernel for `(x,y,size)` combinations.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp8dsp_neon.S`
- **Purpose:** Full VP8 NEON backend: WHT, IDCT(+DC variants), loop filters (vertical/horizontal, luma/chroma, inner/simple), and MC filters (epel/bilinear for 16/8/4 widths).
- **Key symbols/config:** Reuses shared transpose macros from `neon.S`; filter coeff table `subpel_filters`; macroized `vp8_loop_filter`.
- **Dependencies:** Dispatched by `vp8dsp_init_aarch64.c`; relies on macro declarations from `vp8dsp.h`.
- **Integration role:** Major performance-critical implementation for VP8 decode.
- **Risks & notes:** Large macro system and scratch-stack use in h/v combined filters; high complexity around intermediate buffers and subpel phase selection.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9dsp_init.h`
- **Purpose:** Header declaring AArch64 VP9 DSP init entry points for high bit depth.
- **Key symbols/config:** `ff_vp9dsp_init_10bpp_aarch64`, `ff_vp9dsp_init_12bpp_aarch64`.
- **Dependencies:** `libavcodec/vp9dsp.h`.
- **Integration role:** Public internal interface for VP9 AArch64 init split by BPP.
- **Risks & notes:** Small but foundational; declaration drift from template-generated definitions would break linkage.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9dsp_init_10bpp_aarch64.c`
- **Purpose:** Instantiates VP9 16bpp template for 10-bit mode.
- **Key symbols/config:** `#define BPP 10`, `#define INIT_FUNC ff_vp9dsp_init_10bpp_aarch64`, include template.
- **Dependencies:** `vp9dsp_init_16bpp_aarch64_template.c`.
- **Integration role:** Build-time specialization layer; avoids code duplication.
- **Risks & notes:** Template-driven generation means behavior changes happen indirectly via template edits.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9dsp_init_12bpp_aarch64.c`
- **Purpose:** Instantiates VP9 16bpp template for 12-bit mode.
- **Key symbols/config:** `#define BPP 12`, `#define INIT_FUNC ff_vp9dsp_init_12bpp_aarch64`.
- **Dependencies:** Same 16bpp template include mechanism.
- **Integration role:** Parallel specialization for 12-bit VP9 decode paths.
- **Risks & notes:** Same template-coupling risk as 10bpp; 10/12-bit parity testing should validate both generated variants.

