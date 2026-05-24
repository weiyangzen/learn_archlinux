# Research: sources/virtualization-containers/qemu/target/xtensa/core-test_kc705_be/gdb-config.c.inc

Source group: `group-036784-29041e727af0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-test_kc705_be/core-isa.h`

- **Purpose**: Auto-generated Xtensa core capability header for `test_kc705_be`; it is the canonical feature/config contract used by HAL/system code for this core variant.
- **Important symbols/configuration**:
  - ISA profile: big-endian (`XCHAL_HAVE_BE=1`), windowed registers (`32` AREGs), density/loops/mul/div enabled, `THREADPTR`, booleans, coprocessor enable, MAC16.
  - DSP/audio profile: HiFi2/HiFi2EP present; most Fusion/ConnX/Vectra/FP/DFP options disabled.
  - Cache/memory: 16KB I-cache + 16KB D-cache, 32B lines, 4-way set associative (privileged section), D-cache writeback, no coherence.
  - Interrupt/exception model: 22 interrupts, 3 timers, NMI, XEA2 vectors, explicit vector addresses/offsets, debug level and masks.
  - Debug/MMU: OCD + TRAX (256KB), 8 perf counters, full PTP MMU with ASID/rings config.
- **Dependencies**:
  - Included via `xtensa/config/core.h` (as noted in header comment).
  - Privileged block gated by `XTENSA_HAL_NON_PRIVILEGED_ONLY`.
  - References external constants/types from Xtensa HAL headers (for example `XTENSA_HWVERSION_RE_2012_0`, interrupt type enums used elsewhere).
- **Integration role**: Drives conditional compilation and runtime assumptions for QEMU Xtensa target support (ISA decode expectations, exception/interrupt layout, MMU/cache/debug behavior).
- **Risks**:
  - Any mismatch with actual emulated core behavior can cause subtle ABI/debug/exception bugs.
  - Vector/interrupt constants are high-impact; wrong values break trap entry and debug workflows.
  - Feature toggles (for example HiFi2EP/MMU/atomic ops) must stay consistent with register exposure and instruction support.
- **Study notes**:
  - Treat this file as generated source-of-truth, not hand-edited logic.
  - When debugging target behavior, first confirm relevant `XCHAL_HAVE_*` and vector/interrupt macros here.

## FILE: `sources/virtualization-containers/qemu/target/xtensa/core-test_kc705_be/gdb-config.c.inc`

- **Purpose**: Register-definition table (via `XTREG(...)`) for GDB integration of this Xtensa core; defines register order, offsets, widths, and metadata for debugger access.
- **Important symbols/configuration**:
  - Core register sets: `pc`, `ar0..ar31`, aliased `a0..a15`, loop regs (`lbeg/lend/lcount`), `sar`, window registers, `ps`, `threadptr`.
  - System/debug regs: exception state (`epc*`, `eps*`, `excsave*`, `exccause`, `excvaddr`), interrupt/timer regs, break/watch regs (`ibreak*`, `dbreak*`), `prid`, `ccount/ccompare*`.
  - MMU/TLB regs: `ptevaddr`, `mmid`, `rasid`, `itlbcfg`, `dtlbcfg`, ASID/page-size-related fields.
  - DSP/HiFi-related regs: `aep*`, `aeq*`, and `ae_*` fields.
  - Bitfield/masked virtual regs use `xtensa_mask*` helpers; terminated by `XTREG_END`.
- **Dependencies**:
  - Requires `XTREG`/`XTREG_END` macro definitions from surrounding build/include context.
  - Uses external mask symbols (`xtensa_mask0...xtensa_mask41`) not defined in this snippet.
  - Must align with core capability config (`core-isa.h`) for optional register presence.
- **Integration role**: Feeds QEMU/GDB stub register packet mapping so debugger reads/writes the correct architectural and pseudo registers for `test_kc705_be`.
- **Risks**:
  - Layout drift (offset/width/order) breaks remote debugging compatibility.
  - Exposing registers for unsupported features or missing required ones causes inconsistent debugger state.
  - Endianness/core-option mismatches can corrupt interpreted values.
- **Study notes**:
  - Interpret `XTREG` fields using the macro definition site (not present here); field semantics are encoded there.
  - Validate this table alongside `core-isa.h` whenever enabling/disabling Xtensa options in the target.

