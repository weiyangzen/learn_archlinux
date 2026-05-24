# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_mask.h

Source group: `group-020758-120ad107e9b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_mask.h`

### Purpose
Defines bit masks for VPE 2.0 hardware registers as C preprocessor macros (`*_MASK`). This is a low-level register-description header used by driver code to compose/read MMIO register fields safely.

### Important Symbols / Configuration Structure
- Naming pattern is consistent: `REGISTER__FIELD_MASK`.
- Major register families by prefix:
  - `VPEC_*`: command processor/control engine, queues, scheduling, firmware/thread control, interrupts, status, perf, power/clock.
  - `VPEP_*`, `VPCDC_*`, `VPDPP_*`, `VPDSCL_*`, `VPISHARP_*`, `VPCM_*`, `VPMPCC_*`, `VPMPC_*`, `VPFMT_*`, `VPOPP_*`: display/video processing pipeline blocks (format conversion, scaling, CSC, LUT/gamma, blend/composition, output formatting, CRC/debug, memory power states).
- Queueed execution is explicit and replicated across `VPEC_QUEUE0..7_*`:
  - Ring buffer control/base/rptr/wptr, IB/CMDIB/3DLUTIB control and pointers, doorbells, context status, preempt controls.
- Many `*_UPDATE_PENDING_MASK`, `*_MODE_CURRENT_MASK`, `*_SELECT_CURRENT_MASK` fields indicate double-buffered or latched hardware programming semantics.
- Heavy use of `RESERVED_*_MASK` fields signals strict “don’t touch reserved bits” requirements.

### Dependencies
- Consumed by register programming code in vpelib/driver paths that do read-modify-write and status polling.
- Typically paired with companion headers for register offsets and shifts (not shown here), since this file contains masks only.
- Relies on C integer literal width via `UL`; behavior depends on standard C macro expansion in kernel/driver-style code.

### Integration Role
This file is the bitfield contract between software and VPE20 hardware IP blocks. Any component that configures queues, firmware loading, power/clock gating, image pipeline stages, or diagnostics will use these masks to:
- Set individual fields without disturbing neighbors.
- Decode status/interrupt/error registers.
- Program LUT/gamma/shaper/scaler/color-remap pipelines.

### Risks / Fragility
- Extremely large, repetitive macro surface increases copy/paste drift risk (especially per-queue duplicated blocks).
- Reserved-bit fields are present everywhere; incorrect writes can trigger undefined hardware behavior.
- Some names like `*_MASK_MASK` are valid but easy to misuse or misread in code reviews.
- If field shifts or register definitions change across ASIC revisions, stale masks can silently misprogram hardware.
- `UL` literal assumptions can be subtle across 32/64-bit builds if not consistently cast in call sites.

### Study Notes
- Read by block prefix, not linearly; treat each prefix as one hardware sub-IP.
- Start with `VPEC_*` (queue/firmware/scheduling), then pipeline blocks (`VPCNVC` → `VPDSCL` → `VPCM`/`VPMPCC` → `VPFMT`/`VPOPP`).
- When tracing a feature, pair:
  1. enable/mode register,  
  2. coefficient/LUT registers,  
  3. update-pending/current-status registers,  
  4. mem power/clock gating registers,  
  5. CRC/debug status.
- For bring-up/debug, prioritize `*_STATUS`, `*_CRC_*`, `*_DEBUG_*`, and `*_TEST_DEBUG_*` masks.

