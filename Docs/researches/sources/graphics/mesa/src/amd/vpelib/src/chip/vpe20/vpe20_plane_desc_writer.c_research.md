# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_plane_desc_writer.c

Source group: `group-020754-63a6d978115e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_cdc_be.c`
- **Purpose:** VPE2 CDC backend programming: global control/sync and P2B (pixel-to-block) format/xbar/tile/start configuration.
- **Key symbols/config:** `cdc_func`; `vpe20_cdc_program_control`; `vpe20_cdc_program_global_sync`; `vpe20_cdc_program_p2b_config`; `enum mux_sel`; large `format -> p2b_format_sel` mapping; `VPCDC_BE0_P2B_*` fields.
- **Dependencies:** `vpe_is_yuv422`, `vpe_is_yuv_packed`, `vpe_get_element_size_in_bytes`, pixel-format/swizzle enums, `REG_SET_*` register macros.
- **Integration role:** Called through `cdc_be->funcs` from resource/backend programming path to match memory layout + channel ordering before backend processing.
- **Risks:** Large switch tables are drift-prone; default `VPE_ASSERT(0)` means unsupported formats fail hard; x-start modulo/divide logic for packed 422 is easy to regress.
- **Study notes:** Compare FE/BE crossbar mappings for each format; verify packed 422 handling and linear/tiled x-start math against hardware spec.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_cdc_fe.c`
- **Purpose:** VPE2 CDC frontend setup: surface format/rotation/mirror/swizzle, crossbar channel mapping, viewports, and 3DLUT fast-load config.
- **Key symbols/config:** `cdc_fe_func`; `vpe20_cdc_program_surface_config`; `vpe20_cdc_program_crossbar_config`; `vpe20_cdc_program_viewport`; `vpe20_program_3dlut_fl_config`.
- **Dependencies:** `vpe20_get_hw_surface_format`, format enums, `vpe_rect`, LUT structs, `REG_SET_*`.
- **Integration role:** FE register programming step before DPP/scaler and command emission; wired via `vpe20_construct_cdc_fe`.
- **Risks:** `viewport`/`viewport_c` are dereferenced without null checks; partial crossbar remap list can miss newer formats.
- **Study notes:** FE crossbar policy is simpler than BE’s; keep an explicit FE/BE mapping matrix during debugging.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_cmd_builder.c`
- **Purpose:** Core VPE2 command assembly: command descriptor, plane descriptors, config reuse logic, frontend/backend sequencing.
- **Key symbols/config:** `vpe20_build_vpe_cmd`, `vpe20_build_plane_descriptor`, `get_np_and_subop`, `vpe_get_element_size`, histogram destination writes, `CONFIG`/descriptor writer interactions.
- **Dependencies:** `vpe_priv` resource hooks (`program_frontend/backend/fastload/reset_pipes`), `vpe_desc_writer`, `plane_desc_writer`, stream/output contexts, format helper predicates.
- **Integration role:** Central orchestrator for per-command hardware programming and descriptor emission; bridges high-level `vpe_cmd_info` to low-level packet buffers.
- **Risks:** Complex reuse path + command-type mapping can desync cache/config ordering; many 16-bit casts (pitch/viewport) can truncate; histogram offset math depends on surface bounds and pipe count assumptions.
- **Study notes:** Start tracing at `vpe20_build_vpe_cmd` then follow FE reuse branches and BE `seg_only`; separately trace plane descriptor paths by address type (grph/video/planar).

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_config_writer.c`
- **Purpose:** VPE2 config writer initialization.
- **Key symbols/config:** `vpe20_config_writer_init` sets `gpu_addr_alignment = 0x3F` (64-byte alignment).
- **Dependencies:** `struct config_writer`.
- **Integration role:** Establishes alignment contract used by command/config packet emission.
- **Risks:** Minimal file; wrong alignment constant would silently break hardware parsing.
- **Study notes:** Cross-check with plane/config descriptor alignment checks elsewhere.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_dpp.c`
- **Purpose:** DPP v2 function table + CNV/color-key/clock/histogram/scaler hook wiring.
- **Key symbols/config:** `vpe20_dpp_funcs`; `vpe20_dpp_program_cnv`; `vpe20_dpp_cnv_program_alpha_keyer`; `vpe20_dpp_enable_clocks`; optional alpha 2-bit LUT helper.
- **Dependencies:** Many vpe10 shared implementations, format enums, expansion mode enums, register macros.
- **Integration role:** Main per-pipe pixel-format conversion and input-side processing entry point used by resource frontend programming.
- **Risks:** Format-to-hw-code switch is large and easy to desync with FE/BE mappings; unsupported formats fall through with default `pixel_format=0`.
- **Study notes:** Validate CNV format codes against FE/BE `p2b_format_sel` and plane element sizes to avoid cross-stage mismatch.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_dpp_cm.c`
- **Purpose:** DPP color-management pieces: input transfer function via GAMCOR LUT caching and histogram programming.
- **Key symbols/config:** `vpe20_dpp_program_input_transfer_func`; `vpe20_dpp_program_histo`; `calculate_hist_rgb_luma_coeffs`; histogram source/xbar selections.
- **Dependencies:** `vpe10_cm_helper_translate_curve_to_degamma_hw_format`, `CONFIG_CACHE`, CSC matrices (`vpe_output_full_csc_matrix_fixed`), fixed/custom-float conversion helpers.
- **Integration role:** Programs per-stream tone mapping input stage and per-channel histogram collection for analysis/FROD-related outputs.
- **Risks:** Assumes valid `input_tf` type subset; RGB-transformed luma path depends on colorspace support (unsupported CS returns false and skips coeff update).
- **Study notes:** Histogram channel semantics are nontrivial (`MAX/LUMA/MIN` routing); document expected register values for each `hist_types` mode.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_dpp_dscl.c`
- **Purpose:** DPP scaler/EASF/isharp programming for segment and frame scaling paths.
- **Key symbols/config:** `vpe20_dpp_set_frame_scaler`, `vpe20_dpp_set_segment_scaler`, `vpe20_dscl_program_easf`, `vpe20_dscl_program_isharp`, `vpe20_dpp_dscl_set_scaler_position`.
- **Dependencies:** scaler data (`dscl_prog_data`), vpe10 scaler helpers (`set_lb`, filter loading), register macros.
- **Integration role:** Applies ratios/taps/init phases, optional EASF enhancement, and sharpening around DSCL mode transitions.
- **Risks:** Very register-dense code; field mismatch is hard to detect. Static `dpp2_power_on_dscl` exists but frame path uses vpe10 power helper, so duplicated power policy may drift.
- **Study notes:** Debug by DSCL mode split first (`BYPASS` vs scaling); then verify EASF enable conditions and isharp LUT uploads.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_mpc.c`
- **Purpose:** MPC v2 programming: blending/mux, shaper LUT, 3DLUT (direct + indirect), gamut remap blocks, movable color management placement.
- **Key symbols/config:** `mpc_funcs`; `vpe20_mpc_program_mpcc_blending`; `vpe20_mpc_program_shaper`; `vpe20_mpc_program_3dlut`; `vpe20_mpc_program_3dlut_indirect`; `vpe20_mpc_set_gamut_remap2`; fast-load helpers.
- **Dependencies:** vpe10 CM helpers, config writer packet APIs, LUT/TF structs, float conversion helpers, register macros.
- **Integration role:** Output-side color pipeline core after composition; owns programmable LUT/remap stages and memory power transitions.
- **Risks:** Heavy reliance on global/context macros (`config_writer`, `packet`, `vpe_priv`) increases hidden coupling; LUT packet sizing/chunking must match HW limits; 9x9x9 explicitly unsupported on VPE2.
- **Study notes:** Keep separate mental models for direct vs indirect 3DLUT programming and for MCM vs RMCM gamut-remap blocks.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_opp.c`
- **Purpose:** OPP v2 output formatting: pipe control, FMT subsampling/dither control, background fill, FROD enable.
- **Key symbols/config:** `opp20_funcs`; `vpe20_opp_build_fmt_subsample_params`; `vpe20_opp_program_fmt_control`; `vpe20_opp_program_bit_depth_reduction`; `vpe20_opp_set_bg`; `vpe20_opp_program_frod`.
- **Dependencies:** format helper predicates (`vpe_is_yuv420/422/fp16`), FP16 conversion, dithering/bit-depth structs, register macros.
- **Integration role:** Final output pack/format stage, including chroma subsample tap policy and output background extension behavior.
- **Risks:** `program_pipe_crc` is effectively stubbed (commented register write); background edge adjustments force even boundaries for 420/422 and can subtly change intended crop.
- **Study notes:** For format issues, inspect computed `fmt_subsampling_params` and `extra_pixel` assumptions together.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_plane_desc_writer.c`
- **Purpose:** Writes VPE2 plane descriptors into embedded buffer (header, src/dst planes, meta, histogram outputs) with alignment/bounds checks.
- **Key symbols/config:** `vpe20_plane_desc_writer_init`; `add_source`; `add_destination`; `add_meta`; `add_hist_destination`; `VPE_PLANE_ADDR_ALIGNMENT_MASK`; `VPE_PLANE_CFG_CMD_HEADER`.
- **Dependencies:** `vpe20_command.h` field macros, `vpe_buf`, status codes, register-field packing macros.
- **Integration role:** Low-level serializer used by `vpe20_build_plane_descriptor`; defines exact wire format consumed by hardware command processor.
- **Risks:** Strict assumptions (e.g., base addr low 8 bits must be zero, pitch stored as `pitch-1`, viewport stored as `size-1`); overflow status must be handled by caller.
- **Study notes:** This file is the best place to verify descriptor binary layout when decoding GPU command failures.

