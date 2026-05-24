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

