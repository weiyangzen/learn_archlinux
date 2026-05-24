# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_plane_desc_writer.h

Source group: `group-020750-96183d07ba64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_opp.h`

- **Purpose**: Declares VPE10 OPP (output pixel processor) interface and register/field mapping macros for format control, clamping, dynamic expansion, bit-depth reduction, pipe control, and pipe CRC.
- **Important symbols/config**:
  - Macro register lists: `OPP_REG_LIST_VPE10_COMMON`, `OPP_REG_LIST_VPE10`.
  - Macro field lists: `OPP_FIELD_LIST_VPE10_COMMON`, `OPP_FIELD_LIST_VPE10`.
  - Structs: `vpe10_opp_registers`, `vpe10_opp_shift`, `vpe10_opp_mask`, `vpe10_opp` (inherits `struct opp` via `base`).
  - Key APIs: `vpe10_construct_opp`, `vpe10_opp_program_fmt*`, `vpe10_opp_set_clamping`, `vpe10_opp_set_dyn_expansion`, `vpe10_opp_program_pipe_control`, `vpe10_opp_program_pipe_crc`, `vpe10_opp_check_color_depth`.
- **Dependencies**: `opp.h`, `reg_helper.h`; relies on register/field helper macros (`SRIDFVL`, `SFRB`) and shared enums/params (`color_depth`, `vpe_surface_pixel_format`, format/clamping/pipe-control param structs).
- **Integration role**: Hardware-abstraction layer for programming OPP blocks in VPE10; likely called by resource/programming orchestration when emitting frontend/backend commands.
- **Risks**:
  - Macro-heavy mapping can drift from HW spec silently.
  - Common vs full lists must stay consistent with actual struct members and implementation code.
  - Bit-depth/dither/clamp sequencing errors can cause visual artifacts.
- **Study notes**:
  - Verify how `*_COMMON` vs full variants are used across ASIC variants.
  - Trace implementation `.c` for register write order and double-buffer update behavior (`VPFMT_DOUBLE_BUFFER_REG_UPDATE_PENDING`).

---

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_plane_desc_writer.h`

- **Purpose**: Defines VPE10 plane descriptor writer data layouts and writer API for encoding source/destination plane descriptors into command buffers.
- **Important symbols/config**:
  - Descriptor structs: `vpe10_plane_desc_header`, `vpe10_plane_desc_src`, `vpe10_plane_desc_dst`.
  - Security/compression-relevant fields include `tmz`; layout/control fields include `swizzle`, rotation/mirror, base addresses, pitch, viewport, `elem_size`.
  - APIs: `vpe10_plane_desc_writer_init`, `vpe10_plane_desc_writer_add_source`, `vpe10_plane_desc_writer_add_destination`, `vpe10_construct_plane_desc_writer`.
- **Dependencies**: `vpe_types.h`, `plane_desc_writer.h`; uses shared enums (`vpe_swizzle_mode_values`, `vpe_rotation_angle`, `vpe_mirror`) and `vpe_buf`.
- **Integration role**: Builds per-plane descriptors consumed by higher-level VPE descriptor submission flow.
- **Risks**:
  - Struct packing/field width mismatches vs firmware/HW expected binary format.
  - `is_plane0` routing errors could swap plane metadata.
  - Address split (`base_addr_lo/hi`) correctness is critical on 64-bit addresses.
- **Study notes**:
  - Confirm endianness, packing/alignment, and exact serialized order in implementation.
  - Check validation of viewport/pitch bounds before write.

---

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_resource.h`

- **Purpose**: Central VPE10 resource/capability/programming interface covering construction/destruction, format/color support checks, segmentation, gamma/shaper updates, and frontend/backend command programming.
- **Important symbols/config**:
  - Lifecycle: `vpe10_construct_resource`, `vpe10_destroy_resource`.
  - Capability checks: input/output format and color space checks, mirror/rotation/bg/alpha support.
  - Segmentation/planning: `vpe10_set_num_segments`, `vpe10_calculate_segments`, `vpe10_get_max_seg_width`, viewport/active calculations.
  - Programming: `vpe10_program_frontend`, `vpe10_program_backend`, `vpe10_populate_cmd_info`, stream ops config.
  - Component factories: `vpe10_opp_create`, `vpe10_mpc_create`, `vpe10_dpp_create`, `vpe10_cdc_fe_create`, `vpe10_cdc_be_create`.
  - Capability exposure/hooks: `vpe10_setup_check_funcs`, `vpe10_get_capability`.
- **Dependencies**: `resource.h` plus many project-wide types (`vpe_priv`, stream/scaler/segment/output contexts, transfer funcs, caps, command structs).
- **Integration role**: Main chip-specific orchestration surface likely invoked by generic VPE build/validate/emit pipeline.
- **Risks**:
  - Broad API surface increases coupling and regression blast radius.
  - Segment math/alignment bugs can break scaling or memory accesses.
  - Capability checks must stay synchronized with actual hardware behavior and sub-block implementations.
- **Study notes**:
  - Map call graph from top-level build entrypoints to frontend/backend program functions.
  - Compare check functions with corresponding per-block programming assumptions.

---

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_vpe_desc_writer.h`

- **Purpose**: Declares writer for top-level VPE descriptor stream (aggregating plane/config descriptors and finalizing command descriptor content).
- **Important symbols/config**:
  - APIs: `vpe10_construct_vpe_desc_writer`, `vpe10_vpe_desc_writer_init`, `vpe10_vpe_desc_writer_add_plane_desc`, `vpe10_vpe_desc_writer_add_config_desc`, `vpe10_vpe_desc_writer_complete`.
  - Inputs include descriptor addresses, `tmz`, and config `reuse` flag.
- **Dependencies**: `vpe_desc_writer.h`, shared `vpe_buf`, `vpe_status`.
- **Integration role**: Sits above plane/config descriptor builders; likely emits the submit-ready descriptor list consumed by hardware/firmware.
- **Risks**:
  - Incorrect ordering or completion semantics may invalidate entire submission.
  - `reuse` handling can create stale-config hazards if synchronization rules are wrong.
- **Study notes**:
  - Inspect implementation for descriptor entry format and termination markers.
  - Trace how `cd` argument in init affects descriptor composition.

---

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_vpec.h`

- **Purpose**: Minimal VPE10 VPEC interface: construction and swizzle-mode capability check.
- **Important symbols/config**:
  - `vpe10_construct_vpec`.
  - `vpe10_vpec_check_swmode_support(struct vpec *, const struct vpe_surface_info *)`.
- **Dependencies**: `vpec.h`, plus `vpe_priv`, `vpe_surface_info`.
- **Integration role**: Chip-specific VPEC block setup and pre-validation hook for surface swizzle compatibility.
- **Risks**:
  - Very small API suggests critical logic is hidden in implementation; missed swizzle constraints can cause runtime failures/corruption.
- **Study notes**:
  - Locate implementation to enumerate exact supported swizzle modes and constraints by format/tiling.
  - Cross-check against resource-level format support checks for consistency.

