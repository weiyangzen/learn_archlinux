# Research: sources/multimedia/ffmpeg/libavcodec/rv40vlc2.h

Source group: `group-023376-af3fe0f32f15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/rv40.c`

- **Purpose**
  - Main RealVideo 4.0 decoder glue for FFmpeg’s RV34 framework: bitstream header parsing, intra type decoding, MB type decoding, and per-row loop filtering.
- **Important symbols/config**
  - VLC table storage/init: `aic_top_vlc`, `aic_mode1_vlc`, `aic_mode2_vlc`, `ptype_vlc`, `btype_vlc`, `rv40_init_tables()`.
  - Header parsing: `get_dimension()`, `rv40_parse_picture_size()`, `rv40_parse_slice_header()`.
  - MB/intra parsing: `rv40_decode_intra_types()`, `rv40_decode_mb_info()`.
  - Deblocking orchestration: `rv40_adaptive_loop_filter()`, `rv40_loop_filter()`, block masks (`MASK_*`), neighbor offsets.
  - Decoder init/export: `rv40_decode_init()`, `ff_rv40_decoder`.
- **Dependencies**
  - Uses RV34 core (`rv34.h`, `ff_rv34_decode_*`), VLC/golomb readers, RV40 static tables (`rv40data.h`, `rv40vlc2.h`), and RV40 DSP callbacks (`ff_rv40dsp_init`).
  - Uses FFmpeg threading init (`ff_thread_once`) for one-time VLC table generation.
- **Integration role**
  - Acts as codec-specific policy layer on top of shared RV34 decode engine; assigns function pointers into `RV34DecContext` for RV40 behavior.
- **Risks / edge cases**
  - Complex bit parsing paths (escaped dimensions, skip runs, special intra decoding cases with `-1` neighbors) are easy regression points.
  - Heavy bit-mask logic in loop filter; off-by-one or boundary mistakes can cause visible artifacts.
  - Logs “Dquant for P/B-frame” on PBTYPE escape path; behavior exists but appears limited/special-case.
- **Study notes**
  - Read in this order: `rv40_parse_slice_header` → `rv40_decode_mb_info` → `rv40_loop_filter`.
  - Cross-check mask semantics against `r->deblock_coefs` and `cbp_*` production in RV34 core.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/rv40data.h`

- **Purpose**
  - Static RV40 constants: standard dimensions, intra-pattern index map, quant tables, and loop-filter parameter tables.
- **Important symbols/config**
  - Dimensions: `rv40_standard_widths`, `rv40_standard_heights` (with escape markers like negative values and trailing `0`).
  - Intra patterns: `rv40_aic_table_index`.
  - Quant/DC: `rv40_luma_dc_quant`.
  - Deblock params: `rv40_alpha_tab`, `rv40_beta_tab`, `rv40_filter_clip_tbl`.
- **Dependencies**
  - Consumed directly by `rv40.c` and RV40 deblock logic.
- **Integration role**
  - Encodes codec bitstream/domain constants used at runtime without dynamic generation.
- **Risks**
  - Table corruption or mismatch with bitstream spec would silently break decode quality.
- **Study notes**
  - Compare `alpha/beta/clip` usage in `rv40_loop_filter()` and `rv40dsp.c` strength logic.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/rv40dsp.c`

- **Purpose**
  - Software DSP kernels for RV40: qpel motion compensation, chroma MC, weighted prediction, and weak/strong deblocking primitives.
- **Important symbols/config**
  - Macro-generated MC code: `RV40_LOWPASS`, `RV40_MC`, `PIXOP2`, `RV40_CHROMA_MC`, `RV40_WEIGHT_FUNC`.
  - Deblock internals: `rv40_weak_loop_filter`, `rv40_strong_loop_filter`, `rv40_loop_filter_strength`.
  - Chroma interpolation bias: `ff_rv40_bias`.
  - Init hook: `ff_rv40dsp_init()` populates `RV34DSPContext` tables and overrides with arch-specific SIMD (`*_aarch64/arm/riscv/x86`).
- **Dependencies**
  - Reuses H.264 qpel tables (`ff_h264qpel_init`) for positions RV40 shares.
  - Uses shared utilities (`ff_crop_tab`, `rnd_avg32`, `av_assert2`, etc.).
- **Integration role**
  - Performance-critical implementation backing callbacks invoked by `rv40.c` and RV34 decode flow.
- **Risks**
  - Macro-heavy generation is hard to audit; subtle coefficient/rounding mistakes can be architecture-dependent.
  - Stack temp buffers in many MC paths (e.g., `full[SIZE*(SIZE+5)]`) increase sensitivity to size assumptions.
- **Study notes**
  - Verify pixel-exactness by comparing C path vs SIMD paths.
  - Deblocking behavior depends on both strength decision and clip limits from `rv40data.h`.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/rv40vlc2.h`

- **Purpose**
  - Large static VLC codebooks for RV40 intra prediction types and P/B macroblock type decoding.
- **Important symbols/config**
  - AIC top/mode tables: `rv40_aic_top_vlc_tab`, `aic_mode2_vlc_syms`, `aic_mode2_vlc_bits`, `aic_mode1_vlc_tabs`.
  - MB type tables: `ptype_vlc_tabs`, `btype_vlc_tabs`, escape symbol `PBTYPE_ESCAPE`.
  - Context mapping tables: `block_num_to_ptype_vlc_num`, `block_num_to_btype_vlc_num`.
- **Dependencies**
  - Loaded by `rv40_init_tables()` in `rv40.c` into runtime VLC decode tables.
- **Integration role**
  - Defines entropy coding model for core RV40 syntax elements.
- **Risks**
  - Static data correctness is critical; a single bad entry can desync bit parsing.
  - “Unused” entries in mode1 table require caller discipline (which `rv40.c` handles).
- **Study notes**
  - Pair this file with `rv40_decode_intra_types()` and `rv40_decode_mb_info()` to understand context-driven VLC selection.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/rv60data.h`

- **Purpose**
  - RV60 static tables for intra prediction angles, availability masks, quant mapping, scan/decode support, and deblock limits.
- **Important symbols/config**
  - Intra angles/inverses: `rv60_candidate_intra_angles`, `rv60_ipred_angle`, `rv60_ipred_inv_angle`.
  - Neighbor availability helpers: `rv60_avail_mask`.
  - Quant tables: `rv60_qp_to_idx`, `rv60_quants_b`, `rv60_chroma_quant_dc/ac`.
  - Coefficient decode helper map: `rv60_dsc_to_lx`.
  - Deblock thresholds/modes: `rv60_deblock_limits`.
- **Dependencies**
  - Consumed heavily by `rv60dec.c` for prediction, coefficient decoding, and deblocking.
- **Integration role**
  - Central codec constants layer for RV60 decoder logic.
- **Risks**
  - Table-driven behavior means spec mismatches are hard to debug and broadly impactful.
- **Study notes**
  - Map `rv60_deblock_limits` columns to `filter_*_edge` params to understand strength transitions by QP.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/rv60dec.c`

- **Purpose**
  - Full RealVideo 6.0 software decoder: frame/slice parsing, CU recursion, intra/inter reconstruction, MC, transform/coeff decode, deblocking, threading, and output/reference management.
- **Important symbols/config**
  - Core context/state: `RV60Context`, `ThreadContext`, `CUContext`, `MVInfo`, `PUInfo`, `Slice`.
  - Static VLC bootstrap: `gen_vlc()`, `rv60_init_static_data()`, `cbp8_vlc`, `cbp16_vlc`, `intra_coeff_vlc`, `inter_coeff_vlc`.
  - Header/slice parsing: `read_frame_header()`, `read_slice_sizes()`.
  - CU pipeline: `decode_cu_r()` + `reconstruct()` + prediction (`pred_*`) + transform path (`decode_cu_*`, `ff_rv60_idct*`).
  - Motion compensation: `luma_mc()`, `chroma_mc()`, `mc()`, MV prediction helpers.
  - Deblocking: `deblock_*` family with strength derivation from coded blocks and MV differences.
  - Threading: per-slice `decode_slice()`, `ThreadProgress`, `execute2`.
  - Codec API: `rv60_decode_init()`, `rv60_decode_frame()`, `rv60_flush()`, `rv60_decode_end()`, `ff_rv60_decoder`.
- **Dependencies**
  - RV60 tables (`rv60data.h`), VLC lens definitions (`rv60vlcs.h`), DSP IDCT (`rv60dsp.h`), generic VideoDSP edge emulation, FFmpeg threading/progress utilities.
- **Integration role**
  - Self-contained codec implementation registered as `ff_rv60_decoder`; handles DPB-like reference lifecycle for I/P/B and timestamp interpolation.
- **Risks / edge cases**
  - Very high complexity in recursive CU decode and mixed transform paths; easy to regress with refactors.
  - Multiple boundary-sensitive codepaths (emulated edges, top-right/left-down availability, slice sizes).
  - Uses intentional bug-compat behavior (`chroma_mc`: `x==3 && y==3` special case) to match RealPlayer; changing it breaks bit-exact compatibility.
  - Thread synchronization correctness depends on `ff_thread_progress_*` usage and per-CU ordering.
- **Study notes**
  - Suggested reading order: frame header/slices → `decode_slice` loop → `decode_cu_r` recursion → MC/intra/IDCT/deblock.
  - Build a small state diagram for `last_frame[CUR/LAST/NEXT]` swaps; this is key for understanding P/B output semantics.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/rv60dsp.c`

- **Purpose**
  - RV60 inverse transform kernels (4x4, 8x8, 16x16) with add-to-prediction output.
- **Important symbols/config**
  - Public routines: `ff_rv60_idct4x4_add`, `ff_rv60_idct8x8_add`, `ff_rv60_idct16x16_add`.
  - Macroized separable IDCT implementations (`IDCT4X4`, `IDCT8X8`, `IDCT16X16`) performing row/column passes.
- **Dependencies**
  - Used by `rv60dec.c` after coefficient decoding.
  - Uses clipping helpers (`av_clip_uint8`, `av_clip_intp2`).
- **Integration role**
  - Final residual reconstruction stage before deblocking/output.
- **Risks**
  - Integer scaling/rounding constants must remain exact; small changes produce visual mismatch.
  - 16x16 intermediate range control (`av_clip_intp2(...,15)`) is important for overflow safety.
- **Study notes**
  - Validate against known vectors for transform correctness and bit-exact reproducibility.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/rv60dsp.h`

- **Purpose**
  - Minimal public header exposing RV60 IDCT add APIs.
- **Important symbols/config**
  - Function declarations for 4x4/8x8/16x16 IDCT-add routines.
- **Dependencies**
  - Included by `rv60dec.c`; implemented in `rv60dsp.c`.
- **Integration role**
  - Interface boundary between RV60 decode control flow and transform DSP implementation.
- **Risks**
  - Low risk; primarily ABI/signature stability concern.
- **Study notes**
  - Keep signatures synchronized with implementation and callers during refactors.

