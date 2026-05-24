## CHUNK: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenDisassemblerTables.inc` (bytes 262144–524288)

- **Purpose**: This chunk is a generated decode decision table for AArch64 in Capstone (via Wine’s vendored tree). It encodes a bytecode-like decision DAG that maps instruction bit patterns to concrete opcode IDs and decode handlers.

- **Important symbols/configuration**:
  - `MCD_OPC_ExtractField <bit>, <width>`: pulls instruction bitfields (for example `Inst{23-22}`, `Inst{20-16}`).
  - `MCD_OPC_FilterValue <value>, ...`: branch/switch node selecting decode path; comments show jump targets.
  - `MCD_OPC_CheckPredicate <pred-id>, ...`: validates feature/encoding predicates (likely ISA-extension guards + structural constraints).
  - `MCD_OPC_CheckField <bit>, <width>, <expected>, ...`: hard field equality checks.
  - `MCD_OPC_Decode <opcode-id>, ...`: terminal decode action.
  - Frequent “skip to `106522`” appears to be a common fail/continue target for non-matching paths.

- **Instruction families visible in this chunk**:
  - SVE/SME predicate loops and counters: `WHILE*`, `CNTP`, `INCP/DECP`, `SQINCP/UQINCP`, `SQDECP/UQDECP`.
  - Saturating/immediate vector arithmetic: `SQADD/UQADD/SQSUB/UQSUB`, `SMAX/UMIN`, `DUP/FDUP`.
  - Widen/narrow and pairwise ops: `SQXTN/UQXTN`, `SADDWB/USUBWT`, `SADDL/UADDL/SSUBL/USUBL`.
  - Dot/matrix/polynomial/multiply families: `SDOT/UDOT/USDOT`, `PMULL`, `SMMLA/UMMLA/FMMLA/BFMMLA`.
  - Crypto-related ops: `AESE/AESD/AESMC/AESIMC`, `SM4E/SM4EKEY`.
  - Floating SVE predicated forms: `FADD/FSUB/FMUL/FDIV`, `FCMLA/FCADD`, `FRINT*`, `FRECPE/FRSQRTE`, compare predicates (`FCM*`), conversions (`FCVT*`, `SCVTF/UCVTF`).

- **Dependencies**:
  - Tightly coupled to Capstone’s MC-style decoder runtime that interprets `MCD_OPC_*`.
  - Coupled to generated opcode enums, operand decoders, and predicate tables referenced by numeric IDs.
  - Depends on AArch64 extension predicate definitions existing in companion generated sources.

- **Integration role**:
  - Core dispatch table used during disassembly of raw 32-bit AArch64 instructions to select mnemonic + operand decode path.
  - This section specifically covers a dense region of SVE/SME, crypto, and floating-vector encodings.

- **Risks / maintenance concerns**:
  - Auto-generated numeric IDs and jump offsets are brittle for manual edits.
  - Predicate-index drift can silently misdecode if generator/runtime tables get out of sync.
  - High alias density (same top-level fields, many predicate gates) increases regression risk when adding new encodings.
  - Chunk is partial (starts/ends mid-table), so local reasoning must be validated against surrounding blocks.

- **Study notes**:
  - Read as a trie: top-level `ExtractField` on major opcode bits, then narrower filters/predicates.
  - Suffixes (`_B/_H/_S/_D`, `_ZZZ`, `_ZPmZ`, `_PPz...`) encode lane width and operand form systematically.
  - For debugging a bad decode, trace `ExtractField`/`FilterValue` path first, then verify failing `CheckPredicate`/`CheckField` guard.
