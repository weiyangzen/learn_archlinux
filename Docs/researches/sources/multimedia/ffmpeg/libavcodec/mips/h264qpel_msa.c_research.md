# Research: sources/multimedia/ffmpeg/libavcodec/mips/h264qpel_msa.c

Source group: `group-023443-97758f076a52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/h264qpel_msa.c`

**Purpose**
- Implements MIPS MSA-optimized H.264 luma QPEL motion compensation kernels for `put` (overwrite) and `avg` (bi-pred average with destination).
- Covers block widths `4/8/16` and many subpel positions via `mcXY` naming (`X`,`Y` are quarter-pel offsets).
- Provides fast SIMD paths for horizontal-only, vertical-only, and combined HV interpolation.

**Important symbols and configuration**
- `luma_mask_arr[16*6]`: precomputed shuffle masks for 8-wide and 4-wide tap extraction.
- Core filter constants repeatedly used:
  - byte/halfword forms of `[-5, 20]` with implicit edge taps implement H.264 6-tap luma interpolation.
  - packed constants like `0xfb01`, `0x1414`, `0x1fb`, `0xfffb0001` encode tap pairs for dot-product intrinsics.
- Helper macros encapsulate SIMD math:
  - `AVC_HORZ_FILTER_SH`, `AVC_DOT_SH3_SH`, `AVC_DOT_SW3_SW`, `AVC_CALC_DPADD_B_6PIX_2COEFF_SH`.
- Internal helper functions:
  - `avc_luma_hv_qrt_{4x4,8x8,16x16}_msa`
  - `avc_luma_hv_qrt_and_aver_dst_{4x4,8x8,16x16}_msa`
- Public entrypoints follow consistent families:
  - `ff_put_h264_qpel{4,8,16}_mc.._msa`
  - `ff_avg_h264_qpel{4,8,16}_mc.._msa`
  - `mc00` paths are direct copy/avg-copy baselines.

**Dependencies**
- Includes:
  - `libavutil/mips/generic_macros_msa.h` (load/store/shuffle/sat helper macros and MSA abstractions).
  - `h264dsp_mips.h` (DSP integration declarations).
- Heavy use of MSA intrinsics (`__msa_*`) and FFmpeg MIPS SIMD helper macros (`LD_SB*`, `ST_*`, `XORI_B*_128_*`, `VSHF_*`, `PCKEV_*`, etc.).

**Integration role**
- This file is the architecture-specific backend for H.264 luma MC in the MIPS decoder DSP layer.
- Higher-level H.264 decode/motion compensation code calls these function pointers after CPU feature/init dispatch.
- `put` variants generate predicted blocks; `avg` variants blend prediction with existing destination for bi-pred/inter prediction modes.

**Risks and maintenance concerns**
- Many routines do pointer backsteps like `src - 2` and `src - 2*stride`; correctness depends on caller-provided edge padding/extended borders.
- Numeric behavior relies on exact rounding/saturation order (`SRARI`, `SAT`, `AVER`); small refactors can break bit-exact codec output.
- Signed-domain trick (`XORI 128` in/out) is pervasive; missing one conversion yields subtle corruption.
- High duplication across block sizes and offsets increases bug-fix burden and drift risk.
- Architecture lock-in: requires MSA-capable MIPS toolchain/target; fallback paths must exist elsewhere.

**Study notes**
- Decode naming first: `mc00` copy, `mc10/mc20/mc30` horizontal phases, `mc01/mc02/mc03` vertical phases, mixed `mcXY` are HV.
- Start from helper kernels (`avc_luma_hv_qrt_*`) to understand interpolation flow, then map wrapper entrypoints.
- Compare `put` vs `avg` pairs to see where destination blending is inserted.
- The effective luma interpolation is H.264 6-tap style with final averaging for quarter positions.

