# Research: sources/multimedia/ffmpeg/libavfilter/x86/vf_maskedmerge_init.c

Source group: `group-023543-5a7a6375e726`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_maskedmerge_init.c`
- **Purpose:** x86 runtime dispatch for `maskedmerge` filter.
- **Important symbols/config:** `ff_maskedmerge_init_x86`, `ff_maskedmerge8_sse2`, `MaskedMergeContext::maskedmerge`, `s->depth == 8`, `EXTERNAL_SSE2`.
- **Dependencies:** `libavutil` CPU flag APIs/macros and `libavfilter/maskedmerge.h`.
- **Integration role:** Installs SSE2 implementation only for 8-bit paths; all other depths stay on generic/C path.
- **Risks:** No SIMD path for >8-bit in this unit; performance depends on other arch files.
- **Study notes:** Simple dispatch pattern reused throughout FFmpeg x86 init files.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_nlmeans.asm`
- **Purpose:** AVX2 kernel for NLMeans per-line weight accumulation.
- **Important symbols/config:** `compute_weights_line`, `ending_lut`, `vgatherdps`, `pminud` clamp to `max`, scalar-tail masking via LUT.
- **Dependencies:** `x86util.asm` macros, AVX2 gather support, x86_64-only guard.
- **Integration role:** Computes weighted sums (`total`, `sum`) from integral-image deltas and LUT-mapped distance scores.
- **Risks:** Gather-heavy code can be latency-sensitive; correctness depends on `ending_lut` tail masking and `max` clamp behavior.
- **Study notes:** Core formula is rectangle sum (`iie - iid - iib + iia`) then LUT lookup and accumulation with source sample.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_nlmeans_init.c`
- **Purpose:** Selects AVX2 NLMeans line kernel.
- **Important symbols/config:** `ff_nlmeans_init_x86`, `dsp->compute_weights_line`, `EXTERNAL_AVX2_FAST`, `ARCH_X86_64`.
- **Dependencies:** CPU detection and `vf_nlmeans.h` DSP context.
- **Integration role:** Hooks asm routine into NLMeans DSP vtable.
- **Risks:** No fallback set here for non-AVX2 (assumed set elsewhere).
- **Study notes:** Uses `FAST` AVX2 gate, indicating perf-sensitive preference.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_noise.c`
- **Purpose:** SSE2 implementations for noise line operations.
- **Important symbols/config:** `line_noise_avg_sse2`, `line_noise_sse2`, `ff_noise_init_x86`, `INLINE_SSE2`, optional `HAVE_6REGS`.
- **Dependencies:** inline asm helpers, C fallbacks `ff_line_noise_avg_c` / `ff_line_noise_c`.
- **Integration role:** Accelerates per-line signed-noise blending and averaged-noise variant; tails handled by C.
- **Risks:** Inline asm portability constraints; tail paths must match SIMD semantics exactly.
- **Study notes:** Uses signed-byte tricks (`pxor` with sign mask + `paddsb`) for saturating arithmetic.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_overlay.asm`
- **Purpose:** SSE4 row blend kernels for overlay in 4:4:4, 4:2:2, 4:2:0 alpha layouts.
- **Important symbols/config:** `overlay_row_44`, `overlay_row_22`, `overlay_row_20`, constants `pw_255/pw_128/pw_257`, alpha averaging logic.
- **Dependencies:** `x86util.asm` and SSE4 integer ops.
- **Integration role:** Executes fast per-row compositing math with rounding and divide-by-255 approximation.
- **Risks:** Width tail handling is by returning processed count; caller must handle remainder correctly.
- **Study notes:** `pmulhuw` with `257` is classic `(x+128)/255` approximation.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_overlay_init.c`
- **Purpose:** Chooses SSE4 overlay row functions based on pixel format/subsampling and alpha mode.
- **Important symbols/config:** `ff_overlay_init_x86`, `s->blend_row[]`, format checks (`YUV444/GBRP`, `YUV420`, `YUV422`), `AVALPHA_MODE_PREMULTIPLIED`.
- **Dependencies:** `vf_overlay.h`, filter link metadata, CPU flags.
- **Integration role:** Installs per-plane row kernels for compatible non-premultiplied cases without main alpha.
- **Risks:** `const AVFilterLink *overlay = ctx->inputs[0];` looks suspicious (likely intended overlay input index 1); could mis-read alpha mode.
- **Study notes:** Dispatch is format-specific per plane (`Y` gets 4:4 style, chroma gets 4:2 kernels).

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_pp7.asm`
- **Purpose:** SSE2 DCT helper for PP7 postprocessing.
- **Important symbols/config:** `pp7_dctB`, `SUMSUB_BA` macro usage, 4 output vectors written.
- **Dependencies:** `x86util.asm`, SSE2.
- **Integration role:** Replaces scalar transform stage in PP7DSP.
- **Risks:** Highly compact math; difficult to validate without vector test vectors.
- **Study notes:** Operates on small fixed block and uses butterfly-like sum/sub structure.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_pp7_init.c`
- **Purpose:** Runtime hook for PP7 SSE2 DCT.
- **Important symbols/config:** `ff_pp7dsp_init_x86`, `p->dctB`, `EXTERNAL_SSE2`.
- **Dependencies:** CPU flags and `vf_pp7dsp.h`.
- **Integration role:** Installs SIMD transform function.
- **Risks:** Single-function override; no feature granularity.
- **Study notes:** Standard minimal dispatch unit.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_psnr.asm`
- **Purpose:** SSE2 sum-of-squared-error kernels for PSNR (8-bit and 16-bit).
- **Important symbols/config:** macro `SSE_LINE_FN`, `sse_line_8bit`, `sse_line_16bit`, vector loop + scalar remainder.
- **Dependencies:** `x86util.asm`, x86-32/x86-64 ABI branches.
- **Integration role:** Computes per-line SSE efficiently for PSNR accumulation.
- **Risks:** 32-bit return split (`eax/edx`) path complexity; remainder math must preserve exactness.
- **Study notes:** 8-bit path builds abs diff via dual `psubusb` + `por`; 16-bit uses direct `psubw`.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_psnr_init.c`
- **Purpose:** Selects PSNR SSE2 line routine by bit depth.
- **Important symbols/config:** `dsp->sse_line`, `bpp <= 8` vs `<= 15`, `EXTERNAL_SSE2`.
- **Dependencies:** `psnr.h`, x86 cpu detection.
- **Integration role:** Connects metric engine to SIMD kernel.
- **Risks:** No SIMD for >15-bit in this unit.
- **Study notes:** Dispatch is bpp-threshold-based, not pixel format-based.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_pullup.asm`
- **Purpose:** SSE2/SSSE3 primitives for pullup metric computations.
- **Important symbols/config:** `pullup_filter_diff`, `pullup_filter_comb`, `pullup_filter_var`.
- **Dependencies:** `x86util.asm`, SIMD absolute-diff and unpack ops.
- **Integration role:** Provides combing/variance/diff scores used by pullup cadence logic.
- **Risks:** Fixed 4-iteration assumptions imply caller must pass expected block geometry.
- **Study notes:** `pullup_filter_comb` is the most complex, combining neighboring lines and absolute deviations.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_pullup_init.c`
- **Purpose:** Assigns pullup metric functions by CPU capability.
- **Important symbols/config:** `s->diff`, `s->var`, `s->comb`, SSE2 vs SSSE3.
- **Dependencies:** `vf_pullup.h`, CPU flags.
- **Integration role:** Hybrid dispatch: `diff/var` from SSE2, `comb` from SSSE3 when available.
- **Risks:** Mixed ISA selection may complicate perf analysis but is functionally safe.
- **Study notes:** `comb` can remain C if SSSE3 missing while others are SIMD.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_removegrain.asm`
- **Purpose:** Large SIMD implementation set for removegrain modes 1–24.
- **Important symbols/config:** many `rg_fl_mode_*` functions, macros (`LOAD_SQUARE`, `SORT_AXIS`, `BLEND`, `ABS_DIFF`), constants for averaging/division.
- **Dependencies:** `x86util.asm`, SSE2 baseline, some x86_64-only mode kernels.
- **Integration role:** Per-mode neighborhood filtering on 3x3 windows with different clipping/selection heuristics.
- **Risks:** High algorithmic and macro complexity; mode-specific corner-case bugs are hard to isolate.
- **Study notes:** Modes split into classes: clipping to local extrema, weighted averages, direction-based selection, and robust smoothing variants.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_removegrain_init.c`
- **Purpose:** Maps per-plane removegrain mode numbers to SIMD functions.
- **Important symbols/config:** `ff_removegrain_init_x86`, `rg->mode[i]`, `rg->fl[i]`, `CONFIG_GPL`, `ARCH_X86_64`.
- **Dependencies:** `removegrain.h`, CPU flags, GPL gating.
- **Integration role:** Dynamic mode dispatch for each plane independently.
- **Risks:** Missing `default` in switch leaves unknown modes on existing function pointer; relies on prior initialization.
- **Study notes:** Only certain modes have SIMD on 32-bit; more coverage on x86_64.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_spp.c`
- **Purpose:** SSE2 inline asm `store_slice` for SPP output quantization/dithering.
- **Important symbols/config:** `store_slice_sse2`, `log2_scale`, `MAX_LEVEL - log2_scale`, per-row dither table.
- **Dependencies:** `vf_spp.h`, inline asm x86 macros, CPU detection.
- **Integration role:** Converts int16 intermediate slices into 8-bit output with dither and scaling.
- **Risks:** Width loop compares destination pointer to `dst + width`, assumes contiguous row semantics.
- **Study notes:** Core steps: add dither, right-shift, pack/saturate.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_ssim.asm`
- **Purpose:** SIMD SSIM building blocks: 4x4 partial sums and end-line score computation.
- **Important symbols/config:** `ssim_4x4_line` (SSSE3/XOP variants), `ssim_end_line_sse4`, constants `ssim_c1/c2`.
- **Dependencies:** `x86util.asm`, ISA-specific implementations and math transforms.
- **Integration role:** Produces block statistics (`s1/s2/ss/s12`) and converts them to SSIM contributions.
- **Risks:** Numeric sensitivity (integer scale factors, float conversion/division) can affect bit-exactness vs scalar.
- **Study notes:** End-line stage uses vectorized covariance/variance formula then horizontal reduction with remainder correction.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_ssim_init.c`
- **Purpose:** Dispatches SSIM DSP functions by ISA.
- **Important symbols/config:** `dsp->ssim_4x4_line`, `dsp->ssim_end_line`, SSSE3/SSE4/XOP checks.
- **Dependencies:** `ssim.h`, CPU flags.
- **Integration role:** Chooses best available producer (`4x4`) and reducer (`end_line`).
- **Risks:** XOP path overrides SSSE3 when present; rare CPUs only.
- **Study notes:** `ssim_end_line` independent from `4x4_line` backend.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_stereo3d.asm`
- **Purpose:** SSE4 anaglyph compositor for stereo3d.
- **Important symbols/config:** `anaglyph`, shuffle masks (`shuf`, `ex_r/g/b`), per-channel coefficient matrices.
- **Dependencies:** `x86util.asm`, SSE4 integer arithmetic.
- **Integration role:** Mixes left/right RGB inputs via configurable 3x6 coefficient sets into output RGB triplets.
- **Risks:** Width processed in groups of 4 pixels (12 bytes); caller must satisfy/handle remainder expectations.
- **Study notes:** Matrix coefficients are expanded on stack/registers once, then reused per pixel group.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_stereo3d_init.c`
- **Purpose:** Enables SSE4 anaglyph kernel.
- **Important symbols/config:** `dsp->anaglyph = ff_anaglyph_sse4`, `EXTERNAL_SSE4`.
- **Dependencies:** `stereo3d.h`, CPU flags.
- **Integration role:** Single-function vtable assignment.
- **Risks:** No alternative SIMD levels in this unit.
- **Study notes:** Straightforward one-capability dispatch.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_threshold.asm`
- **Purpose:** SSE4/AVX2 threshold filter kernels for 8-bit and 16-bit.
- **Important symbols/config:** macro `THRESHOLD`, functions `threshold8/16_{sse4,avx2}`, `PBLENDVB`.
- **Dependencies:** `x86util.asm`, ISA guards, dual ABI support.
- **Integration role:** Per-pixel select `max` or `min` depending on `in >= threshold`.
- **Risks:** Width for 16-bit doubled internally; caller-side confusion possible if contract misunderstood.
- **Study notes:** Uses min+eq trick to build comparison mask without signed compare.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_threshold_init.c`
- **Purpose:** Selects threshold routine by bit depth and CPU.
- **Important symbols/config:** `s->depth`, `s->threshold`, preference order SSE4 then AVX2 (AVX2 overrides).
- **Dependencies:** `threshold.h`, CPU flags.
- **Integration role:** Chooses fastest implementation for active depth.
- **Risks:** None obvious; dispatch is deterministic.
- **Study notes:** Pattern: assign baseline SIMD then replace with higher ISA.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_tinterlace_init.c`
- **Purpose:** Dispatch for tinterlace lowpass line variants across depth and ISA.
- **Important symbols/config:** `s->lowpass_line`, depth split (`>8` vs `<=8`), `TINTERLACE_FLAG_CVLPF`, SSE2/AVX/AVX2.
- **Dependencies:** `tinterlace.h`, CPU flags, multiple external lowpass kernels.
- **Integration role:** Picks simple vs complex lowpass and 8/16-bit implementations.
- **Risks:** Complex variant only has SSE2 in this file; AVX/AVX2 only for non-complex path.
- **Study notes:** Nested condition structure may be worth flattening for readability but functionally clear.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_transpose.asm`
- **Purpose:** SSE2 8x8 transpose kernels for 8-bit and 16-bit pixels.
- **Important symbols/config:** `transpose_8x8_8`, `transpose_8x8_16`, `TRANSPOSE_8X8B`, `TRANSPOSE8x8W`.
- **Dependencies:** `x86util.asm`, stack temp use on x86_32 for 16-bit transpose.
- **Integration role:** Core tile primitive used by transpose filter to rotate/transpose planes.
- **Risks:** Assumes full 8x8 tile availability; edge handling must be external.
- **Study notes:** Loads 8 rows, transposes in registers, stores 8 rows with destination stride.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_transpose_init.c`
- **Purpose:** Selects transpose tile function by `pixstep`.
- **Important symbols/config:** `v->transpose_8x8`, `pixstep == 1` or `2`, `EXTERNAL_SSE2`.
- **Dependencies:** `transpose.h`, CPU flags.
- **Integration role:** Binds 8-bit or 16-bit tile kernel.
- **Risks:** No SIMD path chosen for other pixel steps.
- **Study notes:** Separate `if` blocks are mutually exclusive via `pixstep`.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_v360.asm`
- **Purpose:** AVX2 remap line kernels for v360 interpolation modes and depths.
- **Important symbols/config:** `remap1/2/3/4_{8bit,16bit}_line`, gather-based sampling (`vpgatherdd`), masks and scaling constants.
- **Dependencies:** `x86util.asm`, AVX2, x86_64-only for higher-order 8-bit interpolators (`remap3/4`).
- **Integration role:** Implements nearest, bilinear, and higher-order per-line sampling for geometric transforms.
- **Risks:** Gather-based random access can be bandwidth/latency heavy; kernel coefficient alignment/format must match caller.
- **Study notes:** `remap1` is direct sample, `remap2+` apply kernel-weighted accumulation then right-shift normalization.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_v360_init.c`
- **Purpose:** Chooses AVX2 remap kernel based on interpolation mode and depth.
- **Important symbols/config:** `s->interp` (`NEAREST`, `BILINEAR`, `LAGRANGE9`, etc.), `depth`, `s->remap_line`.
- **Dependencies:** `v360.h`, AVX2 fast flag, x86_64 guard for some modes.
- **Integration role:** Runtime binding of geometric sampler backend.
- **Risks:** Only depth<=8 gets advanced interpolators (`remap3/4`) in this unit.
- **Study notes:** Sequential `if`s are mutually exclusive by `interp`, so no accidental override in normal enum use.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_w3fdif.asm`
- **Purpose:** SSE2 kernels for W3FDIF deinterlacing stages (low/high, simple/complex, scale).
- **Important symbols/config:** `w3fdif_simple_low/high`, `w3fdif_complex_low/high`, `w3fdif_scale`, coefficient-driven `pmaddwd` accumulation.
- **Dependencies:** `x86util.asm`, x86_64-only `complex_high`.
- **Integration role:** Builds intermediate 32-bit work lines from neighboring fields and scales back to output pixels.
- **Risks:** Pointer-array argument handling is intricate; mistakes in line ordering would strongly affect output quality.
- **Study notes:** Pipeline is accumulate into `work_line` then `scale` packs/clamps to 8-bit.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_w3fdif_init.c`
- **Purpose:** Dispatches W3FDIF SSE2 DSP functions for 8-bit depth.
- **Important symbols/config:** `depth <= 8`, assignments to `filter_simple_low/high`, `filter_complex_low/high`, `filter_scale`.
- **Dependencies:** `w3fdif.h`, CPU flags.
- **Integration role:** Installs available accelerated stages into DSP context.
- **Risks:** No SIMD setup here for >8-bit depths.
- **Study notes:** `complex_high` assigned only on x86_64.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_yadif.asm`
- **Purpose:** 8-bit YADIF filter-line SIMD implementation (SSE2 and SSSE3 entrypoints).
- **Important symbols/config:** macros `FILTER`, `CHECK`, `CHECK1/2`; exported `yadif_filter_line`.
- **Dependencies:** `x86util.asm`, temporal neighbors (`prev/cur/next`) and stride offsets.
- **Integration role:** Computes deinterlaced interpolated pixels with spatial/temporal checks and clamping.
- **Risks:** Macro-heavy control flow is hard to audit; correctness depends on subtle score-selection logic.
- **Study notes:** Two parity branches share core macro path, choosing different reference pairing.

## `sources/multimedia/ffmpeg/libavfilter/x86/vf_yadif_init.c`
- **Purpose:** Dispatches YADIF line function by bit depth and ISA.
- **Important symbols/config:** depth buckets: `>=15` (16-bit), `9..14` (10-bit path), else 8-bit; SSE2/SSSE3/SSE4 preference.
- **Dependencies:** `yadif.h`, CPU flags, colorspace depth metadata.
- **Integration role:** Chooses proper precision-specific asm kernel.
- **Risks:** “10bit” function naming used for 9–14-bit range by design; readers may misinterpret.
- **Study notes:** Higher ISA overwrites lower, giving best available implementation.

## `sources/multimedia/ffmpeg/libavfilter/x86/yadif-10.asm`
- **Purpose:** SIMD YADIF line kernel for 9–14-bit sample paths.
- **Important symbols/config:** `yadif_filter_line_10bit`, custom `CHECK2` comment explains 14-bit correctness fix.
- **Dependencies:** `x86util.asm`, SSE2/SSSE3 variants.
- **Integration role:** Handles wider samples than 8-bit while keeping 16-bit storage arithmetic.
- **Risks:** Score-selection logic differs from legacy trick; regressions likely if refactored without tests across 9/10/12/14-bit.
- **Study notes:** Includes fallback `PMAXUW` macro for pre-SSE4 correctness.

## `sources/multimedia/ffmpeg/libavfilter/x86/yadif-16.asm`
- **Purpose:** SIMD YADIF line kernels for true high-bit-depth (>=15) paths.
- **Important symbols/config:** `yadif_filter_line_16bit`, macros `PABS`, `PACK`, `PMAXUW`, SSE4/SSSE3/SSE2 entries.
- **Dependencies:** `x86util.asm`, packed dword arithmetic and pack-down logic.
- **Integration role:** Executes full deinterlacing decision logic in 32-bit intermediates then packs to 16-bit output.
- **Risks:** Multiple ISA-specific macro behaviors (`PACK`, min/max emulation) require careful cross-ISA equivalence testing.
- **Study notes:** Uses dword domain to avoid overflow in high-bit-depth score calculations.

