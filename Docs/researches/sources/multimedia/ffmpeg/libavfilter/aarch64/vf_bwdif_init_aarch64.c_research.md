# Research: sources/multimedia/ffmpeg/libavfilter/aarch64/vf_bwdif_init_aarch64.c

Source group: `group-023534-f86c351a9979`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/aarch64/Makefile`
- **Purpose:** AArch64 build wiring for libavfilter SIMD objects.
- **Important symbols/config:** `OBJS-$(CONFIG_*_FILTER)` adds init/dispatch C objects; `NEON-OBJS-$(CONFIG_*_FILTER)` adds NEON assembly objects for `bwdif`, `colordetect`, `nlmeans`.
- **Dependencies:** FFmpeg configure-time feature flags (`CONFIG_BWDIF_FILTER`, `CONFIG_COLORDETECT_FILTER`, `CONFIG_NLMEANS_FILTER`) and AArch64 NEON object lists.
- **Integration role:** Ensures both the runtime init code and the NEON kernels are linked only when the corresponding filter is enabled.
- **Risks:** Misconfigured `CONFIG_*` combinations can compile init stubs without the matching optimized object (or vice versa) if build rules drift.
- **Study notes:** This file is the entry point to trace which optimized symbols should exist for each filter on AArch64.

### `sources/multimedia/ffmpeg/libavfilter/aarch64/vf_bwdif_init_aarch64.c`
- **Purpose:** Runtime dispatch for BWDIF DSP on AArch64, selecting NEON implementations when valid.
- **Important symbols/config:** `ff_bwdif_init_aarch64`, helper wrappers `filter_*_helper`, NEON externs (`ff_bwdif_filter_*_neon`), C fallbacks (`ff_bwdif_filter_*_c`).
- **Dependencies:** `BWDIFDSPContext`, `av_get_cpu_flags()`, `have_neon()`, `FFALIGN`.
- **Integration role:** Binds function pointers in `BWDIFDSPContext` to wrapper helpers that run NEON on vector-aligned spans and C on tails.
- **Risks:** NEON path is limited to `bit_depth == 8`; non-8-bit always falls back. Tail/stride handling in `filter_line3_helper` is subtle and worth auditing because safety depends on stride-vs-width assumptions.
- **Study notes:** Good place to understand policy decisions (when SIMD is allowed) before reading the heavy assembly.

### `sources/multimedia/ffmpeg/libavfilter/aarch64/vf_bwdif_neon.S`
- **Purpose:** Core AArch64 NEON kernels for BWDIF filtering (`line3`, `line`, `edge`, `intra`).
- **Important symbols/config:** Macros `SPAT_CHECK`, `DIFF_CLIP`, `INTERPOL`, arithmetic helper macros (`UMULL4K`, `UMLAL4K`, etc.), coefficient table `coeffs`, exported funcs `ff_bwdif_filter_*_neon`.
- **Dependencies:** `libavutil/aarch64/asm.S`, AArch64 ABI conventions, stack argument layout (`SP_INT` differs on Apple vs non-Apple).
- **Integration role:** Implements the hot pixel math used by the C dispatch wrappers; processes 16 pixels per iteration with SIMD.
- **Risks:** Correctness relies on exact argument/register mapping and caller guarantees for width/tail handling. Any mismatch in stack arg offsets or parity interpretation can silently corrupt output.
- **Study notes:** The inline C-like comments map algorithm steps to vector registers, making this file a strong reference for algorithm-to-SIMD correspondence.

### `sources/multimedia/ffmpeg/libavfilter/aarch64/vf_colordetect_init.c`
- **Purpose:** Runtime NEON dispatch for color-detect DSP.
- **Important symbols/config:** `ff_color_detect_dsp_init_aarch64`, function pointers `dsp->detect_range`, `dsp->detect_alpha`, depth split (`>8` vs `<=8`), range split (`AVCOL_RANGE_JPEG` vs others).
- **Dependencies:** `FFColorDetectDSPContext`, `av_get_cpu_flags()`, `have_neon()`, `enum AVColorRange`.
- **Integration role:** Selects one of four alpha detectors (8/16-bit × full/limited range) plus one of two range detectors.
- **Risks:** If NEON unavailable, pointers remain on non-AArch64/default paths set elsewhere; this file assumes caller/core init handles that.
- **Study notes:** This is a pure dispatcher; behavior differences live in the assembly functions it selects.

### `sources/multimedia/ffmpeg/libavfilter/aarch64/vf_colordetect_neon.S`
- **Purpose:** NEON implementations for color range detection and alpha-mode detection (8-bit and 16-bit, full and limited range).
- **Important symbols/config:** Constants `FF_ALPHA_TRANSPARENT`, `FF_ALPHA_STRAIGHT`; tail masks (`mask`, `mask_start`); exported funcs `ff_detect_range*_neon`, `ff_detect_alpha*_neon`.
- **Dependencies:** `libavutil/aarch64/asm.S`, scalar args for thresholds (`mpeg_min/max`, `alpha_max`, `mpeg_range`, `offset`).
- **Integration role:** Performs row-wise SIMD scans, accumulates condition flags, and returns compact classification flags for higher-level filter logic.
- **Risks:** Tail handling uses dynamic masks and reused registers heavily; easy area for off-by-one or lane-width mistakes when modifying. Limited-range paths depend on saturation/subtraction semantics (`uqsub`) that must match C reference exactly.
- **Study notes:** Compare each 8-bit function with its 16-bit twin to understand lane-width adaptations and shared control flow.

### `sources/multimedia/ffmpeg/libavfilter/aarch64/vf_nlmeans_init.c`
- **Purpose:** Runtime NEON dispatch for NLMeans DSP helpers.
- **Important symbols/config:** `ff_nlmeans_init_aarch64`, pointers `compute_safe_ssd_integral_image`, `compute_weights_line`.
- **Dependencies:** `NLMeansDSPContext`, `av_get_cpu_flags()`, `have_neon()`.
- **Integration role:** Activates AArch64 SIMD acceleration for the SSD integral-image builder and per-line weight accumulation.
- **Risks:** No granularity beyond NEON presence; assumes caller-side constraints (buffer shape/alignment) are compatible with NEON kernels.
- **Study notes:** Minimal file; use it to locate the exact accelerated entry points implemented in assembly.

### `sources/multimedia/ffmpeg/libavfilter/aarch64/vf_nlmeans_neon.S`
- **Purpose:** NEON kernels for NLMeans primitives: safe SSD integral image and weighted accumulation line update.
- **Important symbols/config:** Macro `acc_sum_store`; exported funcs `ff_compute_safe_ssd_integral_image_neon`, `ff_compute_weights_line_neon`.
- **Dependencies:** `libavutil/aarch64/asm.S`, LUT pointer `weight_lut`, integral-image buffers (`iia/iib/iid/iie`), source line bytes.
- **Integration role:** Supplies the throughput-critical math for NLMeans denoising: fast integral-image construction and vectorized weight/sum updates.
- **Risks:** `ff_compute_safe_ssd_integral_image_neon` iterates in 16-pixel blocks with no explicit tail path in this file, so caller preconditions are critical. `ff_compute_weights_line_neon` mixes vector and scalar LUT fetches; performance and correctness depend on diff bounds (`max_meaningful_diff`) and valid LUT size.
- **Study notes:** This file is split between pure SIMD accumulation logic and a hybrid SIMD+scalar gather pattern; both are useful examples of practical NEON tradeoffs.

