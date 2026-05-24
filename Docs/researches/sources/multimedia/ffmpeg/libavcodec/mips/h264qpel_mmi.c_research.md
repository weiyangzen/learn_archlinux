# Research: sources/multimedia/ffmpeg/libavcodec/mips/h264qpel_mmi.c

Source group: `group-023442-10eb7bb53d4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mips/h264qpel_mmi.c`

### Purpose
Loongson MMI (MIPS SIMD) implementation of H.264 quarter-pel motion-compensation kernels for 8-bit samples.  
It provides optimized `put` and `avg` qpel routines for block sizes 4x4, 8x8, and 16x16, covering all subpel positions (`mc00`..`mc33`).

### Important symbols and configuration
- `copy_block4_mmi`, `copy_block8_mmi`, `copy_block16_mmi`: fast row copy helpers used to stage expanded source windows for vertical/hv filtering.
- Horizontal filters: `put_h264_qpel{4,8,16}_h_lowpass_mmi`, `avg_h264_qpel{4,8,16}_h_lowpass_mmi`.
- Vertical filters: `put_h264_qpel{4,8,16}_v_lowpass_mmi`, `avg_h264_qpel{4,8,16}_v_lowpass_mmi`.
- HV (2D) filters:
  - 4x4 direct path: `put_h264_qpel4_hv_lowpass_mmi`, `avg_h264_qpel4_hv_lowpass_mmi`.
  - 8/16 split path: `put_h264_qpel8or16_hv1_lowpass_mmi` (intermediate int16), `put_h264_qpel8or16_hv2_lowpass_mmi` (final pack), plus avg variants.
- Blending helpers:
  - `put_*_h_lowpass_l2_mmi`, `avg_*_h_lowpass_l2_mmi`
  - `put_pixels*_l2_shift5_mmi`, `avg_pixels*_l2_shift5_mmi`
- Macros:
  - `op2_put`, `op2_avg` perform rounding, shift-by-10, clip, and optional average with destination.
  - Uses constants `ff_pw_20`, `ff_pw_5`, `ff_pw_16` (from bit-depth template constants).
- Public entry points are `ff_put_h264_qpel{4,8,16}_mcXY_mmi` and `ff_avg_h264_qpel{4,8,16}_mcXY_mmi`.

### Dependencies
- Local headers: `h264dsp_mips.h`, `hpeldsp_mips.h`, `libavutil/mips/mmiutils.h`.
- Included template: `libavcodec/bit_depth_template.c` for clip/constant support in 8-bit context.
- External MIPS helpers/macros: `MMI_*`, `PTR_ADDU/PTR_ADDI`, `DECLARE_VAR_*`, `RESTRICT_ASM_*`.
- External pixel combiners: `ff_put_pixels*_*_mmi`, `ff_avg_pixels*_*_mmi`.

### Integration role
This file is a backend implementation module used by MIPS/Loongson H.264 DSP init code (elsewhere) to populate function tables for qpel MC.  
At runtime, decoder motion compensation calls these symbols through DSP function pointers, not directly by codec logic.

### Risks and maintenance concerns
- Heavy inline asm with manual register constraints; high risk of subtle breakage across toolchains/ABIs.
- Relies on H.264 edge-extension guarantees: many paths read `src - 2*stride`, `src +/- {1,2,3}`.
- Temporary-buffer arithmetic (`full`, `halfHV`, int16 staging) is tightly size-coupled; easy to regress with refactors.
- Duplication across 4/8/16 and put/avg variants increases bug surface and review cost.
- Architecture lock-in: not portable beyond Loongson MMI-capable MIPS targets.

### Study notes
- `mcXY` naming maps fractional offsets in quarter-pel grid (`X` horizontal, `Y` vertical, each 0..3).
- Core filter shape is the standard 6-tap H.264 form with coefficients equivalent to `(1, -5, 20, 20, -5, 1)` plus rounding.
- Two-stage HV for 8/16 blocks is important: horizontal int16 intermediate, then vertical + shift/pack.
- `put` writes predicted samples; `avg` blends prediction into existing destination (bidirectional/inter weighting path).

