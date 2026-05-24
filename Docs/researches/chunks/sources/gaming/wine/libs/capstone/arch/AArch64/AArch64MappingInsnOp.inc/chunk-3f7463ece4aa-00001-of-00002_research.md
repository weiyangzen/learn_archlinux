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

