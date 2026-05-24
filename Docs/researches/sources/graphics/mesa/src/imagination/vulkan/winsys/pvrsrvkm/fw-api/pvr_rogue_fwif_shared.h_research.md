# Research: sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/fw-api/pvr_rogue_fwif_shared.h

Source group: `group-021456-6ef6f9367e76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/fw-api/pvr_rogue_fwif.h`

- **Purpose:** Defines the main Rogue firmware command interface payloads for Vulkan winsys (TA/Geom, 3D/Frag, Transfer, 2D, Compute, Abort), plus per-DM flags and fixed heap offsets used by firmware register programming.
- **Important symbols/configuration:** `ROGUE_FWIF_RENDERFLAGS_*`, `ROGUE_FWIF_TAFLAGS_*`, `ROGUE_FWIF_COMPUTE_FLAG_*`; command structs `rogue_fwif_cmd_ta`, `rogue_fwif_cmd_3d`, `rogue_fwif_cmd_transfer`, `rogue_fwif_cmd_2d`, `rogue_fwif_cmd_compute`; register blocks `rogue_fwif_ta_regs`, `rogue_fwif_3d_regs`, `rogue_fwif_transfer_regs`, `rogue_fwif_cdm_regs`; size/ABI guards via `static_assert(... <= ROGUE_FWIF_DM_INDEPENDENT_KICK_CMD_SIZE)` and `offsetof(...)=0`.
- **Dependencies:** Pulls hardware/register definitions from `hwdef/rogue_hw_defs.h`, shared ABI types from `pvr_rogue_fwif_shared.h`, winsys limits like `PVR_TRANSFER_MAX_RENDER_TARGETS` from `pvr_winsys.h`, plus alignment helpers from `util/macros.h`.
- **Integration role:** This is the concrete UM->KM->FW command layout contract; kernel-side patching relies on shared-first members (`cmd_shared`/`cmn` at offset 0) while firmware consumes register/control payloads exactly as packed here.
- **Risks:** High ABI fragility (field order/alignment/size are protocol); feature/BRN-conditional fields can be misprogrammed if gating logic diverges; command growth beyond `1024` bytes will hard-fail bridge checks; typo-like doc syntax (`/**@}/`) hints at maintenance rough edges in generated docs.
- **Study notes:** Trace where each flag set is produced/validated in submit paths, especially overlap/security bits; map BRN-guarded fields to device-info checks; verify heap fixed-offset macros are consistently matched by shader/PDS code expectations.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/fw-api/pvr_rogue_fwif_rf.h`

- **Purpose:** Provides a minimal RF command/register payload wrapper for compute stream addressing (`cdm_*` fields), likely for a reduced/specialized firmware command path.
- **Important symbols/configuration:** `rogue_fwif_rf_regs` union of `cdm_cb_base` vs `cdm_ctrl_stream_base` (mode-dependent), plus `cdm_cb_queue` and `cdm_cb`; `rogue_fwif_rf_cmd` containing aligned `regs`.
- **Dependencies:** Uses shared fwif header and `util/macros.h` alignment support.
- **Integration role:** Intended to be embedded in a larger command container; explicit comment says `regs` must be last member of the containing structure, implying tail-layout assumptions in producer/consumer code.
- **Risks:** Union semantics are easy to misuse if feature mode is wrong; “must be last member” is a soft rule (no compile-time assert here), so accidental struct changes could silently break ABI expectations.
- **Study notes:** Locate all `rogue_fwif_rf_cmd` container definitions/usages and verify the last-member rule is enforced by convention or additional static assertions elsewhere.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/fw-api/pvr_rogue_fwif_shared.h`

- **Purpose:** Defines shared cross-BVNC firmware interface primitives and limits used across command headers: address types, UFO sync payloads, CCB control, PR buffer state, shared TA/3D block, context-switch register snapshots, and reset-reason reporting.
- **Important symbols/configuration:** Core limits `ROGUE_FWIF_CCB_CMD_MAX_UFOS`, `ROGUE_FWIF_DM_INDEPENDENT_KICK_CMD_SIZE`; shared types `rogue_fwif_dev_addr`, `rogue_fwif_ufo`, `rogue_fwif_cmd_common`, `rogue_fwif_cmd_ta_3d_shared`, `rogue_fwif_cccb_ctl`; reset enums `rogue_context_reset_reason`.
- **Dependencies:** Minimal standard types (`stdbool.h`, `stdint.h`) and macro/alignment helpers.
- **Integration role:** Acts as the stable ABI substrate between user-mode driver, kernel services, and firmware; other fw-api headers build command-specific payloads on top of these shared structs/constants.
- **Risks:** ABI correctness depends on exact packing/alignment and consistent interpretation across components; `bool` in shared structs requires consistent compiler ABI assumptions; macro `ROGUE_FWIF_TAREGISTERS_CSWITCH_SIZE` references `struct rogue_fwif_taregisters_cswitch` (name mismatch vs defined `rogue_fwif_ta_regs_cswitch`), a latent bug if expanded.
- **Study notes:** Verify all sizeof/offset assumptions at build boundaries, audit CCB offset handling for wrap/dependency correctness, and confirm reset-reason values align with firmware trace/error decoding paths.

