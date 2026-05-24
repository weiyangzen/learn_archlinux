# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_config_writer.h

Source group: `group-020749-990bbd6cf9fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_background.h`
- **Purpose:** Declares a VPE10 helper to split a background “gap” rectangle into smaller rectangles under hardware/layout constraints.
- **Important symbols/config:** `vpe10_split_bg_gap(...)` with controls for `max_width`, `max_gaps`, and `num_multiple`; outputs via `gaps` and `num_gaps`.
- **Dependencies:** `resource.h` for `struct vpe_rect`; C/C++ linkage guards.
- **Integration role:** Likely used by composition/background-fill logic when a single region cannot be emitted directly.
- **Risks:** Output-buffer bound handling (`max_gaps`) and rounding behavior (`num_multiple`) are implementation-critical; caller must provide valid pointers.
- **Study notes:** Inspect implementation and call sites to confirm split policy (horizontal vs tiled), overflow handling, and failure conditions.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_cdc_be.h`
- **Purpose:** Backend (BE) CDC register schema + programming API for VPE10.
- **Important symbols/config:** Default sync constants (`VUPDATE_OFFSET/WIDTH`, `VREADY_OFFSET`); register/field list macros; `struct vpe10_cdc_be` with `base + regs/shift/mask`.
- **Dependencies:** `cdc.h`, `reg_helper.h`, pixel format/swizzle enums, `vpe_rect`.
- **Integration role:** Programs BE global sync and P2B crossbar/format path after FE setup.
- **Risks:** Hardcoded default timing may not fit all modes; FE/BE viewport or format mismatch can cause corruption.
- **Study notes:** Verify init path in `vpe10_construct_cdc_be` and ordering relative to FE trigger/sync programming.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_cdc_fe.h`
- **Purpose:** Frontend (FE) CDC register schema + API for surface/crossbar/viewport programming.
- **Important symbols/config:** Extensive clock/reset/power/viewport fields; same default sync constants; `struct vpe10_cdc_fe`; APIs for surface config, crossbar config, viewport.
- **Dependencies:** `cdc.h`, `reg_helper.h`, VPE pixel/rotation/swizzle enums.
- **Integration role:** FE prepares input interpretation and viewport state before BE consumption and global sync trigger.
- **Risks:** Power-gating/reset sequencing errors, luma/chroma viewport mismatch, and stale `VPFE_VR_STATUS` handling.
- **Study notes:** Trace call sequence around `VPCDC_GLOBAL_SYNC_TRIGGER` and any readiness polling.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_cm_common.h`
- **Purpose:** Shared color-management helpers for LUT/PWL programming, matrix programming, and transfer-function translation.
- **Important symbols/config:** `vpe10_xfer_func_*` and `color_matrices_reg` structures; `cm_rgb_channel`; helper APIs for PWL, color matrix, GAMCOR xfer func, curve translation.
- **Dependencies:** `color.h`, `hw_shared.h`, `config_writer`, `transfer_func`, `pwl_*` types.
- **Integration role:** Common backend used by DPP/MPC color pipelines for degamma/gamma/CSC data conversion to hardware register format.
- **Risks:** Precision/quantization behavior (`fixpoint`), “dirty” flag semantics, and channel mapping correctness.
- **Study notes:** Confirm how translation failures are handled and when helper output is cached vs reprogrammed.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_cmd_builder.h`
- **Purpose:** Declares VPE10 command-buffer construction entry points.
- **Important symbols/config:** `vpe10_construct_cmd_builder`, `vpe10_build_noops`, `vpe10_build_vpe_cmd`, `vpe10_build_plane_descriptor`.
- **Dependencies:** `cmd_builder.h`, VPE private/context buffer types.
- **Integration role:** Central assembly layer converting validated pipeline state into hardware command streams/descriptors.
- **Risks:** Command size/accounting errors, descriptor ordering issues, and status propagation failures.
- **Study notes:** Review implementation for buffer pointer advancement and required dword alignment/padding.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_command.h`
- **Purpose:** Bitfield definitions and helpers for VPE descriptor/plane command encoding.
- **Important symbols/config:** Descriptor/plane shift+mask constants, `VPE_PLANE_CFG_SUBOP`, element-size enum, `VPE_DESC_CMD_HEADER`, `VPE_PLANE_CFG_CMD_HEADER`.
- **Dependencies:** `vpe_command.h` for generic opcode/header macros.
- **Integration role:** Low-level ABI contract consumed by command builder and interpreted by firmware/hardware.
- **Risks:** Bitfield mistakes are high impact; address comments imply strict alignment/TMZ-reuse-bit coupling.  
  Notable review target: `VPE_PLANE_CFG_CMD_HEADER` uses `npd0` for `NPD1` field packing, which may be intentional or a typo.
- **Study notes:** Cross-check macro packing against hardware spec and unit tests/golden command streams.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_config_writer.h`
- **Purpose:** VPE10-specific config-writer initialization API.
- **Important symbols/config:** `vpe10_config_writer_init(struct config_writer *writer)`.
- **Dependencies:** `config_writer.h`.
- **Integration role:** Likely installs register-write callbacks/packing behavior used by CM/DPP/MPC programming helpers.
- **Risks:** Header is minimal; behavior fully hidden in implementation, so incorrect init could silently affect all programming paths.
- **Study notes:** Inspect init body for function-pointer setup, write batching rules, and endianness/packing assumptions.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_dpp.h`
- **Purpose:** Full VPE10 DPP register map and programming API (format conversion, keying, CSC, scaling, transfer functions, CRC, power).
- **Important symbols/config:** Massive register/field macro tables; `struct vpe10_dpp`; scaler enums (`vpe10_coef_filter_type_sel`, `vpe10_dscl_autocal_mode`, `vpe10_dscl_mode_sel`); `IDENTITY_RATIO`.
- **Dependencies:** `dpp.h`, `transform.h`, `reg_helper.h`, plus many pipeline types (`scaler_data`, `transfer_func`, `stream_ctx`, etc.).
- **Integration role:** Per-plane processing stage before composition, handling both geometric scaling and color-domain conversions.
- **Risks:** Very large macro surface area (drift/typo risk), tap/line-buffer constraints, mode-dependent luma/chroma handling, and power-state transitions for scaler/GAMCOR memories.
- **Study notes:** Map high-level programming order (`program_cnv` → scaler setup → transfer/gamut/post-CSC), and verify tap validation + LB partition math paths.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/vpe10_mpc.h`
- **Purpose:** Full VPE10 MPC register map and API for composition/output color pipeline (blending, OCSC, OGAM, shaper/1D LUT/3D LUT, gamut remap, CRC).
- **Important symbols/config:** Extensive common + VPE10 macro lists; `struct vpe10_mpc`; APIs for MPCC mux/blending, output CSC/gamma, movable CM, direct/indirect 3D LUT programming.
- **Dependencies:** `mpc.h`, `reg_helper.h`, and shared color/LUT types (`pwl_params`, `tetrahedral_params`, `transfer_func`, `vpe_buf`).
- **Integration role:** Post-DPP composition and final output color shaping stage, including advanced CM blocks.
- **Risks:** Complex update-state and LUT-bank switching semantics, memory power controls for OGAM/1DLUT/shaper/3DLUT, and indirect 3DLUT buffer-format assumptions.
- **Study notes:** Audit sequencing for power-on/program/select-current flows and synchronization when switching between direct and indirect LUT programming paths.

