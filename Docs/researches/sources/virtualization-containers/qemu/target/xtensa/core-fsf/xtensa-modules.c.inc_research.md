# Research: sources/virtualization-containers/qemu/target/xtensa/core-fsf/xtensa-modules.c.inc

Source group: `group-036781-2f13bed86c43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/xtensa/core-fsf/core-isa.h`

- **Purpose**: Auto-generated Xtensa core capability/config header for the `fsf` core variant; exposes compile-time `XCHAL_*` feature switches used by HAL/emulator code.
- **Important symbols/configuration**:  
  `XCHAL_HAVE_BE=1`, `XCHAL_HAVE_WINDOWED=1`, `XCHAL_NUM_AREGS=64`, `XCHAL_HAVE_DENSITY=1`, `XCHAL_HAVE_LOOPS=1`, `XCHAL_HAVE_NSA=1`, `XCHAL_HAVE_ABS=1`, many optional ISA extensions disabled (MUL/FP/CP/etc).  
  Cache: 8 KiB I/D, 2-way, 16-byte lines, non-writeback.  
  Interrupts: 17 total, 4 levels, 3 timers (`CCOMPARE0..2`), explicit per-level masks and per-interrupt type/level mapping.  
  Exceptions/vectors: XEA2, fixed reset/user/kernel/debug vector addresses.  
  MMU: TLB-based with `XCHAL_HAVE_PTP_MMU=1`, ASID bits=8, rings=4.
- **Dependencies**: Consumed by Xtensa HAL/QEMU target code; relies on external Xtensa constants/macros (e.g., `XTHAL_INTTYPE_*`, timer unconfigured sentinel) from other Xtensa headers.
- **Integration role**: Defines the authoritative hardware contract for this core flavor; decode/privilege/interrupt/MMU behavior in runtime code should align with these macros.
- **Risks**:  
  Config drift between this header and generated ISA tables/runtime logic can cause subtle decode/exception mismatches.  
  `#ifndef XTENSA_HAL_NON_PRIVILEGED_ONLY` splits privileged data; non-privileged builds may silently lose required definitions if not handled carefully.
- **Study notes**: Cross-check this file against `xtensa-modules.c.inc` for feature parity (`loops`, `density`, `nsa`, register/window behavior, MMU/TLB/sysregs, interrupt-related sysregs).

## `sources/virtualization-containers/qemu/target/xtensa/core-fsf/xtensa-modules.c.inc`

- **Purpose**: Large generated ISA description blob for Xtensa `fsf`; drives instruction decode/encode, operand transforms, opcode metadata, register/state/sysreg modeling.
- **Important symbols/configuration**:  
  `sysregs[]` (49 entries), `states[]` (58 entries), one regfile (`AR`, 64 regs).  
  Bitfield extract/set helpers for 24-bit and 16-bit formats (`Field_*`).  
  Operand codecs (`Operand_*_encode/decode`, many with PC-relative `ator/rtoa`).  
  Iclass arg/state access tables (`xtensa_arg_internal`, read/write/mutate semantics).  
  Opcode encode stubs (`Opcode_*`) and opcode table (`opcodes[]`, 291 entries).  
  Slot decoders (`Slot_inst_decode`, `Slot_inst16a_decode`, `Slot_inst16b_decode`), format/length decoders, and top-level `xtensa_modules` struct.
- **Dependencies**: `qemu/osdep.h`, `xtensa-isa.h`, `xtensa-isa-internal.h`; depends on internal Xtensa ISA types/flags (`xtensa_insnbuf`, `XTENSA_OPCODE_IS_*`, `XTENSA_OPERAND_IS_*`, etc.).
- **Integration role**: Central runtime ISA module used by Xtensa target infrastructure for disassembly/assembly semantics and decode dispatch, including privileged/system instructions and TLB/cache ops.
- **Risks**:  
  Auto-generated monolith is fragile for manual edits; local tweaks are likely to be overwritten by regeneration.  
  Decode functions return numeric opcode indices; table ordering changes can break behavior if generation artifacts are mixed.  
  Bit-manip/sign-extension logic relies on exact widths and casting patterns; portability/regression risk if types/macros change.  
  Branch/PC-relative operand conversions embed alignment assumptions (`+0x4`, masking) that must match frontend and translator behavior.
- **Study notes**:  
  Start from `xtensa_modules` bottom summary to orient counts/entry points.  
  For a specific instruction, trace path: `format_decoder` -> slot decoder -> opcode index -> `opcodes[]` -> iclass/operands/state args.  
  Validate consistency with `core-isa.h` capabilities (enabled instructions, sysregs, interrupt/MMU-related instructions).

