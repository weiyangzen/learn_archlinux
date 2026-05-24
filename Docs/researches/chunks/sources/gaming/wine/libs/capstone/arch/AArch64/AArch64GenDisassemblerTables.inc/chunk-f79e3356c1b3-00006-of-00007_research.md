### CHUNK Notes — `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenDisassemblerTables.inc` (bytes `1310720-1572864`)

**Purpose**
- This chunk is generated AArch64 disassembler decision data plus decode glue.
- It maps instruction bitfields to opcodes via a table-driven state machine (`MCD_OPC_ExtractField` → `FilterValue`/`CheckField`/`CheckPredicate` → `Decode`/`Fail`).
- It also contains feature gating (`checkDecoderPredicate`) and large operand-decoding templates (`DecodeToMCInst` macro switch cases).

**Important symbols / configuration**
- `DecoderTable...` entries:
  - Dense decode paths for many instruction families, including LSE atomics (`LDADD*`, `SWP*`), LS64 (`ST64B`, `LD64B`), MOPS (`CPY*`, `SETGP*`, `MOPSSET*`), PAuth (`LDRAA*`, `LDRAB*`), FP/NEON scalar+vector ops, and load/store addressing variants.
  - `DecoderTableFallback32` includes system-register opcodes `MSR` and `MRS`.
- `checkDecoderPredicate(unsigned Idx, MCInst *MI)`:
  - Predicate indices `0..58` map to feature bits (SVE/SVE2, SME, NEON, LSE, MOPS, PAuth, SHA/AES/SM4/SHA3, FP16/BF16, etc.).
  - Central gatekeeper for ISA-extension legality during decode.
- `DecodeToMCInst(...)` macro:
  - Emits a very large `switch (Idx)` with operand extraction/validation patterns.
  - Uses helper decoders like `DecodeZPRRegisterClass`, `DecodePPRRegisterClass`, `DecodeMatrixTile`, `DecodeVecShift*Imm`, `DecodeSVELogicalImmInstruction`, etc.
  - Uses `Check(&S, ...)` with early `MCDisassembler_Fail` on invalid operands/encodings.

**Dependencies**
- Hard dependency on AArch64 feature-bit API: `AArch64_getFeatureBits(...)`.
- Hard dependency on MC layer types/APIs: `MCInst`, `MCOperand_CreateImm0`, `DecodeStatus`, `MCDisassembler_Fail`.
- Depends on many target-specific register/immediate decode helpers (Z/P register classes, matrix tile helpers, GPR/FPR classes, SVE immediate decoders).

**Integration role**
- This file is effectively a generated decode engine backend used by Capstone’s AArch64 disassembler path.
- Predicate checks and operand templates are the bridge between raw bit-pattern matches and fully-formed `MCInst` operands.
- The table offsets (`Skip to: ...`) indicate compressed control-flow graph structure for fast matching.

**Risks / maintenance concerns**
- High fragility if manually edited: table offsets and decode indices must stay synchronized with generated metadata.
- Feature-gate mismatches can silently mis-decode or reject valid instructions on certain CPUs/extensions.
- Repeated extract/decode patterns increase risk of index drift if generator or helper signatures change.
- Fallback behavior (`MCD_OPC_Fail`) makes ordering critical; wrong filter precedence can shadow valid decodes.

**Study notes**
- Read this as generated automaton, not handwritten logic: follow `ExtractField` + `FilterValue` branches first, then decode IDs.
- For debugging a wrong mnemonic, track:
  1. table branch path to the `MCD_OPC_Decode` opcode ID,
  2. predicate ID in `checkDecoderPredicate`,
  3. `DecodeToMCInst` case used for operand materialization.
- Most practical upstream fixes should happen in the instruction definitions / table generator, not in this `.inc` directly.
