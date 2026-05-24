### `AArch64GenDisassemblerTables.inc` (chunk `f79e3356c1b3-00003-of-00007`, bytes `524288-786432`)

- **Purpose**
  - This chunk is a generated decode decision table for AArch64 in Capstone/LLVM MC style, not hand-written logic.
  - It encodes a large branch trie of bitfield tests that map instruction words to concrete opcodes.

- **Important symbols / configuration patterns**
  - `MCD_OPC_ExtractField`: pulls instruction bit slices (e.g., `Inst{25-22}`, `Inst{21}`, `Inst{15-10}`) into temporary decode state.
  - `MCD_OPC_FilterValue`: compares extracted values and branches to offsets (`Skip to: ...`), forming the decode tree.
  - `MCD_OPC_CheckPredicate`: validates additional legality constraints (feature/form predicates). Predicate IDs are numeric here (semantic meaning is outside this chunk).
  - `MCD_OPC_CheckField`: enforces fixed-bit constraints for specific forms.
  - `MCD_OPC_Decode`: terminal action selecting an opcode/form ID.
  - `MCD_OPC_SoftFail` (notably with mask `0x1f7c00`): decode succeeds but marks constrained/UNPREDICTABLE-style cases.
  - Frequent fallback target `106522` appears to be a common reject/fail exit.

- **Instruction families visible in this chunk**
  - SVE floating-point unary/convert ops (`FRINT*`, `FCVT*`, `FRECPX`, `FSQRT`, `SCVTF/UCVTF`, `FCVTZS/FCVTZU`).
  - SVE gather/scatter and prefetch families (`GLD*`, `GLDFF*`, `PRF*`, `LDNT1*`, `STNT1*`, `SST1*`) with addressing variants (`UXTW`, `SXTW`, scaled, immediate, real).
  - Structured AdvSIMD/SIMD memory ops (`LD1/2/3/4*`, `ST1/2/3/4*`, lane/post-indexed forms, replicate loads like `LD1R*`, `LD2R*`, etc.).
  - AArch64 atomic/exclusive sequences (`LDXR/STXR`, `LDAXR/STLXR`, `LDAR/STLR`, `CAS*`, `CASP*`) across byte/half/word/xword forms.
  - Scalar pair load/store forms (`LDP/STP`, `LDNP/STNP`, pre/post/indexed; `W/X/D/Q` variants).
  - AdvSIMD data ops mixed into same decode space (`TBL/TBX`, `TRN/ZIP/UZP`, `SQADD/SQSUB`, `SMAX/SMIN`, `REV*`, `UMOV/SMOV`, etc.).

- **Dependencies and integration role**
  - Depends on generated opcode/form indices and predicate definitions from upstream TableGen output.
  - Consumed by the generic MC decoder runtime in Capstone’s AArch64 backend; successful decode then relies on separate operand-decoding/printer tables.
  - This file is an integration junction between raw instruction bits and named opcode selection.

- **Risks / maintenance concerns**
  - Generated table offsets are brittle; manual edits can silently break branch targets.
  - Predicate mismatches can cause subtle mis-decodes (wrong mnemonic chosen among very similar encodings).
  - `SoftFail` paths are easy to regress when upgrading generator inputs, affecting architectural constraint handling.
  - Dense overlap of SVE/AdvSIMD/atomic encodings increases ambiguity risk if any `CheckField`/predicate gate is wrong.

- **Study notes**
  - Read it as a DFA/trie: `ExtractField -> FilterValue -> CheckPredicate/CheckField -> Decode`.
  - Track one opcode family end-to-end (e.g., `GLDFF1*` or `CAS*`) to understand how addressing/element-size variants are disambiguated.
  - Treat numeric IDs (`Decode`, predicate indices) as foreign keys into other generated metadata; this chunk alone does not define their meaning.
