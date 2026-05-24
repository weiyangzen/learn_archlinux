# Research: sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnOp.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnOp.inc`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnOp.inc/chunk-3f7463ece4aa-00001-of-00002_research.md` |
| 2 | 262144-465981 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnOp.inc/chunk-3f7463ece4aa-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3f7463ece4aa-00001-of-00002`

## `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnOp.inc` (CHUNK 1/2)

### Purpose
Auto-generated AArch64 mapping data for Capstone: each entry maps an internal opcode form (e.g. `AArch64_ADDXri`) to a public instruction ID (`AArch64_INS_ADD`) plus operand access metadata (`CS_AC_READ`, `CS_AC_WRITE`).

### Important symbols / configuration
- `AArch64_*` opcode-form symbols in comments identify exact encodings/variants.
- `AArch64_INS_*` is the normalized instruction enum exposed by Capstone.
- Access array values encode per-operand access semantics (read/write/read|write/none).
- Many entries are `{ 0, { 0 } }`, implying no explicit operand-access annotation for that variant.

### Dependencies
- Capstone core enums/macros: `AArch64_INS_*`, `CS_AC_READ`, `CS_AC_WRITE`.
- Upstream instruction-form namespace appears LLVM/TableGen-derived (naming style like `...rr`, `...ri`, `ZPmZ`, `POST`, `pre`, etc.).
- Generator pipeline (not shown in chunk) is critical; file header marks this as generated data.

### Integration role
Used by AArch64 disassembly/detail paths to:
- normalize many encoding-specific opcodes into one mnemonic/ID,
- populate operand access details for clients doing dataflow/reverse-engineering.

### Risks observed in this chunk
- Heavy reliance on generated static data: any generator bug propagates broadly.
- Sparse access annotations for many SVE/SME forms (`{0}`) may reduce detail fidelity.
- Alias-heavy mappings (`ORR`/`ORN`/`MOV`, `EOR`/`EON`) can be semantically surprising if consumers expect strict mnemonic identity.
- A few suspicious literals/comments worth verification in full source:
  - `AArch64_AUTDZB | CS_AC_READ` appears malformed in comment text.
  - `AArch64_DSB, AArch64_INS_DFB: dfb` looks like potential enum/comment mismatch.
  - `AArch64_LDRDroW` has `00,` (double zero token) unlike surrounding entries.
- Chunk ends mid-entry (`AArch64_SCVTFUWDri...`), so full-table consistency cannot be assessed here.

### Study notes
- Naming conventions encode operand/layout class:
  - scalar forms: `Wr/Xr`, `ri/rr`, `post/pre`.
  - SIMD forms: `v16i8`, `v2f64`, etc.
  - SVE/SME forms: `ZPmZ`, `PPz`, `MXIP`, `ZA`, etc.
- Load/store families (`LD1*`, `LD2*`, `LD3*`, `LD4*`, atomic `LD*`) dominate this segment; good target for validating access-flag quality in downstream analyses.

### Chunk 2: `chunk-3f7463ece4aa-00002-of-00002`

## Chunk Notes: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnOp.inc` (bytes 262144–465981)

### Purpose
This chunk is a large operand-access mapping table for AArch64 instructions (mostly `S*` through `Z*`).  
Each row ties:
- a concrete decoder opcode variant (`AArch64_*`)
- to a normalized instruction id (`AArch64_INS_*`)
- plus per-operand access flags (`CS_AC_READ`, `CS_AC_WRITE`, combinations, or `0`).

It is metadata, not instruction semantics implementation.

### Important symbols / configuration
- `AArch64_<variant>`: very specific encodings/forms (`_POST`, `_pre`, `_ZPmZ_*`, `_indexed`, `_shift`, etc.).
- `AArch64_INS_<mnemonic>`: canonical Capstone instruction id surfaced to API users.
- `CS_AC_READ`, `CS_AC_WRITE`: operand access bits.
- `0` entries in access arrays: access info absent/unspecified for that operand form in this table.
- Common patterns:
  - Accumulate ops use `CS_AC_WRITE | CS_AC_READ` on destination.
  - Shift/indexed forms often mark extra immediate/index operand as `CS_AC_READ`.
  - Many SVE/SME forms (`Z*`, `P*`, `M*`) are present.

### Dependencies
- Depends on Capstone’s AArch64 opcode/id enums and operand-access flag definitions.
- Included/consumed by AArch64 mapping logic in Capstone (generated `.inc` data table usage).
- Upstream source is likely auto-generated from instruction definitions (not hand-authored line-by-line).

### Integration role
This table powers operand-access reporting in disassembly output.  
Downstream tools (dataflow analysis, emulation helpers, vulnerability tooling) rely on these flags to determine read/write behavior per operand.

### Risks / gaps seen in this chunk
- Many entries have `{ 0 }` access metadata, especially for newer SVE/SME and some crypto/system instructions, which can under-report dependencies.
- Alias/canonical remaps are non-obvious (examples in chunk: some `SUB*` forms mapping to `ADD/ADDS/CMP`, some typed stores mapping to broader `STR` ids); consumers must treat `AArch64_INS_*` as normalized mnemonics, not raw opcode names.
- Memory and writeback forms are subtle; wrong flags here can break register liveness and memory-side-effect analysis.
- Presence of anonymous opcode names (`AArch64_anonymous_*`) indicates generated/internal opcode naming that may be harder to audit manually.

### Study notes
- Read this file as a lookup matrix, not logic flow.
- Focus review on:
  1. Instructions with writeback/post-index variants (`ST*`, `STR*`, `STP/STNP`, exclusive stores).
  2. Saturating/narrowing/widening vector families (`SQ*`, `UQ*`, `SH*`, `XTN/UQXTN/SQXTN`).
  3. SVE/SME predicate/vector forms where access is often zeroed.
- Cross-check with Capstone tests for operand access coverage; missing flags here usually surface as API metadata regressions, not decode failures.
