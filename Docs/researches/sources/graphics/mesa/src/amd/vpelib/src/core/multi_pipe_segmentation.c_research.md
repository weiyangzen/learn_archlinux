# Research: sources/graphics/mesa/src/amd/vpelib/src/core/multi_pipe_segmentation.c

Source group: `group-020761-441431e92bdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vpelib/src/core/multi_pipe_segmentation.c`

- **Purpose**: Implements Multi-Pipe Segmentation (MPS) planning for VPE: split combined destination coverage into sections/segments, enforce hardware constraints, and emit per-segment command metadata for compositing/blending.
- **Important symbols/config**:
  - `MPS_INITIAL_SECTION_SIZE`, `VPE_MIN_VIEWPORT_SIZE`, `OPTIMAL_MIN_PERFORMACE_MODE_SIZE`, `VPE_NO_ALIGNMENT`.
  - Core builders: `vpe_mps_build_mps_ctx`, `mps_create_initial_sections`, `mps_merge_sections_under_optimal_size`, `mps_align_sections`, `mps_segmentation_algo`, `calculate_segment_widths`.
  - Command emitters: `fill_mps_blending_cmd_info`, `fill_mps_performance_cmd_info`, `vpe_fill_mps_blend_cmd_info`.
  - Capability/policy gates: `vpe_is_mps_possible`, `get_num_3dlut_required`.
  - Lifecycle: `vpe_init_mps_ctx`, `vpe_clear_mps_ctx`, `vpe_free_mps_ctx`, `vpe_mps_get_num_segs`.
- **Dependencies**:
  - Internal containers/helpers (`vpe_vector_*`, `int_divide_with_ceil`, `min/max`, asserts).
  - Resource caps (`num_dpp`, `num_mpc_3dlut`), FROD, stream LUT/UID fields, scaler/segment context, OPP recout adjustment utilities (`vpe20_update_recout_dst_viewport`, bg fill helpers).
- **Integration role**:
  - Central bridge between stream geometry and final `vpe_cmd_info` command stream.
  - Couples tightly with stream setup (`stream_ctx->segment_ctx`), resource limits, and debug policy (`multi_pipe_segmentation_policy`, `opp_background_gen`).
- **Risks / edge cases**:
  - Many iterative “repeat until stable” loops; correctness depends on monotonic shrink/merge assumptions.
  - Heavy reliance on assertions for impossible states; production behavior depends on assert policy.
  - Alignment math is delicate; one suspicious expression in `enforce_minimum_viewport_size_for_rect_in_seg` sets `*seg_right_x = dst_rects[i].x * (dst_rects[i].x / recout_width_alignment)` (looks unlike typical align-down formula).
  - Shared ownership of `section->command_vector` reused across clears/frees is fragile but explicitly handled.
- **Study notes**:
  - Read in phases: section creation → section optimization/alignment → segmentation per section → command packing.
  - Track invariants: contiguous x coverage, per-stream segment counts, minimum src/dst viewport sizes, per-command LUT/pipe limits.

---

## `sources/graphics/mesa/src/amd/vpelib/src/core/resource.c`

- **Purpose**: Resource and stream-context orchestration layer: IP-specific resource construction, stream/segment allocation, scaling math, clipping, and common capability/validation helpers.
- **Important symbols/config**:
  - `debug_defaults` includes MPS policy defaults (`multi_pipe_segmentation_policy=1`, `opp_background_gen=0`, subsampling quality).
  - IP dispatch: `vpe_resource_parse_ip_version`, `vpe_construct_resource`, `vpe_destroy_resource`, `vpe_get_capability`, `vpe_setup_check_funcs`.
  - Context lifecycle: `vpe_alloc_stream_ctx`, `vpe_free_stream_ctx`, `vpe_alloc_segment_ctx`, `free_stream_ctx`, config vector create/destroy.
  - Scaling path: `vpe_resource_build_scaling_params`, `calculate_recout`, `calculate_inits_and_viewports`, `vpe_calculate_scaling_ratios`.
  - Misc policy helpers: `vpe_get_recout_width_alignment`, `vpe_should_generate_cmd_info`, clipping/validity/scaling checks.
- **Dependencies**:
  - Versioned backend modules (`vpe10/11/20_resource.*`), DPP tap validator, fixed-point utilities, MPS APIs (`multi_pipe_segmentation.h`).
- **Integration role**:
  - Provides foundational allocation/state for all streams before command generation.
  - Determines alignment rules consumed by MPS and visual-confirm code.
  - Converts build params + stream geometry into validated scaler programming data.
- **Risks / edge cases**:
  - Complex free paths with many optional allocations/caches; leak/double-free risks if ownership changes.
  - Scaling/viewport math sensitive to rotation/mirror and subsampled formats.
  - `vpe_should_generate_cmd_info` intentionally suppresses non-parent MPS stream command generation; misuse of `mps_parent_stream` can hide outputs.
- **Study notes**:
  - Follow lifecycle order: construct resources → allocate streams/segments → build scaling → command emission → reclaim/free.
  - Compare recout alignment decisions here against MPS section/segment alignment behavior.

---

## `sources/graphics/mesa/src/amd/vpelib/src/core/shaper_builder.c`

- **Purpose**: Builds shaper PWL tables and corner-point metadata for tone/gamma shaping (linear and normalized-PQ paths), including special 17-in-33 LUT indexing behavior.
- **Important symbols/config**:
  - `vpe_get_shaper_index_mode` (`SHAPER_INDEX_MODE_17IN33LUT` vs default).
  - Property calculators: `calculate_shaper_properties_const_hdr_mult`, `calculate_shaper_properties_variable_hdr_mult`.
  - Segment distribution: `build_shaper_2_2_segments_distribution` (uses fixed 34-entry proposal).
  - Main builder: `vpe_build_shaper`.
- **Dependencies**:
  - Custom float converters (`vpe_convert_to_custom_float_*`, `vpe_from_1_6_12_to_double`), fixed-point/PQ helpers (`vpe_compute_pq`, `vpe_fixpt_*`, `vpe_to_fixed_point`), transfer function enums.
- **Integration role**:
  - Produces `pwl_params` consumed by color pipeline hardware configuration for shaper stage.
- **Risks / edge cases**:
  - Hard limits around exponent span (`num_exp <= 34`) and conversion failures can abort build.
  - Behavior differs materially for const-vs-variable HDR multiplier and normalized PQ.
  - Distribution table is fixed; assumptions about region count and segment density are baked in.
- **Study notes**:
  - Verify table output via `hw_points_num`, `arr_curve_points[*].offset/segments_num`, and delta fields.
  - For debugging image tone issues, inspect `normalized_factor` and corner-point conversions first.

---

## `sources/graphics/mesa/src/amd/vpelib/src/core/vpe_scl_filters.c`

- **Purpose**: Static coefficient bank for scaler filters (2/4/6/8 tap, 64 phase) and selectors based on scaling ratio.
- **Important symbols/config**:
  - Coefficient arrays: bilinear 2-tap and Modified Lanczos variants for upscale / ~1.166 / ~1.499 / ~1.833 input:output ratios.
  - Selectors: `vpe_get_filter_4tap_64p`, `vpe_get_filter_6tap_64p`, `vpe_get_filter_8tap_64p`, plus `vpe_get_filter_2tap_64p`, `vpe_get_2tap_bilinear_64p`.
- **Dependencies**:
  - `fixed31_32` ratio compare helpers from `transform.h`.
- **Integration role**:
  - Read-only lookup source used by scaler programming to choose phase/tap kernel without runtime synthesis.
- **Risks / edge cases**:
  - Threshold bucketization is coarse (three downscale buckets + upscale); quality tradeoffs near boundaries.
  - Any coefficient corruption directly affects image sharpness/ringing.
- **Study notes**:
  - Ratios are compared against `1`, `4/3`, `5/3`; confirm caller ratio convention (input/output) matches comments.

---

## `sources/graphics/mesa/src/amd/vpelib/src/core/vpe_spl_translation.c`

- **Purpose**: Translation layer between VPE-native scaler/color structures and SPL interface structures, including format/CS/TF mapping and scan-direction handling.
- **Important symbols/config**:
  - Constant `SHARPNESS_RANGE`.
  - Mapping helpers: `get_spl_format`, `get_spl_tf_type`, `get_spl_tf`, `get_spl_cs`, `get_spl_rotation`, `vpe_get_vp_scan_direction`.
  - Data translators: `vpe_spl_scl_to_vpe_scl`, `vpe_scl_to_dscl_bg`.
  - Input init path: `vpe_init_spl_in`, `determine_opp_recout_adjust`.
- **Dependencies**:
  - SPL structs/enums, VPE color helpers, clipping, fixed-point conversion helpers, OPP/FMT extra-pixel query via `opp->funcs->get_fmt_extra_pixel`.
- **Integration role**:
  - Normalizes VPE stream/output state into SPL request fields and maps SPL outputs back to VPE scaler programming.
  - Critical for subsampled output seam expansion (`opp_recout_adjust`) and boundary mode selection.
- **Risks / edge cases**:
  - Large enum mapping switches; missing/new formats can silently map to unknown/invalid.
  - Rotation/mirror interplay is subtle; wrong mapping causes viewport/seam errors.
  - In `determine_opp_recout_adjust`, one branch sets `stream_ctx->left` in a “right-side” orthogonal case, worth double-check.
- **Study notes**:
  - For seam artifacts, inspect `opp_recout_adjust`, boundary flags (`left/right`), and clip rect derivation.
  - Validate format and cositing mapping first when SPL output disagrees with VPE expectations.

---

## `sources/graphics/mesa/src/amd/vpelib/src/core/vpe_visual_confirm.c`

- **Purpose**: Debug visualization overlay generation (“visual confirm”) using background segments to encode input/output format and pipe usage.
- **Important symbols/config**:
  - Gating: `should_generate_visual_confirm`, debug flags in `visual_confirm_params`.
  - Segment math: `get_visual_confirm_segs_count`, `vpe_get_visual_confirm_total_seg_count`.
  - Generators: `vpe_create_visual_confirm_segs`, `generate_pipe_segments`.
  - Color coding: `vpe_get_visual_confirm_color` maps many pixel formats (+ HDR/3DLUT cases) to distinct colors.
- **Dependencies**:
  - Resource hooks (`create_bg_segments`, `bg_color_convert`), command vector traversal, alignment helper `vpe_get_recout_width_alignment`.
- **Integration role**:
  - Post-build debug augmentation pass adding BG commands for on-screen diagnostics.
- **Risks / edge cases**:
  - Additional commands depend on target height guards; small targets skip overlays.
  - Pipe visualization assumes limited input index handling (`0/1`, assert otherwise).
  - Color conversion to output space can alter perceived debug colors; FP16 output applies extra scaling hack.
- **Study notes**:
  - Useful to validate segmentation/pipe assignment visually; correlate generated BG ops (`VPE_CMD_OPS_BG_VSCF_*`) with command stream order.

