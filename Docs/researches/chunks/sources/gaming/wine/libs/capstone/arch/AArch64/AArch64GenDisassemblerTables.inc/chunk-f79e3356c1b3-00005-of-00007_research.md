### `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenDisassemblerTables.inc` (chunk `00005/00007`)

**Purpose**
- This chunk is part of a generated AArch64 disassembler decision table.
- It encodes a bytecode-like decode trie: extract bits from the 32-bit instruction, filter/check constraints, then emit a decoded opcode.

**Important symbols / configuration seen**
- Core table ops:
  - `MCD_OPC_ExtractField` (bit slicing, e.g., `Inst{31-29}`, `Inst{15-12}`, `Inst{21}`).
  - `MCD_OPC_FilterValue` (branch in decode trie, `Skip to: ...`).
  - `MCD_OPC_CheckField` (exact/partial bit constraint).
  - `MCD_OPC_CheckPredicate` (feature/validity guard via predicate IDs).
  - `MCD_OPC_Decode` (final opcode selection).
  - `MCD_OPC_SoftFail` and `MCD_OPC_TryDecode` (recoverable/conditional decode paths).
- The frequent `Skip to: 106522` appears to be a common fallback/failure continuation node.
- This region mixes many instruction families:
  - NEON/FP vector ops (`FMIN*`, `FCMGT*`, `FRINT*`, `FCVT*`, `FRECPE`, `FRSQRTE`, etc.).
  - Vector shift/narrow/widen/saturating ops (`SHRN`, `SSHLL`, `SQSHRN`, `SQRSHRUN`, `UQSHRN`, etc.).
  - Indexed/lane SIMD multiply-accumulate/dot/BF16 ops (`FMLA*indexed`, `SQRDMLAH*`, `SDOT*`, `UDOT*`, `BF16DOT*`).
  - Branch/system/control (`B/BL/Bcc`, `SVC/HVC/SMC/BRK/HLT`, `DSB/DMB/ISB`, `SYS/SYSL`, `RET/ERET`).
  - Pointer-authentication and related (`PAC*`, `AUT*`, `XPAC*`, `RETAA/RETAB`, `BRAA/BLRAA`, etc.).
  - Atomic/memory-ordering load/store forms for byte/half/word and acquire/release variants (`LDADD*`, `LDCLR*`, `LDEOR*`, `LDSET*`, `SWP*`, `LDAPUR*`, `STLUR*`, etc.).
  - Memory tagging / granule ops (`STG*`, `STZG*`, `ST2G*`, `LDG`, `LDGM`, `STGM`).

**Dependencies**
- Consumed by the AArch64 disassembler runtime that interprets these `MCD_OPC_*` opcodes.
- Depends on:
  - Predicate evaluators (`CheckPredicate` IDs) for ISA-extension gating and architectural legality.
  - Opcode metadata/enums used by `MCD_OPC_Decode` numeric IDs.
  - AArch64 instruction bitfield conventions (fixed bit positions throughout).

**Integration role**
- This table is a central decode asset in Capstone’s AArch64 backend (as vendored under Wine), bridging raw instruction words to named instruction opcodes before operand-specific decoding/printing layers.

**Risks / maintenance concerns**
- Generated table with absolute jump offsets is brittle to manual edits; direct editing is high-risk and likely overwritten.
- Predicate gating errors can silently misdecode extension instructions (PAC/MTE/BF16/system variants).
- Dense near-colliding encodings (especially SIMD lane/indexed and atomic families) increase regression risk if generator inputs/predicates drift.

**Study notes**
- Read this as a trie program, not hand-written logic: `ExtractField` → `Filter/Check` → `Decode`.
- For debugging a wrong mnemonic, trace the exact bit path and predicate checks to the final `Decode` line.
- Prioritize understanding predicate IDs and shared fallback node behavior (`106522`) for root-cause analysis.
