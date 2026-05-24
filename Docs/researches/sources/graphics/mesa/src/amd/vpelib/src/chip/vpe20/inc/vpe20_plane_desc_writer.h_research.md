# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_plane_desc_writer.h

Source group: `group-020756-a5d51d92230c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [vpe20_cdc_be.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_cdc_be.h)
- **Purpose:** Declares VPE2.0 CDC backend register/field maps and programming entry points (global sync, P2B config, control, histogram).
- **Important symbols/config:** `VPE20_CDC_VUPDATE_*` defaults; `CDC_BE_REG_LIST_VPE20`; `CDC_BE_FIELD_LIST_VPE20`; `vpe20_cdc_be_*` register/shift/mask structs; base-first layout in `struct vpe20_cdc_be`.
- **Dependencies:** `cdc.h`, `reg_helper.h`, and VPE1 baseline via `vpe10_cdc_be.h`; enums like `vpe_surface_pixel_format`, `vpe_swizzle_mode_values`, `vpe_rect`.
- **Integration role:** Backend CDC stage configuration in per-pipe setup, including FROD/histogram enable bits and viewport-related crossbar/start programming.
- **Risks:** Strong ordering/casting contract with VPE10 macros/struct members; adding fields out of order can silently break polymorphic casts or macro-programmed writes.
- **Study notes:** Compare VPE10 and VPE20 macro lists side-by-side to spot renamed registers and VPE20-only controls (`VPCDC_CONTROL`, `P2B_TILED`, histogram enables).

### [vpe20_cdc_fe.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_cdc_fe.h)
- **Purpose:** Frontend CDC register definitions and function prototypes for surface format, crossbar, viewport, and 3DLUT fast-load config.
- **Important symbols/config:** `CDC_FE_REG_LIST_VPE20`; `CDC_FE_FIELD_LIST_VPE20(_COMMON)`; added `VPCDC_3DLUT_FL_*` fields; base-first `struct vpe20_cdc_fe`.
- **Dependencies:** `cdc.h`, `reg_helper.h`, `vpe10_cdc_fe.h`; LUT types (`lut_dimension`, `vpe_3dlut`) and geometry types (`vpe_rect`).
- **Integration role:** Programs input-side CDC for format/rotation/swizzle and viewport(s), and bridges into fast-load 3DLUT mode/size selection.
- **Risks:** Same VPE10-compatible field-order constraint; large macro-mapped register sets are brittle to typo/rename drift across ASIC generations.
- **Study notes:** Trace `vpe20_program_3dlut_fl_config` call sites to see when FE-side fast-load is selected versus MPC-side 3DLUT programming.

### [vpe20_cm_common.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_cm_common.h)
- **Purpose:** Minimal color-management bridge for VPE2.0 DPP input transfer-function programming.
- **Important symbols/config:** `vpe20_dpp_program_input_transfer_func`.
- **Dependencies:** `color.h`, `hw_shared.h`, and shared VPE1 CM definitions via `vpe10_cm_common.h`.
- **Integration role:** Provides chip-specific override/hook for transfer function setup in DPP pipeline.
- **Risks:** Very thin wrapper header; behavior is implementation-defined elsewhere, so mismatch with DPP register expectations is a key verification point.
- **Study notes:** Pair with `vpe20_dpp.h` transfer-function APIs to understand separation between common CM logic and DPP-specific programming.

### [vpe20_cmd_builder.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_cmd_builder.h)
- **Purpose:** Declares VPE2.0 command-builder construction and build routines.
- **Important symbols/config:** `vpe20_construct_cmd_builder`, `vpe20_build_plane_descriptor`, `vpe20_build_vpe_cmd`.
- **Dependencies:** `cmd_builder.h`; relies on `vpe_priv`, `vpe_buf`, `vpe_build_bufs`, `vpe_status`.
- **Integration role:** High-level assembly path that translates prepared stream/resource state into hardware-consumable command/descriptor buffers.
- **Risks:** `cmd_idx`-indexed build flow implies ordering/state coupling; incorrect sequencing can corrupt embedded descriptors.
- **Study notes:** Read with plane/vpe descriptor writer headers and `vpe20_command.h` bit definitions for full packing path.

### [vpe20_command.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_command.h)
- **Purpose:** Bitfield contract for VPE command and descriptor encoding (headers, plane config, addresses, compression/hist/FROD flags).
- **Important symbols/config:** `VPE_CMD_HEADER`, `VPE_DESC_CMD_HEADER`, `VPE_PLANE_CFG_CMD_HEADER`; enums `VPE_PLANE_CFG_SUBOP`, `VPE_PLANE_CFG_ELEMENT_SIZE`; many `*_SHIFT`/`*_MASK`.
- **Dependencies:** No external headers here; assumes opcode constants (for example `VPE_CMD_OPCODE_*`) are defined elsewhere.
- **Integration role:** Shared low-level ABI between software command builders and hardware parser.
- **Risks:** Any shift/mask mismatch is catastrophic and hard to debug; alignment comments indicate subtle low-address/reuse/tmz packing requirements.
- **Study notes:** Validate every writer macro call against these constants; especially address low-bit handling and DCC/meta-related fields.

### [vpe20_config_writer.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_config_writer.h)
- **Purpose:** Declares VPE2.0 config-writer initializer.
- **Important symbols/config:** `vpe20_config_writer_init`.
- **Dependencies:** `config_writer.h`.
- **Integration role:** Entry point to bind chip-specific config serialization behavior into generic writer abstraction.
- **Risks:** Header has no include guard/`#pragma once`; likely intentional by project style but worth consistency check with neighboring headers.
- **Study notes:** Locate implementation to see which function pointers or table hooks are installed during init.

### [vpe20_dpp.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_dpp.h)
- **Purpose:** Massive VPE2.0 DPP register/field map plus APIs for scaler, conversion, sharpening, histogram, and transfer-function programming.
- **Important symbols/config:** `DPP_REG_LIST_VPE20(_COMMON)`, `DPP_FIELD_LIST_VPE20(_COMMON)`; struct triplet `vpe20_dpp_registers/shift/mask`; APIs for EASF/ISHARP/CNV/histo/clocks/scaler modes.
- **Dependencies:** `dpp.h`, `vpe10_dpp.h`, `transform.h`, `reg_helper.h`, `vpe_types.h`, `color_table.h`.
- **Integration role:** Core frontend processing block for scaling and pre-color operations before MPC/OPP stages; exposes fine-grained controls for quality and format handling.
- **Risks:** Extremely broad macro surface increases maintenance burden; duplicated VPE10 inheritance plus VPE20 extensions can drift and break field mapping.
- **Study notes:** Start from function groups: scaler positioning, EASF, ISHARP, CNV, histogram. Map each group to corresponding register clusters in the macro lists.

### [vpe20_mpc.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_mpc.h)
- **Purpose:** VPE2.0 MPC programming interface including MPCC mux/blend, shaper, 3DLUT (direct/indirect/fast-load), gamut remap, and movable color-management blocks.
- **Important symbols/config:** `MPC_REG_LIST_VPE20(_COMMON)`, `MPC_FIELD_LIST_VPE20(_COMMON)`; `RMCM_MPCC_DISCONNECTED`; extensive `VPMPC_RMCM_*`/`VPMPCC_MCM_*` fields; `vpe20_mpc_*` API set.
- **Dependencies:** `mpc.h`, `reg_helper.h`, `vpe10_mpc.h`; color structures (`transfer_func`, `vpe_3dlut`, `colorspace_transform`, `pwl_params`, `tetrahedral_params`).
- **Integration role:** Primary post-blend color pipeline block; handles LUT-based tone/color transforms and gamut remap in both fixed and movable CM paths.
- **Risks:** Multiple programming modes (direct, indirect, fast-load) require strict state and memory-power sequencing; wrong RAM select/mask handling can target wrong LUT bank.
- **Study notes:** Track how `program_3dlut_fl_config`, `program_3dlut_fl`, and attach APIs coordinate with CDC FE fast-load fields and command descriptors.

### [vpe20_opp.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_opp.h)
- **Purpose:** Output-pixel-processor VPE2.0 register map and controls for format/subsampling, dithering/bit-depth reduction, background color, CRC, FROD, and pipe alpha.
- **Important symbols/config:** `OPP_REG_LIST_VPE20`; `OPP_FIELD_LIST_VPE20(_COMMON)`; added CRC/FROD/memory power fields and subsampler controls; `vpe20_opp_*` programming APIs.
- **Dependencies:** `opp.h`, `reg_helper.h`, `vpe10_opp.h`; uses format/color/rect and control parameter structs.
- **Integration role:** Final output formatting stage, including chroma subsampling and debug/validation hooks (pipe CRC).
- **Risks:** Format-dependent boundary/subsample parameters are error-prone; wrong extra-pixel/cositing config can produce chroma artifacts at edges.
- **Study notes:** Correlate `build_fmt_subsample_params`, `get_fmt_extra_pixel`, and `set_bg` with segmentation math in resource layer.

### [vpe20_plane_desc_writer.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_plane_desc_writer.h)
- **Purpose:** Defines software-side plane descriptor schema and writer APIs for source/destination/meta/hist entries.
- **Important symbols/config:** `vpe20_plane_desc_header`, `vpe20_plane_desc_src`, `vpe20_plane_desc_dst`; init/add APIs with `is_plane0` and histogram dataset array inputs.
- **Dependencies:** `vpe_types.h`, `plane_desc_writer.h`, `vpe_priv.h`.
- **Integration role:** Concrete serializer feeding embedded command buffer payloads consumed by VPE plane-config commands.
- **Risks:** Struct field width/type must align with bit-packing macros in `vpe20_command.h`; mismatch in tmz/swizzle/addr/pitch packing can break DMA access or compression.
- **Study notes:** Verify how `hist*_dsets` in header and `add_hist_destination` map into `VPE_PLANE_CFG_HIST*_DSETS` bits.

### [vpe20_resource.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_resource.h)
- **Purpose:** Top-level VPE2.0 resource/orchestration API: construct/destroy blocks, capability checks, segmentation, cmd-info population, frontend/backend programming, LUT/FROD/bg handling.
- **Important symbols/config:** Broad set of `vpe20_check_*`, `vpe20_program_*`, `vpe20_fill_*`, `vpe20_get_*`; factory functions for `cdc_fe/be`, `dpp`, `opp`, `mpc`; `vpe20_get_capability`.
- **Dependencies:** `resource.h` and most pipeline data types (`stream_ctx`, `scaler_data`, `output_ctx`, `vpe_build_param`, LUT/gamma/color structs).
- **Integration role:** Central chip-specific coordinator tying validation, decomposition into segments/pipes, per-stage programming, and command metadata generation.
- **Risks:** Very high coupling across pipeline stages; subtle bugs likely around segmentation constraints, mirror/rotation checks, cached-param validation, and mode-specific cmd-info fill paths.
- **Study notes:** Build a call graph from `vpe20_calculate_segments` and `vpe20_populate_cmd_info` to understand control flow before drilling into per-block programming files.

### [vpe20_vpe_desc_writer.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/vpe20_vpe_desc_writer.h)
- **Purpose:** VPE descriptor writer API for top-level descriptor assembly (plane desc pointers + config desc pointers).
- **Important symbols/config:** `vpe20_vpe_desc_writer_init(cd)`, `add_plane_desc(addr, tmz)`, `add_config_desc(addr, reuse, tmz)`.
- **Dependencies:** `vpe_desc_writer.h`; uses `vpe_buf` and `vpe_status`.
- **Integration role:** Final descriptor table construction stage that references previously built plane/config payloads and applies security/reuse bits.
- **Risks:** Address/tmz/reuse bit placement must match `VPE_DESC_*` definitions in `vpe20_command.h`; any inconsistency breaks descriptor chaining.
- **Study notes:** Cross-check init `cd` semantics with `VPE_DESC_CD__SHIFT` and with command-builder sequencing for multi-config submissions.

