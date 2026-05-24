# Research: sources/multimedia/ffmpeg/libavcodec/vc1_vlc_data.h

Source group: `group-023391-ed4feb1d331e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1_pred.c`
- **Purpose:** Core VC-1 motion-vector predictor logic for progressive/frame-interlaced/field-interlaced P and B pictures.
- **Important symbols/config:** `scaleforsame_*`, `scaleforopp_*`, `ff_vc1_pred_mv`, `ff_vc1_pred_mv_intfr`, `ff_vc1_pred_b_mv`, `ff_vc1_pred_b_mv_intfi`; uses `quarter_sample`, `field_mode`, `refdist/brfd/frfd`, `range_x/range_y`, `pred_flag`, `mv_f`, `ref_field_type`.
- **Dependencies:** `VC1Context`/`MpegEncContext`; table data from `ff_vc1_field_mvpred_scales` and `ff_vc1_b_field_mvpred_scales`; bitstream decisions via `get_bits1`.
- **Integration role:** Called during macroblock decode to compute/store per-block MVs into `s->mv` and `cur_pic.motion_val`, including duplication for 1-MV/2-field cases.
- **Risks:** Heavy branch complexity around field/opposite-field scaling; neighbor indexing (`xy-wrap+off`) correctness is critical; signed-modulus MV wrap assumptions must match spec/range setup.
- **Study notes:** Trace separately for `(field_mode, pict_type, dir, mv1)` combinations; verify pullback and hybrid-pred conditions against spec references in comments.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1_pred.h`
- **Purpose:** Public interface for VC-1 MV prediction helpers plus inline B-fraction MV scaling.
- **Important symbols/config:** Declarations of the four `ff_vc1_pred_*` entry points; inline `scale_mv(value, bfrac, inv, qs)` with `B_FRACTION_DEN` compile-time branch.
- **Dependencies:** `vc1.h`, `vc1data.h`.
- **Integration role:** Shared contract between block decode logic and prediction implementation.
- **Risks:** `scale_mv` behavior depends on denominator configuration and quarter-sample flag; mismatch would skew B-frame interpolation.
- **Study notes:** Keep this header aligned with `vc1data.h`’s `B_FRACTION_DEN` and `ff_vc1_bfraction_lut` semantics.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1_vlc_data.h`
- **Purpose:** Static VLC code/bit tables for VC-1 syntax elements (imode, mbmode, mvdata, cbpcy, transform types, AC tables, etc.).
- **Important symbols/config:** Large `vc1_*_codes`/`vc1_*_bits` arrays; `vc1_ac_tables[AC_MODES][186][2]`; `ff_vc1_ac_sizes`.
- **Dependencies:** `vc1data.h` (`AC_MODES`).
- **Integration role:** Read by `vc1dec.c` static init (`ff_vlc_init_tables`) to build runtime `VLC` decode tables.
- **Risks:** Table-size/count mismatches can corrupt VLC init; data is correctness-critical and hard to review manually.
- **Study notes:** Cross-check each init call’s symbol/count/bit-width against corresponding array dimensions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1acdata.h`
- **Purpose:** AC coefficient decode metadata tables: index->(run,level-like index) mapping and delta/run refinement tables.
- **Important symbols/config:** `vc1_last_decode_table`, `vc1_index_decode_table`, `vc1_delta_level_table`, `vc1_last_delta_level_table`, `vc1_delta_run_table`, `vc1_last_delta_run_table`.
- **Dependencies:** `vc1data.h` (`AC_MODES`).
- **Integration role:** Supports higher-level AC coefficient parsing after VLC symbol extraction.
- **Risks:** Dense, mode-specific lookup tables are easy to desynchronize from VLC tables/spec.
- **Study notes:** Validate per-mode lengths against decoder loops where these tables are consumed.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1data.c`
- **Purpose:** Defines shared VC-1 constants/tables and global VLC table storage pointers.
- **Important symbols/config:** `ff_vc1_*` mode tables, framerate tables, quant tables, scan tables, `ff_vc1_dqscale`, field MV predictor scales, `ff_vc1_bfraction_lut`, `ff_vc1_ac_coeff_table` holders.
- **Dependencies:** `vc1.h`, `vc1data.h`, `vlc.h`.
- **Integration role:** Central data provider used by parser/decoder/prediction paths.
- **Risks:** Global VLC storage/pointers are process-wide; correctness depends on one-time init and immutable table data.
- **Study notes:** Pay attention to `B_FRACTION_DEN` conditional branch and interlaced scaling tables (used directly by `vc1_pred.c`).

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1data.h`
- **Purpose:** Public declarations/macros for VC-1 static tables and VLC dimensions.
- **Important symbols/config:** `extern` declarations for all `ff_vc1_*` tables; VLC bit-width macros (`VC1_*_VLC_BITS`); `B_FRACTION_DEN`; `AC_MODES`.
- **Dependencies:** `attributes_internal.h`, `rational.h`, `vlc.h`.
- **Integration role:** Shared ABI between table definitions (`vc1data.c`) and consumers (`vc1dec.c`, predictor/decoder modules).
- **Risks:** Bit-width macros must match real table data/init usage; global symbols limit per-instance customization.
- **Study notes:** This header is the authoritative map of VC-1 table interfaces and expected VLC decode widths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1dec.c`
- **Purpose:** Main VC-1/WMV3 decoder implementation (init, extradata parsing, frame decode, slice/field handling, hwaccel integration, sprite/image path, teardown).
- **Important symbols/config:** `ff_vc1_decode_init`, `ff_vc1_init_common`, `vc1_init_static`, `vc1_decode_frame`, `vc1_decode_init_alloc_tables`, codec descriptors (`ff_vc1_decoder`, `ff_wmv3_decoder`, image variants).
- **Dependencies:** Broad FFmpeg stack (`mpegvideo`, `get_bits`, `hwaccel`, DSP, VLC data headers, startcode/unescape logic).
- **Integration role:** Top-level codec entrypoint registered in libavcodec; orchestrates bitstream->picture pipeline and dispatches to block decode/prediction/DSP.
- **Risks:** Very high control-flow complexity (advanced profile markers, interlaced second-field path, slice headers, hw/sw decode split); many allocation/error paths.
- **Study notes:** Read in passes: static VLC init, extradata parsing, normal frame decode, interlaced/slice/hwaccel branches, then sprite/image special path.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1dsp.c`
- **Purpose:** C fallback DSP kernels for VC-1: inverse transforms, overlap/deblocking filters, mspel/chroma MC, sprite compositing, and DSP vtable init.
- **Important symbols/config:** `vc1_inv_trans_*`, `vc1_*_overlap`, `vc1_*_loop_filter*`, macro-generated `put/avg_vc1_mspel_*`, chroma MC helpers, sprite helpers, `ff_vc1dsp_init`.
- **Dependencies:** `vc1dsp.h`, `vc1_common.h` (unescape), `startcode.h`, generic DSP helpers (`rnd_avg`, `qpeldsp`, `h264chroma`), architecture-specific init hooks.
- **Integration role:** Provides function-pointer implementations used by decoder hot paths; overridden by SIMD backends when available.
- **Risks:** Rounding/clip edge behavior is spec-sensitive; macro-generated variants increase maintenance burden; relies on caller-side border safety.
- **Study notes:** Compare C kernels with arch-optimized versions for behavioral parity, especially mspel filtering and loop-filter thresholds.

## FILE: `sources/multimedia/ffmpeg/libavcodec/vc1dsp.h`
- **Purpose:** VC-1 DSP interface definition.
- **Important symbols/config:** `VC1DSPContext` function pointer layout (transforms, overlap/filter, mspel/chroma MC, sprite ops, startcode candidate scan, unescape); arch init function declarations.
- **Dependencies:** `hpeldsp.h`, `h264chroma.h`.
- **Integration role:** Contract between decoder code and C/SIMD DSP implementations.
- **Risks:** Function table indexing contracts (`[2][16]` mspel tables, chroma table slots) must stay synchronized with call sites.
- **Study notes:** Useful as a map of all performance-critical primitives the VC-1 decoder expects.

