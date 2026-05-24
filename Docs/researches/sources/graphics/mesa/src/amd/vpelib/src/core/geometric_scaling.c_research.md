# Research: sources/graphics/mesa/src/amd/vpelib/src/core/geometric_scaling.c

Source group: `group-020760-7787146dac45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vpelib/src/core/3dlut_builder.c`
- `Purpose`: Converts user-provided 3D LUT samples (`uint16_t* rgb_lib`) into VPE’s tetrahedral LUT layout (`lut0..lut3`) for hardware programming.
- `Important symbols/config`: `vpe_convert_to_tetrahedral`, `convert_3dlut_to_tetrahedral_params`, LUT dims (`9/17/33`), `LUT3D_SIZE_*`, `use_12bits=true`.
- `Dependencies`: `3dlut_builder.h`, allocator helpers (`vpe_zalloc`, `vpe_free`), assert path (`VPE_ASSERT`), `struct vpe_3dlut`.
- `Integration role`: Called from color pipeline (`vpe_color_update_3dlut`) when 3DLUT cache miss or UID change occurs.
- `Risks`: Assumes incoming LUT memory layout/order matches `ind_lut = 3*(b + dim*g + dim*dim*r)`; mismatch yields color distortion. Error path relies on assert + `false` return.

## `sources/graphics/mesa/src/amd/vpelib/src/core/background.c`
- `Purpose`: Builds background fill segments and command entries for uncovered output regions (“gaps”).
- `Important symbols/config`: `vpe_create_bg_segments`, `vpe_find_bg_gaps`, `vpe_full_bg_gaps`, chroma subsample divisors (`src_h_div/src_v_div/dst_*`), fixed taps/inits, `VPE_MIN_VIEWPORT_SIZE`.
- `Dependencies`: `vpe_priv` resource callbacks (`get_bg_stream_idx`, `split_bg_gap`), format helpers (`vpe_is_yuv420/422`), command vector push.
- `Integration role`: Produces synthetic background stream operations when primary content doesn’t fully cover target rect.
- `Risks`: Gap splitting depends on hardware max viewport width and instance multiple; fallback forces full background segmentation, which may hide partial-coverage logic bugs.

## `sources/graphics/mesa/src/amd/vpelib/src/core/color.c`
- `Purpose`: Main color-management orchestrator: CSC selection, degamma/regamma updates, gamut remap, 3DLUT/shaper setup, HDR whitepoint/tonemap support.
- `Important symbols/config`: dirty-bit tracking (`color_space`, `transfer_function`), LUT caching flags, `vpe_color_update_color_space_and_tf`, `vpe_color_update_movable_cm`, `build_scale_and_bias`, `vpe_color_get_color_space_and_tf`.
- `Dependencies`: `color_gamma`, `color_cs`, `color_gamut`, `3dlut_builder`, `shaper_builder`, geometric-scaling hooks, resource callbacks (`update_blnd_gamma`, `update_output_gamma`, `calculate_shaper`).
- `Integration role`: Central control plane between stream/output metadata and low-level programmable blocks (DPP/MPC/OPP paths).
- `Risks`: Many feature interactions (GDS, 3DLUT compound, DMA LUT, caching) make state transitions fragile; several paths bypass processing (HLG/FP16/geometric) and require careful expectation management.

## `sources/graphics/mesa/src/amd/vpelib/src/core/color_bg.c`
- `Purpose`: Background-color conversion utilities across YUV/RGB, range handling, de-gamma, inverse gamut compensation for tone-mapped paths.
- `Important symbols/config`: large static CSC matrix tables (`bgcolor_to_rgbfull_table`, `bgcolor_format_range_inversion`, `bgcolor_color_space_table`), `vpe_bg_csc`, `vpe_bg_degam`, `vpe_bg_format_and_limited_conversion`.
- `Dependencies`: `vpe_priv.h`, transfer-function enums, `vpe_get_range_type`.
- `Integration role`: Ensures programmed background color visually matches pipeline/output color transforms.
- `Risks`: Table-driven approach is sensitive to indexing and coverage. `arr_size` constants in lookup loops are small relative to table declarations, which looks error-prone and worth focused validation.

## `sources/graphics/mesa/src/amd/vpelib/src/core/color_cs.c`
- `Purpose`: Computes input CSC matrices with optional user color adjustments (brightness/contrast/hue/saturation), including YUV-specific adjustment embedding.
- `Important symbols/config`: `vpe_color_calculate_input_cs`, `translate_blt_to_internal_adjustments`, `calculate_rgb_matrix_legacy`, `calculate_yuv_matrix`, optional matrix scaling (`vpe_scale_csc_matrix`).
- `Dependencies`: fixed-point math helpers, conversion helpers (`conv_convert_float_matrix`), format/range checks from `common`.
- `Integration role`: Supplies adjusted ICSC matrix data consumed by main color update flow.
- `Risks`: Legacy coefficient-heavy math is hard to audit; bright-range scaling for studio formats uses approximations (`1.16`, `1.066`) and can drift against shader/hardware expectations.

## `sources/graphics/mesa/src/amd/vpelib/src/core/color_gamma.c`
- `Purpose`: Generates degamma/regamma transfer curves (sRGB/BT709/BT1886/PQ/linear) using distributed hardware points.
- `Important symbols/config`: one-time X-point distributions (`coordinates_x`, `coordinates_x_degamma`), `vpe_compute_pq`, `vpe_color_calculate_degamma_params`, `vpe_color_calculate_regamma_params`.
- `Dependencies`: fixed-point library, precomputed table infrastructure (`color_table`), `vpe_priv` HDR normalization.
- `Integration role`: Curve generator feeding transfer-function programming in input/output color stages.
- `Risks`: Numerical stability/performance around `pow` is explicitly managed; precision shortcuts and region-specific logic are complex and should be regression-tested on HDR edge ranges.

## `sources/graphics/mesa/src/amd/vpelib/src/core/color_gamut.c`
- `Purpose`: Builds gamut remap matrices between source/destination color spaces via chromaticity/white-point math.
- `Important symbols/config`: predefined gamut/white-point tables, matrix inversion/multiplication helpers, `vpe_color_update_gamut`.
- `Dependencies`: fixed-point ops, `vpe_priv` logging/assert, color-space enum mapping.
- `Integration role`: Enables/removes gamut remap during color pipeline updates depending on cs mismatch and bypass flags.
- `Risks`: Unsupported/unknown color spaces assert and fail; matrix inversion can fail on degenerate input, returning error status.

## `sources/graphics/mesa/src/amd/vpelib/src/core/color_table.c`
- `Purpose`: Stores global precomputed PQ/dePQ fixed-point tables and init state flags.
- `Important symbols/config`: `pq_table`, `de_pq_table`, `vpe_color_is_table_init`, `vpe_color_get_table`, `vpe_color_set_table_init_state`.
- `Dependencies`: `color_table.h`, fixed31_32 definitions.
- `Integration role`: Shared cache for gamma builders to avoid repeated expensive computations.
- `Risks`: Global mutable state implies thread-safety concerns if multiple contexts mutate init flags concurrently.

## `sources/graphics/mesa/src/amd/vpelib/src/core/common.c`
- `Purpose`: Core utility layer for format classification, capability validation, alignment helpers, scan/mirror mapping, and feature support checks.
- `Important symbols/config`: extensive `vpe_is_*` format predicates, `vpe_check_input_support`, `vpe_check_output_support`, `vpe_check_tone_map_support`, `vpe_align_seg`, `vpe_get_scan_direction`.
- `Dependencies`: `vpe_priv`, hardware capability/check callbacks, address/surface structs.
- `Integration role`: Front-door validator and shared helpers used across pipeline assembly and resource programming.
- `Risks`: High branching and duplicated format taxonomy create maintenance risk. `vpe_find_color_space_from_table` appears to compare the wrong table element repeatedly (likely bug).

## `sources/graphics/mesa/src/amd/vpelib/src/core/config_writer.c`
- `Purpose`: Writes GPU configuration packets (direct/indirect/3DLUT fast-load) into command buffer with alignment, overflow handling, and callbacks.
- `Important symbols/config`: `config_writer_set_type`, `config_writer_fill*`, `config_writer_complete`, max packet sizes (`MAX_DIRECT_CONFIG_SIZE`, `MAX_INDIRECT_CONFIG_SIZE`), `gpu_addr_alignment`.
- `Dependencies`: register helpers/macros (`VPE_DIR_CFG_CMD_HEADER`, etc.), `vpe_buf`, `vpe_assert`.
- `Integration role`: Low-level serialization boundary between computed pipeline state and hardware-consumable command stream.
- `Risks`: Header/data size math must stay exact; partial writes or wrong completion ordering can corrupt packet stream.

## `sources/graphics/mesa/src/amd/vpelib/src/core/geometric_scaling.c`
- `Purpose`: Implements geometric scaling mode policy and state transitions.
- `Important symbols/config`: `vpe_geometric_scaling_feature_skip`, `vpe_validate_geometric_scaling_support`, `vpe_update_geometric_scaling`.
- `Dependencies`: `vpe_priv`, build-param stream metadata.
- `Integration role`: Forces compatibility mode (disable tone map/gamut/regamma/blending) for multi-pass scaling use cases and tracks first/last pass behavior.
- `Risks`: Behavior intentionally overrides user color settings; misuse can silently alter output appearance if geometric flag is set unexpectedly.

## `sources/graphics/mesa/src/amd/vpelib/src/core/mpc.c`
- `Purpose`: Provides output CSC matrix lookup tables for MPC based on color gamut family and range quantization.
- `Important symbols/config`: `output_csc_2d_matrix`, `get_color_gamut_type`, `vpe_find_color_matrix`, range from `vpe_get_range_type`.
- `Dependencies`: `vpe_priv.h`, color/range enums.
- `Integration role`: Supplies prequantized matrix register values for output color conversion programming.
- `Risks`: Pure table lookup; correctness depends on complete enum mapping and proper range selection for bit depth/limited modes.

