# Research: sources/multimedia/ffmpeg/libavcodec/vvc/intra_template.c

Source group: `group-023472-33541235874f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/vvc/intra_template.c`

- **Purpose**: Core VVC intra prediction DSP implementation (bit-depth templated) covering CCLM chroma prediction, LMCS chroma residual scaling, reference-edge preparation, planar/DC/angular/MIP predictors, and PDPC post-filtering.
- **Important symbols/config**:
  - `FUNC(...)` + `bit_depth_template.c`: generates per-bit-depth variants.
  - `intra_cclm_pred`, `cclm_get_params`, `cclm_select_samples`: CCLM model parameter derivation from boundary luma/chroma samples.
  - `lmcs_derive_chroma_scale`, `lmcs_scale_chroma`: per-VPDU chroma residual scaling.
  - `prepare_intra_edge_params`: derives/refines top/left reference arrays, including filtering and angular extension.
  - `intra_pred`: main dispatcher to `vvcdsp.intra.*` function pointers.
  - `pred_planar`, `pred_dc`, `pred_v`, `pred_h`, `pred_angular_v/h`, `pred_mip`: actual predictors.
  - `ff_vvc_intra_dsp_init`: wires function pointers into DSP context.
- **Dependencies**:
  - SPS/PPS/frame state (`VVCSPS`, `VVCPPS`, `VVCFrameContext`), neighbor availability from `intra_utils.c`, DSP tables (`ff_vvc_intra_luma_filter`, MIP matrices), and macros like `CLIP`, `POS`.
- **Integration role**:
  - This is the intra reconstruction engine called during CU decode; it consumes already reconstructed neighbors and writes predicted samples into frame planes before residual add/recon stages.
- **Risks/edge cases**:
  - Heavy pointer arithmetic with negative indices around borders; correctness depends on accurate availability flags and CTU/tile boundary handling.
  - CCLM sample selection and parameter derivation has multiple mode-specific branches; regressions likely if availability logic changes.
  - PDPC and reference filtering are mode/size gated; subtle off-by-one or wrong gating can cause visual artifacts.
- **Study notes**:
  - Read in order: `intra_pred` → `prepare_intra_edge_params` → predictor function.
  - For chroma CCLM, trace `intra_cclm_pred` end-to-end (`get_luma_rec_pixels` → `get_params` → `linear_pred`).
  - Keep spec references in comments (8.4.5.x / 8.7.5.3) aligned with branch behavior.

## `sources/multimedia/ffmpeg/libavcodec/vvc/intra_utils.c`

- **Purpose**: Utility derivations for intra prediction: MIP size ID, PDPC/nscale decisions, angle math, reference filtering flag, wide-angle remapping, and top/left reconstructed-sample availability queries.
- **Important symbols/config**:
  - `ff_vvc_get_top_available`, `ff_vvc_get_left_available`: availability lengths honoring CTU/tile/WPP/subsample constraints.
  - `ff_vvc_intra_pred_angle_derive`, `ff_vvc_intra_inv_angle_derive`: angular mapping/inversion.
  - `ff_vvc_need_pdpc`, `ff_vvc_nscale_derive`.
  - `ff_vvc_ref_filter_flag_derive`: bsearch against a mode list.
  - `ff_vvc_wide_angle_mode_mapping`.
- **Dependencies**:
  - `VVCLocalContext` reconstructed-area tracking (`lc->ras`), SPS/PPS geometry, CU mode info.
- **Integration role**:
  - Shared decision/geometry layer used by intra DSP (`intra_template.c`) and mode-control logic.
- **Risks/edge cases**:
  - Availability logic is boundary-critical; wrong tile/CTU checks propagate into bad reads in predictors.
  - `ff_vvc_ref_filter_flag_derive` depends on sorted static table for `bsearch`.
- **Study notes**:
  - Treat this file as the authoritative source for “can I read this neighbor?” decisions.
  - Validate assumptions with chroma subsampling (`hshift/vshift`) paths.

## `sources/multimedia/ffmpeg/libavcodec/vvc/itx_1d.c`

- **Purpose**: 1D inverse transform kernels for VVC residual reconstruction: DCT-II (2..64), DST-VII, DCT-VIII, and inverse LFNST.
- **Important symbols/config**:
  - `ff_vvc_inv_dct2_{2,4,8,16,32,64}`: hand-optimized partial-butterfly implementations.
  - `G2/G4/G8/G16` + `nz`: skip higher-order terms when non-zero count is small.
  - `matrix_mul`, `inv_dst7`, `inv_dct8`: table-driven transforms for DST7/DCT8.
  - `ff_vvc_inv_lfnst_1d`: LFNST using transform-set index by intra mode.
- **Dependencies**:
  - Transform tables in `data.h` (`ff_vvc_dct8_*`, `ff_vvc_dst7_*`, `ff_vvc_lfnst_*`), clip/log helpers from libavutil.
- **Integration role**:
  - Called by inverse transform stage before adding prediction; critical for performance and numerical conformance.
- **Risks/edge cases**:
  - Large integer accumulations; relies on later range control and clipping discipline.
  - `ff_vvc_inv_dct2_64` assumes high-frequency inputs are zero (commented spec assumption); caller contract matters.
  - `matrix_mul` temp buffer is fixed 16 entries, so only safe for configured DST7/DCT8 sizes.
- **Study notes**:
  - Start with 4/8-point DCT2 to understand factorization pattern, then scale up.
  - Verify `nz` propagation from caller when debugging mismatches.

## `sources/multimedia/ffmpeg/libavcodec/vvc/itx_1d.h`

- **Purpose**: Public interface for VVC 1D inverse-transform routines.
- **Important symbols/config**:
  - Function type macro `vvc_itx_1d_fn(name)` and typedef `vvc_itx_1d_fn`.
  - Prototypes for DCT2, DST7, DCT8 kernels and `ff_vvc_inv_lfnst_1d`.
- **Dependencies**:
  - Basic C types only (`stdint.h`, `stddef.h`).
- **Integration role**:
  - Shared contract between transform implementation and decode/recon pipeline.
- **Risks/edge cases**:
  - Signature consistency is crucial; all kernels rely on `stride` and `nz` semantics being honored by callers.
- **Study notes**:
  - Useful quick map of supported transform families/sizes.

## `sources/multimedia/ffmpeg/libavcodec/vvc/mvs.c`

- **Purpose**: Motion-vector derivation and storage engine for inter prediction, including merge/MVP, temporal colocated scaling, affine/subblock modes, GPM, IBC, and HMVP list maintenance.
- **Important symbols/config**:
  - Core helpers: `ff_vvc_mv_scale`, `ff_vvc_round_mv`, `ff_vvc_clip_mv`, `mv_compression`.
  - Merge path: `mv_merge_mode` + spatial/temporal/history/pairwise/zero candidate builders.
  - MVP path: `mvp` + spatial/temporal/history candidate functions.
  - Affine path: control-point derivation from neighbors, constructed candidates, subblock MV generation (`ff_vvc_store_sb_mvs`, `ff_vvc_affine_mvp`).
  - IBC path: `ff_vvc_mvp_ibc`, `ff_vvc_luma_mv_merge_ibc`, CTB-span validation.
  - State update/storage: `ff_vvc_set_mvf`, `ff_vvc_store_mv`, `ff_vvc_store_mvf`, `ff_vvc_update_hmvp`.
- **Dependencies**:
  - CU/PU/frame tables (`tab.mvf`, `tab.cp_mv`, `tab_dmvr_mvf`, `tab.mmi`), reference lists/POCs, SPS/PPS geometry, neighbor availability metadata.
- **Integration role**:
  - Feeds inter predictor with final MVs/ref indices and populates frame-level MV maps used by later blocks and temporal tools.
- **Risks/edge cases**:
  - High branch complexity with many spec conditionals; easy regression surface.
  - Coordinate clipping/rounding and CTB/subpicture boundary logic are correctness-critical.
  - HMVP list update ordering/dedup affects coding efficiency and bit-exact behavior.
  - IBC constraints (same-CTB region) are enforced late; failures are decode-fatal.
- **Study notes**:
  - Follow three top-level flows separately: merge, MVP, affine/sbtmvp.
  - Keep macro expansions (`TAB_MVF`, `DERIVE_TEMPORAL_COLOCATED_MVS`) in mind when tracing.

## `sources/multimedia/ffmpeg/libavcodec/vvc/mvs.h`

- **Purpose**: Public API for MV derivation, merge modes, affine/subblock handling, storage, and utility operations.
- **Important symbols/config**:
  - Exposes all key entry points used by CU/PU decode: `ff_vvc_luma_mv_merge_mode`, `ff_vvc_mvp`, `ff_vvc_affine_mvp`, IBC variants, storage/HMVP update helpers.
- **Dependencies**:
  - `ctu.h` types (`Mv`, `MvField`, `MotionInfo`, `PredictionUnit`, `VVCLocalContext`).
- **Integration role**:
  - Interface boundary between syntax decoding/control logic and MV algorithm implementation.
- **Risks/edge cases**:
  - API consumers must supply correct mode flags/indices; many functions assume caller pre-initialized neighbor availability.
- **Study notes**:
  - Good checklist for what motion tools the decoder supports.

## `sources/multimedia/ffmpeg/libavcodec/vvc/ps.c`

- **Purpose**: Parameter-set and header parsing/derivation for VVC decode state: SPS/PPS/PH/SH plus APS payloads (ALF/LMCS/scaling lists), and frame-level parameter binding.
- **Important symbols/config**:
  - SPS derive pipeline: bit depth/pixfmt mapping, chroma QP tables, inter limits, partition constraints, LADF.
  - PPS derive pipeline: picture/tile geometry, CTU/slice maps, subpicture boundaries, wraparound offset.
  - PH derive: POC computation, weighted prediction table, virtual boundaries, max subblock-merge candidates.
  - LMCS: LUT derivation (`lmcs_derive_lut`) and chroma scale coefficients.
  - APS decode: `aps_decode_alf`, scaling-list reconstruction (`scaling_derive`), LMCS APS refs.
  - SH derive: slice address mapping, ALF APS validation, QP/deblock/partition constraints, entry points.
  - Lifecycle: `ff_vvc_decode_frame_ps`, `ff_vvc_decode_sh`, `ff_vvc_ps_uninit`, refstruct-managed frees.
- **Dependencies**:
  - Raw parsed syntax (`H266Raw*` from CBS), FFmpeg refstruct/memory utilities, static tables in `data.h`, codec context for exported stream params.
- **Integration role**:
  - Central normalization layer turning bitstream syntax into decoder-ready derived state used across intra/inter/transform/filter stages.
- **Risks/edge cases**:
  - Many validity checks are strict and return `AVERROR_INVALIDDATA`; malformed stream handling is concentrated here.
  - Complex tile/slice/subpicture mapping is error-prone and impacts addressing everywhere else.
  - APS/SPS/PPS replacement with “in-use” constraints can cause hard failures if stream redefines active IDs.
- **Study notes**:
  - Trace startup in this order: `decode_ps` → `decode_frame_ps` → `decode_sh`.
  - For visual/tool mismatches, verify derived geometry (ctb maps, subpic bounds) first.

## `sources/multimedia/ffmpeg/libavcodec/vvc/ps.h`

- **Purpose**: Core VVC parameter/header data model and parser API declarations.
- **Important symbols/config**:
  - Macros for NAL/slice classes (`IS_IDR`, `IS_CRA`, `IS_I/P/B`, recovery macros).
  - Derived-state structs: `VVCSPS`, `VVCPPS`, `VVCPH`, `VVCSH`, `VVCALF`, `VVCScalingList`, `VVCLMCS`, `VVCParamSets`, `VVCFrameParamSets`.
  - Limits/constants for LMCS, ALF, scaling-list IDs/sizes.
  - Public parse/decode APIs: `ff_vvc_decode_frame_ps`, `ff_vvc_decode_aps`, `ff_vvc_decode_sh`, cleanup functions.
- **Dependencies**:
  - CBS H.266 structures and `libavcodec/vvc.h`.
- **Integration role**:
  - Shared schema contract across the VVC decoder; most other modules read derived values from these structs.
- **Risks/edge cases**:
  - Structural changes here ripple widely; field semantics must stay aligned with derive logic in `ps.c`.
- **Study notes**:
  - Use this header as the map of “derived fields” vs raw syntax references to understand where each runtime value originates.

