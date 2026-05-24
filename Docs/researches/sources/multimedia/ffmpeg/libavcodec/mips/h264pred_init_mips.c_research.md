# Research: sources/multimedia/ffmpeg/libavcodec/mips/h264pred_init_mips.c

Source group: `group-023441-58218ac7b279`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264dsp_msa.c`
- **Purpose:** MIPS MSA-optimized H.264 DSP primitives: weighted/biweighted prediction and deblocking (luma/chroma, intra/inter, MBAFF, 4:2:2 paths).
- **Important symbols/configuration:** `avc_wgt_*` and `avc_biwgt_*` (4/8/16 block sizes); LPF helper macros (`AVC_LPF_*`, `AVC_LPF_H_CHROMA_422`, etc.); exported `ff_h264_*_msa` entrypoints used by dispatch code.
- **Dependencies:** `generic_macros_msa.h` for vector load/store/shuffle helpers; `h264dsp_mips.h` for exported prototypes and integration with H.264 DSP context.
- **Integration role:** Leaf hot-path kernels called during motion compensation post-processing and in-loop deblocking; wrappers map FFmpeg’s generic API to MSA routines.
- **Risks:** Very high macro/intrinsic density makes correctness audits hard; strict assumptions about edge padding (`data - stride`, `data - 4`, etc.); `tc < 0` sentinel logic is subtle; horizontal/vertical naming is transpose-based and easy to misread.
- **Study notes:** Verify each LPF macro against H.264 spec equations; trace one inter-edge and one intra-edge path end-to-end; compare `ff_h264_h_lpf_luma_inter_msa` direct call path vs commented legacy BS-based path.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264idct_msa.c`
- **Purpose:** MSA inverse transform/dequant + reconstruction add for H.264 4x4/8x8 blocks, including DC-only fast paths and block-loop drivers (`add16`, `add8`, `add8_422`, intra variants).
- **Important symbols/configuration:** `AVC_ITRANS_H`; `avc_deq_idct_luma_dc_msa`; `avc_idct8_addblk_msa`; `avc_idct8_dc_addblk_msa`; exported `ff_h264_idct_*_msa`.
- **Dependencies:** `generic_macros_msa.h`; `h264dsp_mips.h`; `bit_depth_template.c` (for `scan8`, `dctcoef`, `pixel`-related template context).
- **Integration role:** Reconstruction stage after entropy decode; writes residual+prediction into destination planes and clears used coeffs.
- **Risks:** In-place coefficient zeroing is side-effectful; rounding constants/shifts are spec-sensitive; pointer math like `block + i * 16 * sizeof(pixel)` relies on 8-bit template assumptions.
- **Study notes:** Cross-check DC fast-path equivalence with full IDCT for `nnz==1`; validate clipping/saturation points and transpose order.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264pred_init_mips.c`
- **Purpose:** Runtime function-pointer dispatch for H.264 intra prediction on MIPS (`H264PredContext`) based on CPU features, codec ID, bit depth, and chroma format.
- **Important symbols/configuration:** `ff_h264_pred_init_mips`; `have_mmi()`/`have_msa()`; mode-indexed tables `pred8x8`, `pred16x16`, `pred8x8l`; codec-specific branches for SVQ3/RV40/VP7/VP8/H264.
- **Dependencies:** `libavutil/mips/cpu.h`, `h264pred_mips.h`, `h264dsp_mips.h`, `config.h`, `attributes.h`.
- **Integration role:** Initialization glue selecting optimized predictors before decode loops.
- **Risks:** Assignment matrix is large and branchy; only bit depth 8 is handled; when both MMI and MSA exist, later MSA assignments override earlier MMI entries (implicit priority).
- **Study notes:** Build a mode-by-mode table per codec/chroma combination to spot uninitialized or intentionally generic fallback entries.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264pred_mips.h`
- **Purpose:** Public MIPS header declaring MMI H.264 predictor kernels used by init/dispatch code.
- **Important symbols/configuration:** Prototypes for `ff_pred16x16_*_mmi`, `ff_pred8x8*_*_mmi`, plane variants (`_h264/_svq3/_rv40`), and 8x16 chroma-format variants.
- **Dependencies:** `constants.h`, `libavcodec/h264pred.h`.
- **Integration role:** ABI contract between `h264pred_init_mips.c` and MMI implementation file.
- **Risks:** Header only exposes MMI prototypes (MSA declared elsewhere), so mismatched include expectations can happen during refactors.
- **Study notes:** Confirm signature consistency with implementations and with `H264PredContext` function pointer types.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264pred_mmi.c`
- **Purpose:** Loongson MMI inline-assembly implementation of H.264 intra prediction modes (16x16/8x8/8x16/4x4 and codec-specific plane modes).
- **Important symbols/configuration:** `ff_pred*_*_mmi` family; `pred16x16_plane_compat_mmi()` with `svq3`/`rv40` behavior switches; heavy use of MMI constants (`ff_pb_1`, `ff_pw_*`) and asm helper macros.
- **Dependencies:** `h264pred_mips.h`, `bit_depth_template.c`, `mmiutils.h`, `intfloat.h`, `constants.h`.
- **Integration role:** MMI backend selected by `ff_h264_pred_init_mips` on supported CPUs.
- **Risks:** Inline asm is hard to verify/port; many alignment/endianness-sensitive stores (`swl/swr`, `sdl/sdr`); control-flow for `has_topleft/has_topright` and codec variants is correctness-critical.
- **Study notes:** Start from a single mode (e.g., `ff_pred16x16_dc_8_mmi`) and map asm ops to scalar formula, then expand to plane paths.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264pred_msa.c`
- **Purpose:** MSA intrinsics implementation of intra predictors for H.264 (and VP8-specific DC modes reused by dispatcher).
- **Important symbols/configuration:** Static `intra_predict_*` helpers (vert/horiz/dc/plane and special “mad_cow” DC cases); exported `ff_h264_intra_*_msa` and `ff_vp8_pred*_*_msa`.
- **Dependencies:** `generic_macros_msa.h`, `h264dsp_mips.h`.
- **Integration role:** MSA backend wired by `ff_h264_pred_init_mips`; executes prediction fill for macroblock/subblock modes.
- **Risks:** Boundary reads from top/left neighbors are pervasive and must rely on caller padding contracts; mixed scalar+vector code makes off-by-one errors easy in plane/DC formulas; unusual mode names can obscure mapping to standard predictor semantics.
- **Study notes:** Document each exported function’s required neighbor set (top/left/top-left/top-right) and map to its mode index in init.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264qpel_init_mips.c`
- **Purpose:** Runtime dispatch table setup for H.264 qpel motion-compensation kernels (`put`/`avg`, 16/8/4 widths) for MMI and MSA at 8-bit depth.
- **Important symbols/configuration:** `ff_h264qpel_init_mips`; assignments into `H264QpelContext` tables `put_h264_qpel_pixels_tab` and `avg_h264_qpel_pixels_tab` across `mcXY` variants.
- **Dependencies:** `attributes.h`, `libavutil/mips/cpu.h`, `h264dsp_mips.h`.
- **Integration role:** Initialization glue selecting platform-specific qpel interpolation kernels used during motion compensation.
- **Risks:** Large manual assignment blocks are typo-prone; MSA block does not assign `put_h264_qpel_pixels_tab[2][0]` while peers are fully enumerated (likely intentional fallback, but worth verifying); MSA overwrites MMI when both features exist.
- **Study notes:** Diff assignment coverage between MMI and MSA tables and confirm any missing entry intentionally falls back to generic C implementation.

