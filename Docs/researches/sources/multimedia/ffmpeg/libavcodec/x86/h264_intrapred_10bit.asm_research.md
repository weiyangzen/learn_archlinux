# Research: sources/multimedia/ffmpeg/libavcodec/x86/h264_intrapred_10bit.asm

Source group: `group-023476-17584d5a159d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/x86/fpel.asm`
- **Purpose:** SIMD full-pel block copy/average kernels (`put`/`avg`) for H.264 qpel pipelines.
- **Important symbols/config:** `OP_PIXELS` macro emits `ff_put/avg_pixels{8,16}` and fixed-size `{8x8,16x16}` variants; `INIT_MMX mmxext` and `INIT_XMM sse2`.
- **Dependencies:** `libavutil/x86/x86util.asm` macro ABI/helpers.
- **Integration role:** Provides fast base pixel ops used by higher-level qpel/mc code (`h264_qpel.c` includes `fpel.h`).
- **Risks/study notes:** ABI-sensitive calling convention logic (`UNIX64` GPR fast path for `put8` only); correctness depends on row-loop stride math and width-specific load/store mode (`movh` vs `movu/mova`).

### `sources/multimedia/ffmpeg/libavcodec/x86/fpel.h`
- **Purpose:** C prototypes for x86 full-pel asm entry points.
- **Important symbols/config:** Declares MMXEXT 8x8 avg and SSE2 8/16 put/avg variants (height-param and fixed-size forms).
- **Dependencies:** `<stdint.h>`, `<stddef.h>`.
- **Integration role:** Interface layer used by C init/dispatch code (not implementation).
- **Risks/study notes:** Signature mismatches would silently break asm linkage; keep declaration names exactly aligned with asm-generated symbols.

### `sources/multimedia/ffmpeg/libavcodec/x86/g722dsp.asm`
- **Purpose:** SSE2 implementation of G.722 QMF application.
- **Important symbols/config:** `g722_apply_qmf`; coefficient tables `pw_qmf_coeffs*` in rodata.
- **Dependencies:** `x86util.asm` and coefficient constants in this file.
- **Integration role:** Computes two filtered outputs from prior samples, replacing scalar DSP path.
- **Risks/study notes:** Fixed lane packing/unpacking is fragile; verify expected sample layout for `prev_samples` and `out[2]`.

### `sources/multimedia/ffmpeg/libavcodec/x86/g722dsp_init.c`
- **Purpose:** Runtime CPU dispatch for G.722 DSP.
- **Important symbols/config:** `ff_g722dsp_init_x86`, `EXTERNAL_SSE2`.
- **Dependencies:** `av_get_cpu_flags`, `G722DSPContext`.
- **Integration role:** Installs `dsp->apply_qmf = ff_g722_apply_qmf_sse2` when SSE2 exists.
- **Risks/study notes:** Simple, low risk; only toggles one function pointer.

### `sources/multimedia/ffmpeg/libavcodec/x86/h263_loopfilter.asm`
- **Purpose:** SSE2 horizontal/vertical H.263 loop filter kernels.
- **Important symbols/config:** Macro `H263_LOOP_FILTER`; funcs `h263_v_loop_filter`, `h263_h_loop_filter`; external `h263_loop_filter_strength`; mask table `pb_FC`.
- **Dependencies:** `x86util.asm`, external strength table from codec core.
- **Integration role:** Performs edge filtering on 8-pixel spans; horizontal path transposes 4x4 tiles to reuse vertical-style logic.
- **Risks/study notes:** Saturating arithmetic and sign tricks are easy to regress; strength-table indexing (`qscale`-based) is critical.

### `sources/multimedia/ffmpeg/libavcodec/x86/h263dsp_init.c`
- **Purpose:** x86 init for H.263 DSP filter hooks.
- **Important symbols/config:** `ff_h263dsp_init_x86`, `EXTERNAL_SSE2`.
- **Dependencies:** `H263DSPContext`, cpu flag helpers.
- **Integration role:** Binds SSE2 horizontal/vertical loop filter callbacks.
- **Risks/study notes:** Straightforward dispatch; ensure function signatures remain consistent with asm.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_cabac.c`
- **Purpose:** x86 inline-asm acceleration for CABAC significance decoding (non-SIMD path).
- **Important symbols/config:** `decode_significance_x86`, `decode_significance_8x8_x86`; heavy use of `BRANCHLESS_GET_CABAC`; guarded by `HAVE_INLINE_ASM`, `HAVE_7REGS`, compiler/relocation macros.
- **Dependencies:** `cabac.h`, `libavcodec/cabac.h`, global `ff_h264_cabac_tables`.
- **Integration role:** Faster entropy decode inner loops for coefficient significance/last flags.
- **Risks/study notes:** Very high maintenance risk due to inline asm constraints, register pressure, and relocation variants (`BROKEN_RELOCATIONS`).

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_chromamc.asm`
- **Purpose:** 8-bit H.264/VC-1/RV40 chroma motion compensation kernels.
- **Important symbols/config:** Macros for mc2/mc4/mc8; `put` and `avg` variants; MMXEXT and SSSE3 paths; rounding constants (`pw_32`, `pw_28`, etc.) and RV40 bias table usage.
- **Dependencies:** `config_components.asm`, `x86util.asm`, external constants (`rv40_bias`, `pw_*`).
- **Integration role:** Implements bilinear chroma interpolation for multiple subpel positions and codecs.
- **Risks/study notes:** Many control-flow branches (`mx/my` zero/nonzero) and PIC/ABI conditionals; verify RV40 bias handling separately.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_chromamc_10bit.asm`
- **Purpose:** 10-bit chroma MC for H.264.
- **Important symbols/config:** `CHROMA_MC8/4/2` macros, `put`/`avg`, SSE2/AVX (mc8), MMXEXT (mc4/mc2), constants `pw_4/8/32/64`.
- **Dependencies:** `x86util.asm` and shared constant tables.
- **Integration role:** Provides high-bit-depth chroma interpolation and blending.
- **Risks/study notes:** Mixed SIMD widths and path split by block size increase test surface; clipping/rounding behavior must match bit-exact spec.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_deblock.asm`
- **Purpose:** 8-bit H.264 deblocking (luma/chroma, inter/intra, vertical/horizontal) plus BS strength computation.
- **Important symbols/config:** Core macros `LOAD_MASK`, `DEBLOCK_P0_Q0`, `LUMA_Q1`; many transpose helpers; funcs like `deblock_*_luma/chroma*_8`; `h264_loop_filter_strength`.
- **Dependencies:** `x86util.asm`, external `pb_0/pb_1/pb_3`; architecture-specific branches and AVX variants.
- **Integration role:** Performance-critical post-filter stage and boundary-strength precompute in decoder loop filter.
- **Risks/study notes:** Extremely complex macroized logic; horizontal paths rely on transpose staging; subtle mask semantics can cause visible artifacts if changed.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_deblock_10bit.asm`
- **Purpose:** 10-bit H.264 deblocking implementations.
- **Important symbols/config:** Word-based analogs of 8-bit macros (`ABS_SUB`, `DIFF_LT`, `DEBLOCK_P0_Q0`), `pw_pixel_max`=`pw_1023`, inter/intra luma+chroma, SSE2/AVX and some MMXEXT use.
- **Dependencies:** `x86util.asm`, external `pw_2/pw_3/pw_4/pw_1023`.
- **Integration role:** High-bit-depth deblocking path used by 10-bit decode.
- **Risks/study notes:** Bit-depth scaling (`alpha/beta << 2`) and TC unpacking are critical; verify parity with C/reference especially for chroma422 loops.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_idct.asm`
- **Purpose:** 8-bit H.264 inverse transform/add suite (4x4, 8x8, DC-only, add16/add8/intra, luma DC dequant+IDCT).
- **Important symbols/config:** `IDCT4_ADD`, `IDCT8_ADD_SSE`, `h264_idct*_add*` family, `scan8_mem`, `h264_luma_dc_dequant_idct`.
- **Dependencies:** `x86util.asm`, constants like `pw_32`.
- **Integration role:** Residual reconstruction stage writing clipped sums into prediction buffers.
- **Risks/study notes:** Multiple fast paths and tail-call macros complicate control flow; maintain strict block-zeroing semantics after transform.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_idct_10bit.asm`
- **Purpose:** 10-bit inverse transform/add and DC-add kernels, including 8x8 and multi-block helpers.
- **Important symbols/config:** `h264_idct_add_10`, `h264_idct_add16_10`, `h264_idct_add16intra_10`, `h264_idct8_add_10`, clipping via `pw_pixel_max`.
- **Dependencies:** `x86util.asm`, `pd_32`, `pw_1023`.
- **Integration role:** High-bit-depth residual reconstruction.
- **Risks/study notes:** File notes indicate some paths lack FATE coverage; prioritize targeted tests for rarely-hit `idct8_add4` and add16 variants.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_intrapred.asm`
- **Purpose:** 8-bit intra prediction kernels for H.264 plus codec-specific variants (VP8 TM, RV40/SVQ3 plane behavior).
- **Important symbols/config:** Large function set for 16x16/8x8/8x8l/4x4 modes; helper `PRED4x4_LOWPASS`; constants for plane and shuffle masks.
- **Dependencies:** `x86util.asm`, external `pb_*`, `pw_*`.
- **Integration role:** Supplies directional/DC/plane predictors used before residual add.
- **Risks/study notes:** Boundary-availability handling (`has_topleft`, `has_topright`) is branchy and easy to break; many ISA-specific duplicates must stay behaviorally identical.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_intrapred_10bit.asm`
- **Purpose:** 10-bit intra prediction equivalents of 4x4/8x8/8x8l/16x16 modes.
- **Important symbols/config:** Uses `pw_1023` clipping, `pw_512` for 128-DC, and many SSE2/SSSE3/AVX variants.
- **Dependencies:** `x86util.asm`, 10-bit constant tables.
- **Integration role:** Prediction stage for high-bit-depth decode paths.
- **Risks/study notes:** Word-lane alignment and boundary fixups are dense; validate identical output across SSE2/SSSE3/AVX for same inputs.

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_intrapred_init.c`
- **Purpose:** CPU/codec/bit-depth aware dispatch table initialization for intra prediction.
- **Important symbols/config:** Large prototype list via `PRED4x4/PRED8x8/PRED8x8L/PRED16x16` macros; `ff_h264_pred_init_x86`.
- **Dependencies:** `H264PredContext`, codec IDs, cpu flag helpers.
- **Integration role:** Selects fastest valid implementation by `bit_depth`, `codec_id`, `chroma_format_idc`, and ISA availability.
- **Risks/study notes:** Mapping logic is intricate; wrong condition can assign invalid predictor for specific codec mode (e.g., VP8 TM vs H.264 plane).

### `sources/multimedia/ffmpeg/libavcodec/x86/h264_qpel.c`
- **Purpose:** C glue/composition and dispatch for x86 H.264 qpel MC (8-bit and 10-bit).
- **Important symbols/config:** Macro-generated wrappers (`H264_MC_H/V/HV`, `QPEL_H264_*`, `SET_QPEL_FUNCS*`, `H264_QPEL_FUNCS*`); uses temporary aligned buffers and asserts.
- **Dependencies:** `h264qpel.h`, `fpel.h`, `qpel.h`, many asm symbols declared via macros.
- **Integration role:** Builds full subpel operation table (`put/avg`, sizes 4/8/16, offsets mcXY) and installs by CPU flags/bit depth.
- **Risks/study notes:** High macro complexity and symbol-name coupling; alignment/stride assumptions in temp-buffer paths are correctness-critical.

