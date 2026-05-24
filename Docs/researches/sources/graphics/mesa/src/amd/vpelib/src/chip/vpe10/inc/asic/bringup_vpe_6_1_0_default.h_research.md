# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_default.h

Source group: `group-020751-3b3f29c91e79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_default.h`

- **Purpose:** Auto-generated VPE 6.1.0 register reset/default table (`*_DEFAULT`) for bring-up and baseline programming/validation.
- **Important symbols/configuration:**  
  - Core decode/control defaults under `vpe_vpedec` (e.g., `regVPEC_VERSION_DEFAULT = 0x00000601`, queue/control/power/timestamp/perf/debug registers).  
  - 8 queue templates (`QUEUE0..QUEUE7`) with repeated RB/IB/CMDIB/doorbell/context fields.  
  - Pixel pipeline blocks: `VPCNVC` (format/CSC), `VPDSCL` (scaler), `VPCM` (post-CSC/gamma/gamut), `VPMPCC`/`VPMPC` (blend/composition/OGAM/MCM/OCSC), `VPFMT` and `VPOPP` output path, `VPCDC` frontend/backend, perf/debug index blocks.
- **Dependencies:** Paired with offset/address headers (notably `bringup_vpe_6_1_0_offset.h`) and likely mask/shift headers plus MMIO helper macros in vpelib.
- **Integration role:** Serves as “golden defaults” reference for init code and/or post-reset sanity checks across the full VPE pipeline.
- **Risks:**  
  - Hardware-generation specific; reusing on other ASIC revisions can misprogram blocks.  
  - Bulk-writing defaults can overwrite runtime state (LUTs, CSC/gamut/gamma settings, power controls).  
  - Security/privilege-sensitive fields (e.g., MMHUB trust-level controls) should not be changed casually.
- **Study notes:** Structure maps cleanly to pipeline order (`NVC -> DSCL -> PCM -> MPC/MPCC -> OPP -> CDC`) and queue patterns are highly repetitive, useful for scripted auditing.

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_offset.h`

- **Purpose:** Auto-generated register offset map for VPE 6.1.0 (`reg*` and `ix*`), grouped by address block, with `*_BASE_IDX` metadata.
- **Important symbols/configuration:**  
  - `vpe_vpedec` block starts with documented base `0x46000`; full queue register maps for 8 queues.  
  - Pipeline/config blocks mirror the default header naming exactly (`VPCNVC`, `VPDSCL`, `VPCM`, `VPMPCC`, `VPMPC`, `VPFMT`, `VPOPP`, `VPCDC`, perf/debug indirect indexes).  
  - `*_BASE_IDX` is consistently `0` in this file.
- **Dependencies:** Must be combined with IP base-address data (e.g., from `vpe_1_0_offset.h`) and register access macros to compute actual MMIO addresses.
- **Integration role:** Canonical symbolic-to-numeric register address layer used by driver programming paths and bring-up routines.
- **Risks:**  
  - Any mismatch vs corresponding default/mask headers causes wrong register programming.  
  - Offsets alone are insufficient; wrong segment/base selection yields invalid MMIO targets.  
  - Large generated tables are hard to review manually; accidental edits are high-risk.
- **Study notes:** Queue blocks follow regular strides, making consistency checks script-friendly and useful for detecting generation drift.

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/vpe_1_0_offset.h`

- **Purpose:** Defines VPE IP base/size topology (instances and segments) via structs and constants/macros.
- **Important symbols/configuration:**  
  - `MAX_INSTANCE = 9`, `MAX_SEGMENT = 7`.  
  - `VPE_BASE` has only `INST0` populated (`SEG0=0x00011800`, `SEG1=0x02456C00`, `SEG2=0x3C56C000`; others zero).  
  - `VPE_SIZE` has segment sizes for segment 0..2 (`0x1400`, `0x400`, `0x4000`), others zero.  
  - Macro duplicates (`VPE_BASE__INSTx_SEGy`) mirror struct data.
- **Dependencies:** Consumed alongside per-register offset headers to resolve final register address location per instance/segment.
- **Integration role:** Root address map for selecting the correct MMIO segment before applying register offsets.
- **Risks:**  
  - Non-zero data only for instance 0; using other instances without guard checks could target address `0`.  
  - Dual representation (struct + macros) introduces potential divergence if edited manually.  
  - Segment semantics are not explained here; callers must already know which block belongs to which segment.
- **Study notes:** Treat this as the hardware address-anchor file; verify all callers validate instance/segment before address calculation.

