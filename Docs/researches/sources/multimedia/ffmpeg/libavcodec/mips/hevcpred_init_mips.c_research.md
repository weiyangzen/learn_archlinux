# Research: sources/multimedia/ffmpeg/libavcodec/mips/hevcpred_init_mips.c

Source group: `group-023448-cd15a6062a5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/hevcdsp_mmi.c`
- **Purpose:** Loongson/MMI inline-assembly HEVC motion-compensation kernels for 8-bit data, including qpel/epel interpolation and uni/bi prediction writeback paths.
- **Important symbols/config:**
  - Macro-generated families: `PUT_HEVC_QPEL_H`, `PUT_HEVC_QPEL_HV`, `PUT_HEVC_QPEL_BI_H`, `PUT_HEVC_QPEL_BI_HV`, `PUT_HEVC_EPEL_BI_HV`, `PUT_HEVC_PEL_BI_PIXELS`, `PUT_HEVC_QPEL_UNI_HV`.
  - Uses `ff_hevc_qpel_filters[]` / `ff_hevc_epel_filters[]`, and HEVC constants like `MAX_PB_SIZE`, `QPEL_EXTRA`, `EPEL_EXTRA`.
  - Fixed-point rounding/scaling via `shift`/`offset` (`av_intfloat64` unions), heavy use of transpose macros and MMI load/store helpers.
- **Dependencies:** `hevcdec.h`, `bit_depth_template.c`, `hevcdsp_mips.h`, `intfloat.h`, `mmiutils.h`; relies on MMI asm helper macros (`MMI_*`, `PTR_*`, `TRANSPOSE_*`).
- **Integration role:** Exports width-specialized `ff_hevc_put_hevc_*_mmi` symbols consumed by HEVC DSP init/dispatch for MIPS targets with MMI support.
- **Risks:** Very high maintenance cost (macro+asm), strict assumptions on stride/alignment/edge padding, stack scratch buffers in HV paths, and high regression risk if rounding or pointer step constants change.
- **Study notes:** Trace one function end-to-end (e.g., `qpel_bi_hv16`) to understand the two-pass flow: horizontal filter -> temp buffer -> vertical filter -> blend/clip.

## `sources/multimedia/ffmpeg/libavcodec/mips/hevcdsp_msa.c`
- **Purpose:** MIPS MSA SIMD implementation of HEVC interpolation/copy primitives for many block widths (4..64), covering qpel (8-tap) and epel (4-tap), in horizontal, vertical, and hv modes.
- **Important symbols/config:**
  - `ff_hevc_mask_arr` drives byte-shuffle patterns for vector tap windows.
  - Core helper families: `hevc_copy_*`, `hevc_hz_*`, `hevc_vt_*`, `hevc_hv_*` (with width/height-specialized variants).
  - Export macros `MC_COPY`, `MC`, `MC_HV` generate public entrypoints like `ff_hevc_put_hevc_qpel_h32_8_msa`.
  - Common fixed-point pattern: XOR by 128 bias, accumulate with filter taps, arithmetic shift/right-pack.
- **Dependencies:** `generic_macros_msa.h`, `hevc_macros_msa.h`, `hevcdsp_mips.h`; depends on MSA intrinsics/macros (`LD_SB*`, `VSHF_*`, `DPADD_*`, `HEVC_FILT_*`).
- **Integration role:** Primary SIMD backend for MIPS+MSA HEVC DSP dispatch; provides the callable `ff_hevc_put_hevc_*_msa` symbol surface.
- **Risks:** Large specialization matrix (width × height case splits) is prone to corner-case bugs; subtle shuffle masks and tap ordering are correctness-critical; duplicated logic across variants increases drift risk.
- **Study notes:** Build a naming map first (`hz/vt/hv`, `8t`=qpel, `4t`=epel), then compare one width path across hz/vt/hv to verify consistent scaling and rounding.

## `sources/multimedia/ffmpeg/libavcodec/mips/hevcpred_init_mips.c`
- **Purpose:** Runtime wiring of HEVC intra-prediction function pointers for MIPS when MSA is available.
- **Important symbols/config:**
  - `ff_hevc_pred_init_mips(HEVCPredContext *c, int bit_depth)`.
  - Gate conditions: `have_msa(av_get_cpu_flags())` and `bit_depth == 8`.
  - Assigns `c->intra_pred[2..3]`, `c->pred_planar[0..3]`, `c->pred_dc`, `c->pred_angular[0..3]`.
- **Dependencies:** `libavutil/mips/cpu.h` (CPU feature probing), `hevcpred_mips.h` (MSA symbol declarations), HEVC context definitions.
- **Integration role:** CPU-specific init hook that swaps generic prediction callbacks for optimized MSA implementations.
- **Risks:** Only covers 8-bit and selected indices; unsupported bit depths/sizes rely on fallback paths elsewhere.
- **Study notes:** Confirm index-to-block-size mapping in `HEVCPredContext` to ensure assigned slots (`[2]`, `[3]`, etc.) match intended transform sizes.

## `sources/multimedia/ffmpeg/libavcodec/mips/hevcpred_mips.h`
- **Purpose:** Declaration header for MIPS/MSA HEVC intra-prediction routines used by init/dispatch code.
- **Important symbols/config:**
  - Planar: `ff_hevc_intra_pred_planar_{0..3}_msa`.
  - DC: `ff_hevc_intra_pred_dc_msa`.
  - Angular: `ff_pred_intra_pred_angular_{0..3}_msa`.
  - Block predictors: `ff_intra_pred_8_16x16_msa`, `ff_intra_pred_8_32x32_msa`.
- **Dependencies:** `libavcodec/hevc/pred.h` for HEVC structs/types.
- **Integration role:** ABI contract between `hevcpred_init_mips.c` and architecture-specific implementation objects.
- **Risks:** If signatures diverge from implementations or context expectations, failures are compile/link-time; coverage appears limited to 8-bit MSA symbols declared here.
- **Study notes:** Cross-check these prototypes against call sites in init and corresponding implementation files to verify naming consistency (notably `ff_pred_intra_pred_angular_*`).

