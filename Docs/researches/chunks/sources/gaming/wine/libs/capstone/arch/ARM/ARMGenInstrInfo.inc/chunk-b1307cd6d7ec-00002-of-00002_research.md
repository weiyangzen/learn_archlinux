## `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenInstrInfo.inc` (chunk `...00002-of-00002`)

### Purpose
This chunk is the tail of a generated instruction-metadata table under `#ifdef GET_INSTRINFO_MC_DESC` (ending at `#endif`).  
It appears to map instruction records to operand-layout descriptors via entries like:

- `{ <operand_count_or_class>, OperandInfoNNN }`
- occasional `{ 0, nullptr }` placeholders/sentinels

### Important symbols / configuration seen
- `OperandInfo###` symbols (`OperandInfo196` … `OperandInfo419`, etc.) are reused heavily, implying shared operand schemas across many opcodes/variants.
- Integer prefixes (`1` to `11`, plus `0`) likely encode operand-count/shape metadata for each instruction entry.
- Compile-time gate: `GET_INSTRINFO_MC_DESC`.

### Dependencies
- Depends on earlier definitions of all referenced `OperandInfo###` arrays/structs (not in this chunk).
- Depends on opcode ordering generated elsewhere in the same `.inc` so table index aligns with instruction enum/descriptor arrays.
- Consumed by Capstone/LLVM-style ARM MC instruction descriptor logic in Wine’s vendored Capstone backend.

### Integration role
This table is part of the ARM backend’s static decode/disassembly metadata pipeline: instruction descriptor index -> operand schema.  
The repeated patterns suggest systematic coverage of ISA variants (condition forms, vector forms, lane/immediate variants, etc.), all normalized through shared operand templates.

### Risks
- High index-coupling risk: any enum/order drift between opcode tables and this array causes silent mis-decode.
- `nullptr` entries likely represent “no operand info” cases; misuse can cause missing operands or fallback behavior.
- Manual edits are risky and typically overwritten by regeneration (likely TableGen-generated artifact).

### Study notes
- Treat as generated data, not hand-maintained logic.
- To understand semantics, trace:
  1. where `OperandInfo###` are defined in this file,
  2. where this table is named/declared,
  3. how index maps to ARM opcode enums in adjacent generated sections.
- For debugging wrong operand decode, verify generator/version consistency across all ARM `*Gen*Info.inc` files rather than patching this table directly.
