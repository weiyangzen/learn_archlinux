# Research: sources/gaming/wine/libs/capstone/arch/ARM/ARMGenInstrInfo.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenInstrInfo.inc`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/ARM/ARMGenInstrInfo.inc/chunk-b1307cd6d7ec-00001-of-00002_research.md` |
| 2 | 262144-287566 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/ARM/ARMGenInstrInfo.inc/chunk-b1307cd6d7ec-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b1307cd6d7ec-00001-of-00002`

## `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenInstrInfo.inc` (chunk 1/2)

- **Purpose:** Auto-generated ARM instruction metadata for Capstone’s LLVM-derived backend. This chunk defines opcode IDs and starts the machine-instruction descriptor tables used by decode/print logic.
- **Generation contract:** Header explicitly marks this as TableGen output (`Automatically generated file, do not edit`), with macro-gated sections `GET_INSTRINFO_ENUM` and `GET_INSTRINFO_MC_DESC`.
- **Important symbols:**
  - `enum { ARM_* ... ARM_INSTRUCTION_LIST_END = 3217 }`: dense opcode namespace covering pseudo ops, GlobalISel `G_*`, ARM/Thumb/Thumb2, VFP/NEON/MVE-style variants.
  - `MCOperandInfo OperandInfoN[]`: reusable operand schema templates (register/immediate/memory/PC-relative/generic) plus constraint bits.
  - `MCInstrDesc ARMInsts[]`: per-opcode mapping to `{operand_count, OperandInfo*}`; appears index-aligned to the opcode enum.
- **Key configuration/flags present:** `MCOI_OPERAND_*` kinds and operand flags such as `MCOI_TIED_TO`, `MCOI_Predicate`, `MCOI_OptionalDef`, `MCOI_EARLY_CLOBBER`, `MCOI_LookupPtrRegClass`.
- **Dependencies visible in chunk:** LLVM MC-style types/constants (`MCInstrDesc`, `MCOperandInfo`, `MCOI_*`) and ARM register-class IDs (`ARM_GPRRegClassID`, `ARM_QPRRegClassID`, `ARM_DPRRegClassID`, `ARM_CCRRegClassID`, etc.).
- **Integration role:** Central data bridge between numeric opcode IDs and operand semantics; other ARM backend/disassembler components rely on this table for operand decoding, predicate handling, tied operands, and register-class validation.
- **Risks/maintenance notes:**
  - Ordering is critical: enum values and `ARMInsts[]` row positions must stay synchronized.
  - Manual edits are unsafe and will be overwritten by regeneration.
  - Numeric IDs are ABI-like within the backend; shifts can silently break cross-table lookups.
  - This is only chunk 1/2, so `ARMInsts[]` and possibly later descriptor content are incomplete in this view.
- **Study notes:**
  - Treat this file as generated data, not business logic.
  - For behavior changes, trace back to ARM `.td` TableGen sources and regenerate.
  - When debugging a specific opcode, use: enum ID -> `ARMInsts[id]` -> referenced `OperandInfoN` constraints.

### Chunk 2: `chunk-b1307cd6d7ec-00002-of-00002`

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
