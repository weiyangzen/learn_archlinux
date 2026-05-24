# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_plane_desc_writer.c

Source group: `group-020748-fbab2aa532d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_background.c`
- Purpose: Splits one background gap rectangle into multiple narrower segments constrained by `max_width` and instance-multiple alignment.
- Important symbols/configuration: `vpe10_split_bg_gap`, `VPE_MIN_VIEWPORT_SIZE`, `num_multiple`, `max_gaps`.
- Dependencies: `vpe10_background.h`, `vpe_priv.h`, `vpe_rect`.
- Integration role: Called by resource background-segmentation path to keep per-segment viewport width within hardware limits.
- Risks: No direct use of `target_rect` (currently unused); behavior relies on caller-provided `*num_gaps` being valid and non-zero.
- Study notes: Returns `true` even when not splitting for small widths to avoid falling into “full BG flow”; that semantic is important for callers.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_cdc_be.c`
- Purpose: Programs CDC backend global sync and pixel-to-byte (P2B) crossbar/format mapping.
- Important symbols/configuration: `vpe10_cdc_program_global_sync`, `vpe10_cdc_program_p2b_config`, `MUX_SEL_*`, `p2b_format_sel`.
- Dependencies: `reg_helper.h` register macros, `vpe_surface_pixel_format` enums.
- Integration role: Backend stage before OPP/output memory, ensuring channel ordering and bit-format selection match output format.
- Risks: `viewport`/`viewport_c` params are unused; unsupported formats hit `VPE_ASSERT(0)`.
- Study notes: Two switch blocks separate “bit-depth class” from “channel swizzle/crossbar” logic.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_cdc_fe.c`
- Purpose: Programs CDC frontend surface format, crossbar, and per-segment viewport registers.
- Important symbols/configuration: `vpe10_cdc_program_surface_config`, `vpe10_cdc_program_crossbar_config`, `vpe10_cdc_program_viewport`, `surf_format` numeric mapping.
- Dependencies: register helpers, format/rotation/swizzle enums.
- Integration role: First hardware stage for source interpretation before DPP CNV/scaler.
- Risks: Invalid formats only log (`vpe_log`) and keep default `surf_format=8`; can mask errors if not validated earlier.
- Study notes: Crossbar only swaps R/B for specific ABGR/BGRA/AYCbCr forms; luma/chroma viewport registers are both programmed every segment.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_cm_common.c`
- Purpose: Shared color-management math/packing helpers: transfer-curve translation to HW PWL/region format and register packet programming.
- Important symbols/configuration:  
  `cm_helper_convert_to_custom_float`,  
  `vpe10_cm_helper_translate_curve_to_hw_format`,  
  `vpe10_cm_helper_translate_curve_to_degamma_hw_format`,  
  `vpe10_cm_helper_program_gamcor_xfer_func`,  
  `vpe10_cm_helper_program_pwl`,  
  `vpe10_cm_helper_program_color_matrices`.
- Dependencies: fixed-point ops (`vpe_fixpt_*`), custom-float conversion, `config_writer`, transfer-function structs.
- Integration role: Core utility used by DPP/MPC to program degamma/regamma/shaper/1D LUT/color matrices consistently.
- Risks: Complex indexing and region distribution logic; comments mention lower-layer bug workarounds (`hw_points_num` handling); several paths rely on monotonicity fixes and silent clamping.
- Study notes: Uses packed direct-config packet macros (`REG_SET_*_CM`) optimized for contiguous register programming.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_cmd_builder.c`
- Purpose: Builds VPE command stream descriptors and plane descriptors; manages config reuse paths.
- Important symbols/configuration: `vpe10_build_vpe_cmd`, `vpe10_build_plane_descriptor`, `vpe10_build_noops`, `vpe_get_element_size`, ETW event logging.
- Dependencies: `vpe_desc_writer`, `plane_desc_writer`, `config_writer`, pipe ownership/reclaim helpers.
- Integration role: Central assembler converting `vpe_cmd_info` into executable descriptor chain.
- Risks: Assumes single input (`VPE_ASSERT(cmd_info->num_inputs == 1)`); reuse-path correctness depends on cached config vectors being valid and ordered.
- Study notes: Frontend/backend are split into shared-vs-segment-specific programming for descriptor reuse efficiency.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_config_writer.c`
- Purpose: Minimal VPE10 config-writer init.
- Important symbols/configuration: `vpe10_config_writer_init` sets `gpu_addr_alignment = 0x2`.
- Dependencies: `vpe10_config_writer.h`.
- Integration role: Provides architecture-specific writer alignment expected by config descriptor encoding.
- Risks: Tiny file; any alignment mismatch would break all config descriptor addresses.
- Study notes: All richer writer behavior is elsewhere; this file is a per-chip parameter hook.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_dpp.c`
- Purpose: DPP high-level control: CNV format path, keyer, pre-degamma selection, tap heuristics, tap validation, CRC.
- Important symbols/configuration: function table `vpe10_dpp_funcs`, `vpe10_dpp_program_cnv`, `vpe10_dpp_get_optimal_number_of_taps`, `vpe10_dpp_validate_number_of_taps`.
- Dependencies: scaler math (`fixed31_32`), register macros, stream/keyer fields.
- Integration role: Per-pipe source processing block preceding MPC; contributes scaling feasibility checks used during segment planning.
- Risks: Unsupported format falls through with default pixel format `0`; tap logic enforces quality-based downscale limits and may reject borderline ratios.
- Study notes: Two helper functions (`prealpha/dealpha`, alpha-2bit LUT) are intentionally not used for performance/default-path reasons.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_dpp_cm.c`
- Purpose: DPP color-management programming (GAMCOR LUT, input transfer func, DPP gamut remap, post CSC, HDR multiplier).
- Important symbols/configuration: `vpe10_dpp_program_gamcor_lut`, `vpe10_dpp_program_input_transfer_func`, `vpe10_dpp_program_gamut_remap`, `vpe10_dpp_program_post_csc`.
- Dependencies: CM common helpers, conversion utilities, config caching macro path.
- Integration role: Implements DPP-side nonlinear/color transforms and ties them into cache/reuse behavior per stream.
- Risks: LUT RAM power sequencing and bypass flags are debug-sensitive; component-specific last-base-value handling in LUT writes is subtle and should be regression-tested.
- Study notes: `CONFIG_CACHE(...)` usage is central to avoiding redundant LUT reprogramming across commands.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_dpp_dscl.c`
- Purpose: DPP scaler programming (mode select, ratios/inits, taps, coefficient RAM, line-buffer config, DSCL memory power).
- Important symbols/configuration: `vpe10_dpp_dscl_get_dscl_mode`, `vpe10_dpp_dscl_set_scaler_filter`, `vpe10_dpp_set_frame_scaler`, `NUM_PHASES=64`, `LB_MAX_PARTITION=12`.
- Dependencies: filter-coefficient providers (`vpe_get_filter_*`), fixed-point ratio converters.
- Integration role: Hardware programming counterpart for scaling params computed during segmentation.
- Risks: Coefficient programming loops assume valid tap counts and filter pointer shape; wrong taps/ratios can degrade quality or violate HW limits.
- Study notes: Distinguishes bypass/444/420 modes and conditionally programs chroma coeffs based on YCbCr/chroma mode.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_mpc.c`
- Purpose: MPC programming for blending, output CSC, OGAM, gamut remap, shaper, 1D LUT, 3D LUT (direct/indirect), denorm/float output, CRC.
- Important symbols/configuration: large `mpc_funcs` table, `vpe10_mpc_set_output_gamma`, `vpe10_mpc_program_3dlut`, `vpe10_mpc_program_1dlut`, `vpe10_mpc_program_mpcc_blending`.
- Dependencies: CM common helpers, config_writer direct/indirect packet APIs, conversion/color-matrix utilities, debug low-power flags.
- Integration role: Main post-DPP composition/color block and key place for tone/gamut pipelines.
- Risks: High complexity and many mode combinations; some comments indicate assumptions/workarounds; several hard asserts (single MPCC/OPP paths).
- Study notes: Supports both CPU-loaded and GPUVA-indirect LUT programming; packet-size chunking logic is critical for large LUT uploads.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_opp.c`
- Purpose: OPP formatter/pipe controls: clamping, dynamic expansion, dithering/truncation, pipe alpha/bypass, pipe CRC.
- Important symbols/configuration: `vpe10_opp_program_fmt`, `vpe10_opp_program_bit_depth_reduction`, `vpe10_opp_program_pipe_control`.
- Dependencies: bit-depth/clamping parameter builders from higher layers.
- Integration role: Final output formatting before write-out.
- Risks: Clamping is effectively disabled in this implementation path; correctness depends on earlier color pipeline handling ranges.
- Study notes: Dithering config includes deterministic seed programming and frame-random dependent frame-counter tuning.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_plane_desc_writer.c`
- Purpose: Serializes plane descriptor payload (header/source/destination entries) into embedded buffer.
- Important symbols/configuration: `vpe10_plane_desc_writer_init`, `vpe10_plane_desc_writer_add_source`, `vpe10_plane_desc_writer_add_destination`.
- Dependencies: `vpe10_command.h` field packing macros, `vpe_buf` cursor management.
- Integration role: Produces per-command plane descriptor blob referenced by top-level VPE descriptor.
- Risks: Strict assumptions on address alignment (`base_addr_lo & 0xFF == 0`) and 1-based pitch/viewport width packing.
- Study notes: Writer mutates buffer pointers/sizes in place and tracks overflow status rather than returning per-call status.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_resource.c`
- Purpose: Chip resource construction and major orchestration: caps declaration, per-block creation, segment calculation, command population, FE/BE programming.
- Important symbols/configuration:  
  `caps` static struct (formats, scaling limits, feature flags),  
  `vpe10_construct_resource`, `vpe10_calculate_segments`,  
  `vpe10_program_frontend`, `vpe10_program_backend`,  
  gamma update helpers (`vpe10_update_blnd_gamma`, `vpe10_update_output_gamma`).
- Dependencies: all block modules (`cdc_fe/be`, `dpp`, `mpc`, `opp`), color/background helpers, config caching, segmentation utilities.
- Integration role: Core VPE10 backend for capability reporting, validation, segmentation, and descriptor/config emission flow.
- Risks: Single-pipe assumptions are pervasive (`num_dpp=1`, many index 0 accesses); behavior depends heavily on debug flags; many feature flags intentionally unsupported.
- Study notes: This is the best entry point for end-to-end flow understanding (validate -> segment -> cmd list -> FE/BE program -> buffer sizing).

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_vpe_desc_writer.c`
- Purpose: Writes top-level VPE command descriptors linking plane descriptor and config descriptors.
- Important symbols/configuration: `init/add_plane_desc/add_config_desc/complete`, `NUM_CONFIG_DESCRIPTOR` write at DW3.
- Dependencies: command header/packing macros, address split helpers.
- Integration role: Final descriptor object consumed by hardware queue.
- Risks: Requires at least one config descriptor (`VPE_ASSERT(writer->num_config_desc > 0)`); address alignment assumptions are strict.
- Study notes: Reuse and TMZ bits are packed into low address DWORDs, so descriptor consumers must decode those bits correctly.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/vpe10_vpec.c`
- Purpose: VPEC capability check for swizzle-mode support (input/output use same checker).
- Important symbols/configuration: `vpe10_vpec_check_swmode_support`, accepted `VPE_SW_*` modes list.
- Dependencies: surface info/swizzle enums.
- Integration role: Early capability validation gate before command programming.
- Risks: Unsupported swizzle modes are hard-rejected with simple enum check (no fallback/remap).
- Study notes: Very small but policy-critical; changes here directly alter accepted memory-layout combinations.

