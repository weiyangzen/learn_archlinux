# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_sh_mask.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_sh_mask.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_sh_mask.h/chunk-7e64b8d1d5e8-00001-of-00002_research.md` |
| 2 | 262144-486495 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_sh_mask.h/chunk-7e64b8d1d5e8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7e64b8d1d5e8-00001-of-00002`

## `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_sh_mask.h` (Chunk 1/2)

### Purpose
This header is a generated register bitfield map for AMD VPE 6.1.0 bring-up. It defines `__SHIFT` and `__MASK` macros used to pack/unpack MMIO register fields safely and consistently in driver code.

### Important symbols and configuration surface
- Core pattern: `REGISTER__FIELD__SHIFT` + `REGISTER__FIELD_MASK`.
- VPE decode/control block (`VPEC_*`): microcode load/start (`VPEC_UCODE_*`, `VPEC_DEC_START`), thread/F32 control (`VPEC_F32_CNTL`), clocks/power/PG (`VPEC_CLK_CTRL`, `VPEC_POWER_CNTL`, `VPEC_PG_CNTL`), global control/status/interrupts (`VPEC_CNTL*`, `VPEC_STATUS*`, `VPEC_INT_STATUS`), debug/CRC/perf counters.
- Scheduler/queue programming (`VPEC_QUEUE0..7_*`): repeated per-queue RB/IB/CMDIB base, size, rptr/wptr, doorbell, preempt, context status, VMID/privilege bits.
- Memory/request behavior knobs: burst/credit/ordering (`VPEC_MEMREQ_BURST_CNTL`, `VPEC_CREDIT_CNTL`, `VPEC_RELAX_ORDERING_LUT`).
- Pixel/format conversion block (`VPCNVC_*`): surface pixel format, conversion/clamp/bypass, keyer, alpha LUT, pre-dealpha/realpha, pre-CSC matrix coefficients.
- Scaler block (`VPDSCL_*`): filter coefficient RAM programming, tap control, scale ratios, init phases, overscan, update/autocal state.
- Chunk ends mid-definition (`VPDSCL_EXT_OV...`), so this is not the full file view.

### Dependencies
- Depends on companion register-address definitions (offset/index headers) and MMIO read/write helpers elsewhere in the driver.
- Consumed by low-level VPE programming paths that build register values via bit operations.

### Integration role
This file is foundational “hardware contract” metadata: higher-level VPE init, queue submission, context switching, scaling, and color pipeline code should reference these macros instead of hardcoded bit positions.

### Risks
- Writing reserved bits (`RESERVED*` fields are explicitly present) can cause undefined hardware behavior.
- Queue programming has strict alignment/size semantics (`*_OFFSET` shifted fields, `*_BASE_LO` masked alignment); mispack can corrupt command parsing.
- Security/isolation risk if `RB_VMID`, `IB_PRIV`, trust-level, or preemption bits are misconfigured.
- Update-pending handshakes (`*_UPDATE_PENDING`) imply sequencing requirements; ignoring them can produce torn config.
- Generated-header drift risk: if this CL-generated mask file mismatches silicon/firmware expectations, all downstream register programming is suspect.

### Study notes
- Treat this as generated data, not hand-edited logic.
- Best way to study: trace one queue end-to-end (`QUEUE0_*`) then map repeated pattern across `QUEUE1..7`.
- Pair this mask header with the corresponding register offset header and the VPE programming callsites to reconstruct actual write sequences.

### Chunk 2: `chunk-7e64b8d1d5e8-00002-of-00002`

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe10/inc/asic/bringup_vpe_6_1_0_sh_mask.h` (chunk `00002-of-00002`)

- **Purpose**
  - This chunk is a generated bitfield-definition header for VPE 6.1.0 display/pipe hardware blocks.
  - It defines `__SHIFT` and `__MASK` macros for register fields, used by low-level register programming code to pack/unpack values safely.

- **Important symbols/configuration groups**
  - **Timing/scaler basics**: `VPOTG_*`, `VPDSCL_*`, `VPLB_*` (blanking windows, recout geometry, line buffer/memory power, debug taps).
  - **Color pipeline (VPDPP/VPCM)**:
    - `VPCM_POST_CSC_*`, `VPCM_GAMUT_REMAP_*`, `VPCM_BIAS_*`, `VPCM_GAMCOR_*` (+ large `RAMA_REGION_*` tables).
    - Control/status flags include mode vs current-mode fields and host/debug LUT control bits.
  - **Compositor/MPC path**:
    - `VPMPCC_CONTROL`, gains/background fields, OGAM (`VPMPCC_OGAM_*`), MCM shaper/1D LUT/3D LUT (`VPMPCC_MCM_*`), output CSC (`VPMPC_OUT0_*`).
    - Extensive memory power-control/status fields for OGAM/MCM memories.
  - **Output formatting/post-processing**:
    - `VPFMT_*` (clamp, truncate/dither depth, random seeds, dynamic expansion).
    - `VPOPP_PIPE_*` and `VPOPP_TOP_*` (pipe enable/bypass/alpha, CRC, top-level debug/clock gate).
  - **CDC/front-end-back-end orchestration**:
    - `VPCDC_FE0_*`, `VPCDC_BE0_*`, global sync, reset, mem power, timeout, debug muxing.
  - **Perf/debug infrastructure**:
    - `PERFCOUNTER_*`, `PERFMON_*`, and multiple `*_DEBUG_ID`/`*_TEST_DEBUG_*` index-data ports.

- **Dependencies**
  - Depends on companion register-address headers and register access helpers in vpelib (this file only gives field bit positions/masks).
  - Callers need standard bitfield compose/extract macros/functions (shift + mask discipline) and MMIO read/write primitives.

- **Integration role**
  - Serves as the ABI contract between driver code and hardware register layout for this ASIC stepping.
  - Enables configuration sequencing across the whole VPE path: input decode/format -> scaling/color transforms -> composition -> output format -> diagnostics/perf.

- **Risks / gotchas**
  - **Ordering hazards**: many blocks expose `*_UPDATE_PENDING`, `*_MODE_CURRENT`, soft-reset, and clock-gate bits; incorrect write order can cause partial latch or stale config.
  - **Power-state hazards**: `*_MEM_PWR_CTRL` fields imply required bring-up/bring-down sequencing before LUT/3DLUT programming.
  - **Bit-width mistakes**: several fields are 12/13/14/16/18-bit; truncation or overflow bugs are easy if callers do not clamp before shifting.
  - **Generated-header drift**: if address/offset headers and this mask header mismatch by ASIC revision, programming silently targets wrong bits.

- **Study notes**
  - Treat each `addressBlock` as a subsystem boundary and map it to the corresponding programming stage.
  - For each programmable LUT path (GAMCOR/OGAM/MCM 1D/3D), document:
    - mode-enable bits,
    - LUT index/data/control registers,
    - RAMA region/segment metadata,
    - memory power prerequisites.
  - Build a per-block “safe sequence” checklist: ungate clock -> deassert reset -> power memory -> program tables -> commit/trigger -> verify `*_CURRENT`/status bits.
