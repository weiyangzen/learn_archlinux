## `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenDisassemblerTables.inc` (chunk `chunk-f79e3356c1b3-00004-of-00007`)

- **Purpose**
  - This chunk is a generated AArch64 decode decision tree for Capstone’s disassembler (as vendored in Wine).
  - It maps bitfield tests to concrete opcode IDs for mostly SIMD/FP (NEON), plus crypto/matrix-extension instructions.

- **Important symbols/configuration**
  - `MCD_OPC_ExtractField`: pulls instruction bit slices (e.g., `Inst{21-16}`, `Inst{15-10}`).
  - `MCD_OPC_FilterValue`: branch on extracted value; builds trie-style decode paths.
  - `MCD_OPC_CheckField`: exact bit checks used to disambiguate close encodings.
  - `MCD_OPC_CheckPredicate`: feature/validity guards (predicate IDs like `21..34`), gating decode legality.
  - `MCD_OPC_Decode`: terminal mapping to opcode (e.g., `ADDv16i8`, `FRINT*`, `SQDMULL*`, `SDOT/UDOT/USDOT`, `AES*`, `SM3*`, `SM4ENCKEY`, `BFDOT`, `BFMMLA`, `BFCVTN`).
  - Frequent fallback target `106522` acts as a common “no match/fail” continuation.

- **Dependencies**
  - Relies on generated opcode/predicate numbering consistency with neighboring generated tables and decoder runtime.
  - Depends on ISA-feature predicates for optional extensions (crypto, dot-product, BF16/matrix-related ops).

- **Integration role**
  - Sits in the hot decode path: runtime walks these table ops to turn instruction bits into Capstone instruction IDs.
  - Bridges generic decoder machinery with AArch64-specific ISA coverage and feature gating.

- **Risks**
  - Hand-edit risk is high: IDs/offsets are opaque and tightly coupled to generator output.
  - Predicate mismatch can silently misdecode extension instructions as valid/invalid.
  - Dense overlap of similar encodings (lane/gpr forms, narrowing/widening, saturating variants) increases regression risk if generation inputs drift.

- **Study notes**
  - Read it as a state machine: `ExtractField -> FilterValue -> (CheckPredicate/CheckField) -> Decode`.
  - Group by lane width to reduce complexity: `v8i8/v16i8`, `v4i16/v8i16`, `v2i32/v4i32`, plus `f16/f32/f64`.
  - Track repeated opcode families (`CM*`, `FRINT*`, `FCVT*`, `S/U*ADD*`, `S/U*SUB*`, `S/UQ*`, `SQRDML*`, `DOT`) to understand how one encoding template expands across element sizes.

