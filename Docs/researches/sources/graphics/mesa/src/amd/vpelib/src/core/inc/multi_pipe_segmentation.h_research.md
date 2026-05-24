# Research: sources/graphics/mesa/src/amd/vpelib/src/core/inc/multi_pipe_segmentation.h

Source group: `group-020763-fa44b72e976b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/3dlut_builder.h`
- **Purpose:** Declares conversion of RGB LUT data into hardware tetrahedral 3D LUT layout.
- **Important symbols/config:** `LUT3D_SIZE_33x33x33`, `LUT3D_SIZE_17x17x17`, `LUT3D_SIZE_9x9x9`; `vpe_convert_to_tetrahedral(...)`.
- **Dependencies:** `hw_shared.h` (tetrahedral structs/lut enums), `vpe_priv.h`, `common.h`.
- **Integration role:** Bridge from user/CPU LUT arrays to `struct vpe_3dlut` consumed by color/MPC programming.
- **Risks:** Dimension mismatch (`lut_dim` vs buffer length), 16-bit packing assumptions, large memory copy footprint.
- **Study notes:** Trace callers of `vpe_convert_to_tetrahedral` to confirm expected input ordering and ownership of `rgb`.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/background.h`
- **Purpose:** APIs for identifying uncovered target regions and creating background-fill segments.
- **Important symbols/config:** `vpe_find_bg_gaps`, `vpe_full_bg_gaps`, `vpe_create_bg_segments`.
- **Dependencies:** `resource.h` for core types (`vpe_priv`, `vpe_rect`, `vpe_cmd_ops`).
- **Integration role:** Used during segmentation/command-info generation to synthesize BG work where streams do not cover output.
- **Risks:** Alignment and `max_gaps` handling can truncate or mis-split coverage; affects visual seams.
- **Study notes:** Compare behavior against `resource->find_bg_gaps/create_bg_segments` callbacks for ASIC-specific overrides.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/cdc.h`
- **Purpose:** Front-end/back-end CDC hardware programming interface via function tables.
- **Important symbols/config:** `struct cdc_fe_funcs`, `struct cdc_be_funcs`, `program_*` hooks (surface, viewport, p2b, 3DLUT FL, sync, control).
- **Dependencies:** `vpe_types.h`, `hw_shared.h`, `color.h`.
- **Integration role:** Resource layer binds ASIC implementations; command build invokes these hooks per pipe/output.
- **Risks:** Hook completeness and call ordering are critical; wrong format/swizzle/viewport propagation breaks pipeline.
- **Study notes:** Map each hook to actual register-programming .c files and config packet emission paths.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/cmd_builder.h`
- **Purpose:** Abstracts command-buffer construction entry points.
- **Important symbols/config:** `struct cmd_builder` with `build_noops`, `build_vpe_cmd`, `build_plane_descriptor`, `build_collaborate_sync_cmd`.
- **Dependencies:** `vpe_types.h`, `plane_desc_writer.h`, `hw_shared.h`.
- **Integration role:** `resource` embeds this and higher-level build flow delegates low-level packet assembly through it.
- **Risks:** Incorrect dword accounting or buffer pointer advancement corrupts command streams.
- **Study notes:** Follow implementations to see buffer ownership and synchronization command placement.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/color.h`
- **Purpose:** Core color-management types/constants and update APIs (TF, gamut, shaper, LUT3D, white point).
- **Important symbols/config:** enums for `color_space`, `color_transfer_func`, `dither_option`; `struct transfer_func`, `struct vpe_3dlut`; update APIs like `vpe_color_update_*`.
- **Dependencies:** `vpe_types.h`, `fixed31_32.h`, `hw_shared.h`, `config_cache.h`.
- **Integration role:** Central contract between stream/output ctx color state and DPP/MPC/OPP programming.
- **Risks:** Large state surface (dirty bits/caches/UIDs) can desync; HDR normalization constants and limited/full range handling are error-prone.
- **Study notes:** Track how `dirty[]` and `config_cache[]` are set/reset across build cycles.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/color_bg.h`
- **Purpose:** Background-color conversion pipeline helpers (de-gamma, CSC, gamut checks, limited-range conversion).
- **Important symbols/config:** `vpe_bg_color_outside_cs_gamut`, `vpe_bg_csc`, `vpe_bg_degam`, `vpe_bg_inverse_gamut_remap`, `vpe_bg_format_and_limited_conversion`.
- **Dependencies:** `color.h`.
- **Integration role:** Used by resource BG conversion callback to derive MPC/OPP background colors in output space.
- **Risks:** Conversion order mistakes (TF vs CSC vs range conversion) can produce wrong BG tint/luma.
- **Study notes:** Verify with `resource.bg_color_convert` implementation and visual-confirm paths.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/color_cs.h`
- **Purpose:** Input CSC matrix computation and color-adjustment change detection/defaulting.
- **Important symbols/config:** `struct vpe_color_adjustments`, `vpe_color_calculate_input_cs`, `vpe_color_different_color_adjusts`.
- **Dependencies:** `fixed31_32.h`, `color_table.h`.
- **Integration role:** Feeds DPP post/input CSC programming when per-stream color adjustments are active.
- **Risks:** Scaling-factor precision and matrix embedding of adjustments can clip/overflow fixed-point range.
- **Study notes:** Cross-check with `scale_yuv_matrix` flag in `vpe_priv`.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/color_gamma.h`
- **Purpose:** Gamma/degamma curve computation support.
- **Important symbols/config:** `struct calculate_buffer`, `vpe_color_calculate_regamma_params`, `vpe_color_calculate_degamma_params`, `vpe_compute_pq`.
- **Dependencies:** `fixed31_32.h`, `color_table.h`.
- **Integration role:** Produces `pwl_params` used by DPP/MPC for TF blocks.
- **Risks:** Fixed-point math stability and table setup ordering (`setup_x_points_distribution*`) affect curve correctness.
- **Study notes:** Confirm initialization lifecycle of lookup tables before first build.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/color_gamut.h`
- **Purpose:** Declares gamut-remap update API.
- **Important symbols/config:** `vpe_color_update_gamut(...)`.
- **Dependencies:** `vpe_types.h`, `fixed31_32.h`, `vpe_priv.h`.
- **Integration role:** Computes/updates `colorspace_transform` consumed by DPP/MPC gamut programming.
- **Risks:** Bypass/remap selection mismatch between input/output color spaces can silently degrade color accuracy.
- **Study notes:** Pair with `transform.h` matrix layout and MPC/DPP `program_gamut_remap` hooks.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/color_table.h`
- **Purpose:** Color lookup-table metadata and fixed CSC matrix tables.
- **Important symbols/config:** `NUM_PTS_IN_REGION`, `MAX_HW_POINTS*`; `enum table_type`; static CSC arrays (`vpe_output_full_*`, `vpe_output_studio_*`, `vpe_input_*`).
- **Dependencies:** `fixed31_32.h`, `color.h`.
- **Integration role:** Shared constants/tables for gamma generation and default CSC programming.
- **Risks:** Static table coverage only for specific color spaces; missing/incorrect mapping can fallback unexpectedly.
- **Study notes:** Inspect where `vpe_find_color_matrix` and input CSC lookup pick these entries.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/color_test_values.h`
- **Purpose:** Test fixture builders for shaper/post-1D/3D LUT content.
- **Important symbols/config:** `enum test3d_type`, `build_test_shaper_sdr`, `build_test_post1dlut_sdr`, `build_test_3dlut`.
- **Dependencies:** `common.h`, `fixed31_32.h`, `color_table.h`.
- **Integration role:** Likely used by validation/debug/unit scenarios rather than production path.
- **Risks:** Test patterns may be mistaken for production defaults if guardrails are weak.
- **Study notes:** Locate compile/use sites to confirm test-only reachability.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/common.h`
- **Purpose:** Shared utility macros and capability/format helper declarations.
- **Important symbols/config:** `ADDR_LO/ADDR_HI`, `ARRAY_SIZE`, `swap`, `min/max`, many `vpe_is_*format` and `vpe_check_*support`.
- **Dependencies:** `vpe_types.h`, `color.h`.
- **Integration role:** Widely used gating layer for feature validation, format classification, and scan-direction logic.
- **Risks:** Macro pitfalls (`swap`, `min/max`) and broad predicate surface can drift from hardware truth.
- **Study notes:** High-value for auditing all support-check return paths before build execution.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/config_cache.h`
- **Purpose:** Generic cache mechanism for reusing generated config packet blobs.
- **Important symbols/config:** `struct config_cache`, `CONFIG_CACHE(...)`, `CONFIG_CACHE_FREE(...)`.
- **Dependencies:** `<string.h>`, `config_writer.h`; expects allocator macros from `vpe_priv` scope.
- **Integration role:** Applied in HW programming layer to skip regenerating unchanged non-bypass config packets.
- **Risks:** Macro relies on specific local vars and object layout (`dirty[]`, `config_cache[]`); misuse causes stale configs or memory issues.
- **Study notes:** Verify each user satisfies prerequisites and frees cache on object teardown.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/config_writer.h`
- **Purpose:** Stateful writer for VPEP config packets (direct/indirect/3DLUT-FL).
- **Important symbols/config:** `enum config_type`, `struct config_writer`, `vpep_direct_config_packet`, `MAX_CONFIG_PACKET_DATA_SIZE_DWORD`.
- **Dependencies:** `vpe_types.h`, `hw_shared.h`; endian compile-time guard.
- **Integration role:** Underpins register/helper macros and sub-block programming functions.
- **Risks:** Type switching/finalization errors and packet-size rollover handling are easy corruption points.
- **Study notes:** Audit `config_writer_set_type/force_new_with_type/complete` call patterns around callbacks.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/dpp.h`
- **Purpose:** DPP block interface for conversion, TF, gamut, scaler, sharpening, histogram/CRC.
- **Important symbols/config:** `struct dpp_funcs` extensive hook set; keyer structs/enums; `input_csc_select`.
- **Dependencies:** `vpe_types.h`, `hw_shared.h`, `color.h`, `transform.h`.
- **Integration role:** Front-end per-input processing stage before MPC/OPP.
- **Risks:** Many optional hooks with strong ordering dependencies; scaling tap validation impacts quality and feasibility.
- **Study notes:** Correlate with SPL translation and segment scaler programming path.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/geometric_scaling.h`
- **Purpose:** Controls feature interactions when geometric downscaling is enabled.
- **Important symbols/config:** `vpe_geometric_scaling_feature_skip`, `vpe_validate_geometric_scaling_support`, `vpe_update_geometric_scaling`.
- **Dependencies:** `vpelib.h`, `vpe_priv.h`, `vpe_types.h`, `common.h`.
- **Integration role:** Adjusts build behavior (explicitly skipping gamut/gamma in noted path).
- **Risks:** Intentional feature skipping can cause unexpected color differences if not surfaced to callers.
- **Study notes:** Check where flags propagate into `stream_ctx.geometric_scaling` and output gamma update.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/hw_shared.h`
- **Purpose:** Shared hardware-facing data structures/constants for LUTs, curves, pipe limits.
- **Important symbols/config:** `MAX_INPUT_PIPE`, `MAX_OUTPUT_PIPE`, `MAX_3DLUT`; `pwl_params`; 3DLUT memory/layout enums; tetrahedral structs.
- **Dependencies:** `fixed31_32.h`.
- **Integration role:** Common ABI-like layer referenced by color, DPP, MPC, CDC, writers.
- **Risks:** Hard limits and packed structures are central assumptions; any mismatch impacts memory and programming format.
- **Study notes:** Treat as foundational schema; changes require broad compatibility review.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/mpc.h`
- **Purpose:** MPC block interface for blending, output CSC/gamma, LUT1D/3D, shaper, gamut remap.
- **Important symbols/config:** mux/blend enums, `struct mpcc_blnd_cfg`, `struct mpc_funcs` including direct/indirect 3DLUT programming and movable CM.
- **Dependencies:** `vpe_types.h`, `hw_shared.h`.
- **Integration role:** Core compositor/output color stage per pipe.
- **Risks:** Blend mode/alpha mode and LUT attach sequencing are high-impact; incorrect mux routing breaks composition.
- **Study notes:** Follow `set_output_transfer_func` + `program_movable_cm` decision logic in implementation.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/multi_pipe_segmentation.h`
- **Purpose:** Data model and APIs for multi-pipe segmentation (MPS) planning and command generation.
- **Important symbols/config:** `vpe_mps_ctx`, `vpe_mps_section`, `vpe_mps_command`, `vpe_is_mps_possible`, `vpe_fill_mps_blend_cmd_info`.
- **Dependencies:** `vpe_types.h` (plus implicit use of `MAX_INPUT_PIPE`).
- **Integration role:** Enables splitting blend workloads across available pipes with per-section command mapping.
- **Risks:** Complex indexing (`stream_idx/mps_idx/seg_idx`) can desync; allocation/clear/free lifecycle must be strict.
- **Study notes:** Validate parent-stream ownership conventions (`mps_parent_stream`) in `stream_ctx`.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/opp.h`
- **Purpose:** OPP/FMT interface for output clamping, bit-depth reduction, subsampling, BG set, FROD control.
- **Important symbols/config:** clamping/bit-depth structs, `struct opp_funcs`, subsampling/boundary enums.
- **Dependencies:** `vpe_types.h`, `color.h`.
- **Integration role:** Final output formatting stage after blending/color processing.
- **Risks:** Dithering/clamping/subsampling interactions can introduce banding or chroma artifacts if misconfigured.
- **Study notes:** Check `build_fmt_subsample_params` and `get_fmt_extra_pixel` use during segment boundary handling.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/plane_desc_writer.h`
- **Purpose:** Writer interface for plane descriptor assembly (sources/destinations/meta/histogram entries).
- **Important symbols/config:** `struct plane_desc_writer` and function hooks `init/add_source/add_destination/add_meta/add_histo`.
- **Dependencies:** `vpe_types.h`.
- **Integration role:** Command build path emits plane descriptors consumed by VPE command packets.
- **Risks:** Source/destination count mismatches or plane0 handling errors can invalidate descriptor layout.
- **Study notes:** Inspect concrete writer implementation for buffer layout and alignment guarantees.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/reg_helper.h`
- **Purpose:** Register programming macro layer over `config_writer` with field-mask composition helpers.
- **Important symbols/config:** `PROGRAM_ENTRY`, `REG_SET_*` family, `REG_CURRENT`, `REG_FIELD_*`.
- **Dependencies:** `config_writer.h`, `vpe_command.h`, per-file `CTX` definitions.
- **Integration role:** Reduces boilerplate in hardware block .c code generating direct config packets.
- **Risks:** Heavy macro usage hides side effects; duplicate `REG_SET_DEFAULT` definition exists; requires strict `CTX` naming conventions.
- **Study notes:** Review one representative HW block file to confirm macro contract satisfaction and readability impact.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/resource.h`
- **Purpose:** Top-level resource abstraction and orchestration surface for VPE build/program flow.
- **Important symbols/config:** `struct resource` with extensive function-pointer callbacks; constructors/destructors; pipe/segment helpers.
- **Dependencies:** Broad: `vpe_types`, block headers (`cdc/dpp/mpc/opp`), writers, vectors, color BG helpers.
- **Integration role:** Central strategy/dispatch object binding ASIC-specific behavior and common orchestration.
- **Risks:** Large callback matrix increases integration fragility; null/partial initialization can fail late in build.
- **Study notes:** Map init (`vpe_construct_resource`) to exact callback population per IP level.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/shaper_builder.h`
- **Purpose:** Declares shaper-LUT construction for HDR/tone-mapping workflows.
- **Important symbols/config:** `SHAPER_EXP_MAX_IN`, `enum vpe_shaper_index_mode`, `vpe_build_shaper`, `vpe_get_shaper_index_mode`.
- **Dependencies:** `vpe_types.h`, `hw_shared.h`, `color.h`, `<math.h>`.
- **Integration role:** Produces `pwl_params` shaper curves aligned with LUT dimension/container mode.
- **Risks:** Luminance/index mode selection materially impacts tone-mapping precision and clipping.
- **Study notes:** Verify how DMA 3DLUT modes choose `SHAPER_INDEX_MODE_17IN33LUT`.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/transform.h`
- **Purpose:** Shared scaling/filtering and gamut-remap data structures plus filter-table accessors.
- **Important symbols/config:** `struct scaler_data`, `struct scaling_ratios`, `struct gamut_remap_matrix`, tap-filter getters.
- **Dependencies:** `vpe_hw_types.h`, `fixed31_32.h`, `SPL/dc_spl_types.h`.
- **Integration role:** Common payload between SPL results, DPP scaler programming, and segment calculations.
- **Risks:** Ratio/init miscalculation or filter mismatch directly affects image geometry/quality.
- **Study notes:** Pair with `vpe_spl_translation.h` to understand ownership of `dscl_prog_data`.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/vpe_assert.h`
- **Purpose:** Debug/assert abstraction with platform-specific trap support.
- **Important symbols/config:** `VPE_DEBUG_BREAK`, `VPE_ASSERT`, `VPE_EXIT`.
- **Dependencies:** `assert.h`, `stdlib.h`, optional `signal.h`.
- **Integration role:** Lightweight diagnostics in debug builds.
- **Risks:** `VPE_EXIT`/asserts compile out in release, so runtime validation must not rely solely on them.
- **Study notes:** Check whether critical checks also return `vpe_status` in non-debug paths.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/vpe_command.h`
- **Purpose:** Defines VPE command opcodes, subopcodes, and bitfield macros for command headers.
- **Important symbols/config:** `enum VPE_CMD_OPCODE`, `VPE_CMD_HEADER`, direct/indirect/3DLUT cfg header macros.
- **Dependencies:** None beyond C basics.
- **Integration role:** Canonical encoding contract used by command/config writers and register programming.
- **Risks:** Macro/shift misuse can create invalid packets; duplicated opcode value (`COND_EXE`/`SET_PREDICATION`) requires careful subopcode handling.
- **Study notes:** Validate generated command stream against this header when debugging GPU-side parsing issues.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/vpe_desc_writer.h`
- **Purpose:** Writer interface for top-level VPE descriptors referencing plane/config descriptors.
- **Important symbols/config:** `struct vpe_desc_writer` with `init/add_plane_desc/add_config_desc/complete`.
- **Dependencies:** `vpe_types.h`.
- **Integration role:** Final descriptor assembly step before command submission.
- **Risks:** Descriptor count/finalization and reuse flags must match config generation to avoid stale binds.
- **Study notes:** Follow how callbacks from `config_writer` feed `add_config_desc`.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/vpe_priv.h`
- **Purpose:** Core internal state model for VPE instance, streams, segments, outputs, pipes, and builders.
- **Important symbols/config:** `struct vpe_priv`, `stream_ctx`, `output_ctx`, `vpe_cmd_info`, allocator/log macros, enums for cmd ops/types/stream types.
- **Dependencies:** Almost all core headers (`resource`, `transform`, `color*`, writers).
- **Integration role:** Primary integration hub; every major subsystem reads/writes through this context.
- **Risks:** High coupling and mutable shared state (dirty bits, caches, pointers) increase regression risk.
- **Study notes:** Understand lifecycle: allocation, build/update, reset/reclaim/free; this is the key file for mental model.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/vpe_spl_translation.h`
- **Purpose:** Translation helpers between SPL scaler outputs and VPE scaler/programming structures.
- **Important symbols/config:** `vpe_spl_scl_to_vpe_scl`, `vpe_init_spl_in`, `vpe_scl_to_dscl_bg`, `vpe_get_vp_scan_direction`.
- **Dependencies:** `vpe_types.h`, `transform.h`, `vpe_priv.h`, `SPL/dc_spl_types.h`, `SPL/dc_spl.h`.
- **Integration role:** Interface boundary between external SPL logic and VPE DPP/segment setup.
- **Risks:** Coordinate/scan-direction translation bugs can cause flipped or shifted output.
- **Study notes:** Verify assumptions on rotation/mirror flags match `common.h` scan-direction helpers.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/vpe_visual_confirm.h`
- **Purpose:** Visual-confirm debug helpers (colored markers/segments).
- **Important symbols/config:** `VISUAL_CONFIRM_HEIGHT`, `vpe_get_visual_confirm_color`, `vpe_create_visual_confirm_segs`.
- **Dependencies:** `resource.h`.
- **Integration role:** Optional diagnostic path to validate processing stages/pipe routing visually.
- **Risks:** If enabled unintentionally, inserts synthetic segments/colors into output.
- **Study notes:** Check feature gating flags and callsites in build pipeline.

### `sources/graphics/mesa/src/amd/vpelib/src/core/inc/vpec.h`
- **Purpose:** VPEC capability-check interface (input/output swizzle mode support).
- **Important symbols/config:** `struct vpec_funcs` with `check_input_swmode_support` and `check_output_swmode_support`.
- **Dependencies:** `vpe_types.h`.
- **Integration role:** Early support validation in resource/capability checks.
- **Risks:** Incorrect capability reporting either rejects valid configs or allows unsupported ones.
- **Study notes:** Compare per-IP implementation with advertised `vpe_caps`.

