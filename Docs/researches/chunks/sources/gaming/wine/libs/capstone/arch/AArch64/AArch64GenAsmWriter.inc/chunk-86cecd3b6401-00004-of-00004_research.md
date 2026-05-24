## Chunk Notes — `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc` (chunk `...00004-of-00004`)

### Purpose
This chunk is the tail of the generated AArch64 alias-printer logic used by Capstone/Wine to format decoded MC instructions into canonical alias assembly text. It includes:
- Large alias condition entries (`Conds`) for many `ST*`, `SUB*`, `UQ*`, `ZERO_M`, etc. forms.
- The `AsmStrings` string table mapping alias pattern hits to emitted mnemonics/templates.
- The runtime alias-selection and rendering path.
- Custom operand printer dispatch and custom predicate validation.

### Important Symbols / Configuration
- `Conds[]`: per-pattern operand constraints (`RegClass`, `Reg`, `Imm`, `Custom`, feature tags).
- `AsmStrings[]`: packed templates using `$` placeholders and `0xFF`-prefixed custom print method selectors.
- Alias resolution flow:
  - `OpToPatterns` lookup by opcode.
  - Iterate pattern range for that opcode.
  - Check `NumOperands`, then evaluate `Conds`.
  - On match, use `Patterns[patIdx].AsmStrOffset`.
- `printCustomAliasOperand(...)`: switch table for print methods (`printShifter`, `printArithExtend`, `printSVERegOp`, `printTypedVectorList`, `printMatrix*`, `printPrefetchOp`, `printSysCROperand`, etc.).
- `AArch64InstPrinterValidateMCOperand(...)`: predicate checks for SVE logical-immediate masks, condition-code validity, BTI/PSB encoding validity.

### Dependencies
- MC layer: `MCInst_*`, `MCOperand_*`.
- AArch64 helpers: `AArch64_AM_decodeLogicalImmediate`, SVE mask predicates.
- Register-class checks: `GETREGCLASS_CONTAIN(...)`.
- Alias output plumbing: `SStream_*`, `cs_strdup`, `cs_mem_free`.
- Feature constants: SVE/StreamingSVE/SME/NEON/MTE/PAuth/RCPC_IMMO tags (present in conditions).

### Integration Role
This code is in the final formatting stage of disassembly:
1. Decoder emits generic opcode + operands.
2. This printer tries to replace base forms with human-friendly aliases.
3. If no alias matches, caller falls back to normal mnemonic printing elsewhere.
4. Correctness here directly affects textual output stability for tools/tests relying on exact assembly strings.

### Risks / Edge Cases
- Feature checks are explicitly ignored in matching (`STI is disregarded`), so aliases gated by architectural features may still print if operands match.
- Pattern loop returns `NULL` immediately on first operand-count mismatch instead of skipping to next pattern; safe only if all patterns per opcode share operand count.
- High generated-table density increases regression risk when upstream ISA tables change (SVE/SME/MTE alias collisions).
- Placeholder-driven formatting (`0xFF` method bytes) is brittle if method indices and table generation drift.

### Study Notes
- For debugging wrong alias output, trace: `opcode -> OpToPatterns -> Patterns -> Conds -> AsmStrOffset -> AsmStrings`.
- This chunk is especially rich in SVE/SME memory/vector-list aliases (`ld/st1..4`, `stnt1*`, `zero {za...}`, `uqinc/uqdec*`).
- `printCustomAliasOperand` + predicate cases are the key semantic layer beyond simple operand substitution.
