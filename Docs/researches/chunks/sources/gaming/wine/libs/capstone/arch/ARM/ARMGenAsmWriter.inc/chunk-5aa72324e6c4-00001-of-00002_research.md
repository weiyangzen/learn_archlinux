## `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenAsmWriter.inc` (chunk `5aa72324e6c4-00001-of-00002`)

### Purpose
Auto-generated ARM/Thumb assembly writer logic for Capstone. This chunk is the core of `printInstruction(MCInst *MI, SStream *O)`, which maps decoded opcodes to textual mnemonics/operands and emits formatted assembly.

### Important symbols and configuration
- `AsmStrs[]` (`#ifndef CAPSTONE_DIET`): packed string table for mnemonics/prefix text.
- `OpInfo0[]`, `OpInfo1[]`: per-opcode encoded metadata; combined into `uint64_t Bits`.
- `Bits` layout drives printing via fragment switches:
  - Fragment 0..10 (`(Bits >> N) & mask`) choose print strategy.
  - Strategies call helpers like `printOperand`, `printPredicateOperand`, `printAddrMode*`, `printVectorList*`, `printSORegRegOperand`, etc.
- `CAPSTONE_DIET`: strips mnemonic string table path.
- `PRINT_ALIAS_INSTR` section: alias emission (`printAliasInstr`) with feature-gated rewrites (e.g., `HINT` -> `nop/yield/wfe/...`, `DSB` -> `dfb`) based on ARM mode/features.

### Dependencies
- Core types/utilities: `MCInst`, `MCOperand`, `SStream`.
- ARM-specific helpers/state mutators: `ARM_addVectorDataType`, `ARM_addVectorDataSize`, `ARM_addReg`, `set_mem_access`, `op_addImm`, `ARM_getFeatureBits`.
- Large helper surface assumed elsewhere in ARM printer backend (`printAddrMode*`, `printThumb*`, `printVector*`, etc.).

### Integration role
This file is a generated dispatch table for ARM disassembly rendering. It sits between decoded instruction IDs and final textual syntax, including:
- operand ordering,
- suffix/type emission (`.f32`, `.s16`, `.w`, etc.),
- memory/addressing syntax details,
- alias normalization conditioned on architecture features/mode.

### Risks and maintenance concerns
- **Generated artifact risk:** manual edits are fragile and will be overwritten.
- **Opaque encoding:** magic constants in `OpInfo*` and bit-fragment switches are hard to reason about without generator/TableGen sources.
- **Safety assumption:** `opcode` indexes directly into arrays; correctness depends on valid opcode range from upstream decode.
- **High coupling:** any mismatch between instruction definitions and generated fragments can silently misprint assembly.
- **Chunk is partial:** alias logic is truncated mid-case (`ARM_t2HINT` path), so full alias coverage cannot be validated from this chunk alone.

### Study notes
- Read this file as a deterministic print VM:
  1. `opcode -> Bits`,
  2. each fragment switch appends one formatting slice,
  3. helpers serialize specialized operand forms.
- For behavior changes, trace to TableGen/instruction definitions rather than editing here.
- For debugging a misprint, capture `opcode`, inspect `OpInfo0/1` entry, then walk fragment cases in order.
