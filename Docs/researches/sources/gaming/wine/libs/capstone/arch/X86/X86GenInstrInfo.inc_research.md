# Research: sources/gaming/wine/libs/capstone/arch/X86/X86GenInstrInfo.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/X86/X86GenInstrInfo.inc`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenInstrInfo.inc/chunk-095e390bafd3-00001-of-00002_research.md` |
| 2 | 262144-417269 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenInstrInfo.inc/chunk-095e390bafd3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-095e390bafd3-00001-of-00002`

## `sources/gaming/wine/libs/capstone/arch/X86/X86GenInstrInfo.inc` (chunk `095e390bafd3-00001-of-00002`)

- **Purpose**
  - Auto-generated TableGen include that defines the X86 instruction enum IDs when `GET_INSTRINFO_ENUM` is set.
  - This chunk is primarily the large `enum { ... }` mapping symbolic op names (e.g., `X86_ADD64rr`) to stable integer IDs.

- **Important symbols/config**
  - Macro gate: `#ifdef GET_INSTRINFO_ENUM` + `#undef GET_INSTRINFO_ENUM`.
  - Explicit numeric assignments start at `X86_AAA = 146`, indicating IDs are part of a larger global numbering scheme.
  - Naming encodes operand/encoding variants:
    - Operand forms: `rr`, `rm`, `mr`, `ri`, `mi`, `rri`, `rmi`, etc.
    - Width/ISA markers: `8/16/32/64`, `Y`, `Z128/Z256/Z`, AVX-512 mask forms (`k`, `kz`), plus `_REV`, `_alt`, `_Int`, `_NOREX`, `_NT`.

- **Dependencies**
  - Depends on LLVM TableGen generation pipeline (not hand-maintained source).
  - Consumed by code that includes this `.inc` with the appropriate macro defined.
  - Coupled to other generated X86 tables (descriptors/decoder metadata) that must agree on enum ordering.

- **Integration role**
  - Provides canonical instruction IDs used across decode/disassembly internals (lookup tables, instruction metadata, formatting/output layers).
  - Acts as the glue key between mnemonic-like names and table-driven runtime behavior.

- **Risks**
  - Manual edits are unsafe and will be overwritten.
  - Any enum reorder/regeneration mismatch can break table alignment in other generated arrays.
  - Numeric-ID assumptions in downstream code/tests are brittle across regeneration.
  - This is a partial chunk; descriptor sections are not visible here, so behavior cannot be inferred from enums alone.

- **Study notes**
  - Treat this file as generated data, not logic.
  - For understanding semantics, cross-reference matching descriptor tables and decoder tables in the other generated sections/chunk.
  - Use naming patterns to quickly classify instruction families and operand encodings before diving into decoder internals.

### Chunk 2: `chunk-095e390bafd3-00002-of-00002`

## `sources/gaming/wine/libs/capstone/arch/X86/X86GenInstrInfo.inc` (chunk `00002/00002`)

### Purpose
This chunk is the tail of an auto-generated X86 instruction enum table, assigning stable integer IDs to many vector/scalar instructions and ending with `X86_INSTRUCTION_LIST_END = 15285`. It is data-definition infrastructure, not algorithmic logic.

### Important symbols and configuration
- `X86_<MNEMONIC><variant> = <id>` entries map instruction forms to numeric enum IDs.
- `X86_INSTRUCTION_LIST_END` is a sentinel marking enum bounds.
- `#endif // GET_INSTRINFO_ENUM` indicates this block is emitted/compiled under a generation guard.
- Naming encodes operand/encoding variants:
  - Width/family markers like `Z128`, `Z256`, `Y`, scalar forms.
  - Operand forms like `rm`, `rr`, `rmb`, immediate variants (`ri`, `rmi`, `rri`), etc.
  - AVX-512 mask/zeroing markers like `k`, `kz`.

### Dependencies
- Depends on upstream instruction-definition generation (typically TableGen-style pipelines) that also produce matching decode/metadata tables.
- Downstream users (Capstone/Wine X86 decode/disasm paths) rely on these enum IDs being consistent with companion generated files.

### Integration role
This enum namespace is the canonical instruction-form index used to connect decoded opcodes to metadata/printers/feature handling. It is effectively a glue layer between binary decode tables and higher-level disassembly/reporting.

### Risks
- Manual edits are high-risk and likely overwritten by regeneration.
- Any mismatch between this enum ordering and companion generated tables can break decode correctness.
- Hardcoding numeric IDs externally is brittle because regenerated outputs may renumber/reorder.
- This is a partial view; semantic meaning for some suffix conventions may require adjacent generator sources.

### Study notes
- Read mnemonics by family blocks: e.g., `VPERM*`, `VPMOV*`, `VPSLL*`, `VPSRL*`, `VSQRT*`, then legacy/system ops near the end (`XADD`, `XCHG`, `XOR*`, `XSAVE*`).
- Treat each enum as an instruction *form* (mnemonic + operand/encoding variant), not just a mnemonic.
- For understanding behavior, pair this file with generated operand/encoding info tables and the originating instruction definitions, not with this enum list alone.
