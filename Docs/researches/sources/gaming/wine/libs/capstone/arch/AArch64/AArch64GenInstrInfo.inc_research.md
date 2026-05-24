# Research: sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenInstrInfo.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenInstrInfo.inc`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenInstrInfo.inc/chunk-e17026c421e8-00001-of-00002_research.md` |
| 2 | 262144-471186 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenInstrInfo.inc/chunk-e17026c421e8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e17026c421e8-00001-of-00002`

### `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenInstrInfo.inc` (chunk `00001/00002`)

- **Purpose:** Auto-generated TableGen include that defines AArch64 instruction metadata for Capstone/LLVM MC integration. This chunk contains:
  - `GET_INSTRINFO_ENUM`: numeric opcode enum (`AArch64_*`) from pseudo ops through real ISA ops.
  - Start of `GET_INSTRINFO_MC_DESC`: `MCOperandInfo` templates (`OperandInfo2...`) describing operand kinds, register classes, ties, and flags.

- **Important symbols/configuration:**
  - Macro gates: `#ifdef GET_INSTRINFO_ENUM` and `#ifdef GET_INSTRINFO_MC_DESC`.
  - Enum range ends at `AArch64_INSTRUCTION_LIST_END = 6343` in this chunk.
  - Includes pseudo/IR opcodes (`AArch64_PHI`, many `AArch64_G_*`) plus architectural opcodes (scalar, SIMD/NEON, SVE/SME, atomics, crypto, PAC/BTI, MTE, etc.).
  - Uses `MCOI_*` metadata fields: `MCOI_OPERAND_REGISTER`, `MCOI_OPERAND_IMMEDIATE`, `MCOI_OPERAND_PCREL`, `MCOI_TIED_TO(n)`, `MCOI_EARLY_CLOBBER`.
  - Uses many register-class IDs (`AArch64_GPR64RegClassID`, `AArch64_ZPRRegClassID`, `AArch64_PPRRegClassID`, `AArch64_FPR*RegClassID`, etc.).
  - Contains `#define nullptr 0` for C compatibility in generated output.

- **Dependencies visible in chunk:**
  - `MCOperandInfo` type and `MCOI_*` constants/macros.
  - AArch64 register class ID constants generated elsewhere.
  - Downstream descriptor tables (not yet visible in this chunk) must index consistently with this enum.

- **Integration role:**
  - Central opcode ID contract for decoder/printer/aliasing tables in AArch64 backend.
  - `OperandInfo*` arrays are shared building blocks referenced by instruction descriptor entries (likely in later chunk) to define operand semantics.

- **Risks / maintenance concerns:**
  - Generated file; manual edits are unsafe and will be overwritten.
  - Enum ordering is ABI-like for internal table indexing; regeneration/version drift can break cross-table alignment if mixed artifacts are used.
  - Presence of `anonymous_*` opcodes indicates unnamed generated records; harder to reason about in debugging.
  - This chunk ends mid-`OperandInfo326`; analysis of complete descriptor coverage requires chunk 2.

- **Study notes:**
  - Read this with naming conventions in mind: suffixes encode operand shape (`_ZZZ`, `_ZPmZ`, `_P...`), element width (`_B/_H/_S/_D/_Q`), and addressing forms (`_IMM`, `_SXTW`, `_UXTW`, `_SCALED`).
  - For behavior questions, pair enum entries here with the matching `MCInstrDesc` records in the remainder of the file and with TableGen source `.td` definitions.

### Chunk 2: `chunk-e17026c421e8-00002-of-00002`

### `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenInstrInfo.inc` (chunk `e17026c421e8-00002-of-00002`)

**Purpose**
- This chunk is generated instruction-metadata data for AArch64 (TableGen-style `.inc`), not handwritten logic.
- It defines many `static const MCOperandInfo OperandInfoNNN[]` records and a large `static const MCInstrDesc AArch64Insts[]` table.
- The table maps instruction descriptors to operand schemas (`{ operand_count, OperandInfoX }`) for downstream decode/disasm/MC consumers.

**Important symbols / configuration**
- `MCOperandInfo` entries encode operand kind and constraints:
- Register classes (`AArch64_GPR32RegClassID`, `AArch64_GPR64spRegClassID`, `AArch64_FPR*`, `AArch64_ZPR*`, `AArch64_PPR*`, `AArch64_MPR*`, `AArch64_QQ/QQQ/QQQQ`, etc.).
- Flags/macros: `MCOI_TIED_TO(n)`, `MCOI_EARLY_CLOBBER`, `MCOI_OPERAND_REGISTER`, `MCOI_OPERAND_PCREL`, `MCOI_OPERAND_UNKNOWN`.
- This chunk heavily covers advanced AArch64 operand families (SVE/SME-like predicate/vector/matrix classes) plus scalar GPR/FPR forms.
- Ends at `#endif // GET_INSTRINFO_MC_DESC`, indicating this is the MC descriptor-generation block terminus.

**Dependencies**
- Depends on LLVM/MC-style types/macros (`MCOperandInfo`, `MCInstrDesc`, `MCOI_*`), plus generated AArch64 register-class IDs.
- Depends on instruction enum/index ordering established elsewhere in the same generated unit (or companion generated headers).

**Integration role**
- Central lookup data: instruction ID/index -> operand count + operand schema.
- Enables consistent operand interpretation across assembler/disassembler paths in Capstone’s AArch64 backend integration.
- Constraint flags (`tied`, `early-clobber`, `pcrel`) feed semantic correctness for register aliasing/writeback and reloc-like operands.

**Risks**
- High brittleness to manual edits: index/order corruption in `AArch64Insts[]` or `OperandInfoNNN` references can silently mis-describe instructions.
- `MCOI_OPERAND_UNKNOWN` placeholders are frequent; misuse can degrade operand decoding fidelity.
- Because this is a chunked partial view, direct instruction-name-to-entry mapping is not visible here; verification requires surrounding generated context.

**Study notes**
- Treat this file as generated artifact; source-of-truth is the TableGen/TD instruction definitions, not this `.inc`.
- For debugging wrong operand decode, trace:
- failing instruction ID -> `AArch64Insts[id]` entry -> referenced `OperandInfoNNN` -> reg classes/flags.
- Repeated operand patterns indicate template-expanded instruction families (same schema reused for many opcodes).
