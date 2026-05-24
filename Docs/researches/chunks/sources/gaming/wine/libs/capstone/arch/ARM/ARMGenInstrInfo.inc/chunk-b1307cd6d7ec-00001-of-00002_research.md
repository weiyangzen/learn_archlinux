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
