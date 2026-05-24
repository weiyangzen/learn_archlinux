# Research: sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc/chunk-86cecd3b6401-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc/chunk-86cecd3b6401-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc/chunk-86cecd3b6401-00003-of-00004_research.md` |
| 4 | 786432-924174 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc/chunk-86cecd3b6401-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-86cecd3b6401-00001-of-00004`

## `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc` (chunk 1/4)

### Purpose
Auto-generated AArch64 assembly-writer data for Capstone/LLVM MC disassembly. This chunk defines core lookup tables used by `getMnemonic(MCInst *MI, SStream *O, unsigned int opcode)` to map opcodes to printable mnemonics and operand-printing metadata.

### Important symbols / configuration
- `getMnemonic(...)`: central generated entry point for mnemonic emission.
- `AsmStrs[]` (under `#ifndef CAPSTONE_DIET`): packed NUL-terminated mnemonic string table (AArch64 base + SVE/SME/crypto/system/pseudo/debug entries).
- `OpInfo0[]`, `OpInfo1[]`: large opcode-indexed metadata tables (many `0U` entries for non-printing/pseudo cases; non-zero entries for real formatting paths).
- GCC handling:
  - `#pragma GCC diagnostic ignored "-Woverlength-strings"` for giant generated string literals.
- Build switch:
  - `CAPSTONE_DIET` strips mnemonic string payload to reduce size.

### Dependencies
- `MCInst`, `SStream` types from Capstone/LLVM MC layer.
- Opcode enum ordering must match the producer of these arrays (TableGen-generated AArch64 instruction definitions).
- Companion generated helpers (in other generated fragments) likely decode `OpInfo*` bitfields and print operands.

### Integration role
This file is on the hot path of AArch64 disassembly text output. Decoder chooses opcode; this writer maps opcode -> mnemonic/format info -> final assembly string in `SStream`. It bridges binary decode results to user-visible disassembly.

### Risks / maintenance concerns
- **Do not edit manually**: generated artifact; local edits will be overwritten.
- **Tight coupling risk**: if opcode enum order or related generated tables drift, output corruption/misaligned mnemonics can occur.
- **Size/perf tradeoff**: very large static tables improve lookup speed but increase binary/data footprint.
- **Chunk is partial**: `OpInfo1[]` is truncated here, so full bitfield semantics and all opcode mappings are not visible in this slice alone.

### Study notes
- To understand behavior, inspect TableGen sources and the consumer code that interprets `OpInfo0/1` bit patterns (not visible in this chunk).
- The presence of many pseudo/debug strings (`DBG_*`, `PATCHABLE_*`, `LIFETIME_*`) indicates this writer handles both architectural instructions and compiler-internal pseudo opcodes for textual emission paths.

### Chunk 2: `chunk-86cecd3b6401-00002-of-00004`

### CHUNK: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc` (bytes 262144–524288)

**Purpose**
- Auto-generated AArch64 asm-writer logic (TableGen output) for Capstone/Wine.
- Maps `MCInst` opcodes to mnemonic text + operand formatting rules, with heavy SVE/SME coverage.

**Important symbols/configuration**
- `OpInfo0[]` / `OpInfo1[]`: per-opcode packed metadata.
  - Low bits carry mnemonic index/offset.
  - Higher bits encode formatting “fragments” used by switch dispatch.
- `getMnemonic(MI, O, opcode)`:
  - Builds `Bits` from `OpInfo0/1`.
  - Under `#ifndef CAPSTONE_DIET`, appends mnemonic from `AsmStrs`.
- `printInstruction(MI, O)`:
  - Decodes packed `Bits` into multiple fragment switches (`Fragment 0..7`) and prints operands/suffixes.
  - Uses many helper printers (`printSVERegOp`, `printVRegOperand`, `printPrefetchOp`, `printRegWithShiftExtend`, etc.).
- `PRINT_ALIAS_INSTR` section:
  - `printAliasInstr(...)` plus large `OpToPatterns[]` and `Patterns[]` tables for alias matching/printing.

**Dependencies**
- Capstone core types/helpers: `MCInst`, `MCOperand`, `SStream`.
- AArch64 printer helpers and operand metadata functions (e.g., vector arrangement tagging, FP imm tagging, memory access flags).
- Opcode enum/constants (`AArch64_*`) and register-class predicates.

**Integration role**
- Central “stringification” layer from decoded instruction objects to assembly syntax.
- Also annotates operand forms (vector arrangements, immediates, mem operands) that downstream consumers rely on.
- Alias path provides canonical/friendly assembly forms beyond raw base mnemonics.

**Risks / maintenance concerns**
- Generated file: manual edits are fragile and likely overwritten.
- Tight coupling to opcode numbering/order and table indices (`OpInfo*`, `OpToPatterns`, `Patterns`); upstream drift can silently misformat output.
- Stateful flags (`set_mem_access`, `set_sme_index`) rely on correct paired toggling across fragmented control flow.
- Many entries are `0U` or special placeholders; behavior depends on surrounding generation/runtime guards.
- Chunk ends mid-table, so full alias/pattern completeness cannot be validated from this slice alone.

**Study notes**
- Best way to understand behavior: trace one opcode end-to-end:
  1. `OpInfo0/1` entry → packed `Bits`
  2. fragment cases hit in `printInstruction`
  3. helper printer calls
  4. optional alias rewrite in `printAliasInstr`.
- Focus first on repeated SVE/SME templates (typed vector lists, `/m`/`/z` predicate forms, pre/post-indexed memory forms).
- Compare with neighboring chunks to recover full table boundaries and complete alias pattern semantics.

### Chunk 3: `chunk-86cecd3b6401-00003-of-00004`

## CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64GenAsmWriter.inc` (chunk-86cecd3b6401-00003-of-00004)

### Purpose
- This chunk is generated lookup data for AArch64 asm writing/alias selection, not handwritten logic.
- It maps many concrete opcodes (mostly `LD*/ST*`, arithmetic/logical aliases, SVE/SME forms) to compact metadata used to print canonical mnemonics and aliases.

### Important symbols/configuration
- Dense per-instruction table entries like `{..., ..., ..., ...}` keyed by comments such as `// AArch64_LD4H_IMM - 378`.
- `static const AliasPatternCond Conds[]` is the main condition program for alias matching.
- Condition kinds visible here:
  - `AliasPatternCond_K_Reg`, `K_RegClass`, `K_Imm`, `K_Ignore`, `K_TiedReg`, `K_Custom`
  - Feature gates: `K_Feature`, `K_OrFeature`, `K_EndOrFeatures`
- Heavy use of register-class IDs (`AArch64_GPR*RegClassID`, `FPR*`, `ZPR*`, `PPR*`, `MPR*`, etc.).
- Feature flags appearing in this chunk include `FeatureSVE`, `FeatureStreamingSVE`, `FeatureSVE2`, `FeatureSME`, `FeatureNEON`, `FeatureLSE`, `FeaturePAuth`, `FeatureMTE`, `FeatureRCPC_IMMO`, `FeatureRAS`, `FeatureSPE`, `FeatureBranchTargetId`, `HasV8_0rOps`.

### Dependencies
- Depends on generated/declared AArch64 enum space:
  - opcode numbering consistency (`AArch64_* - <index>`)
  - register constants (`AArch64_WZR`, `XZR`, `LR`)
  - register-class and feature enum IDs.
- Depends on asm-writer runtime that interprets `AliasPatternCond` and `K_Custom` predicate IDs.

### Integration role
- Acts as the data backbone for instruction pretty-printing and alias canonicalization in Capstone’s AArch64 path.
- Encodes ISA-variant legality directly in alias selection (feature checks), preventing invalid aliases on unsupported targets.
- Covers a broad mix of alias families in this chunk: load/store addressing shortcuts, vector list post-index forms, SVE/SME predicate/vector forms, atomic LSE aliases, PAUTH/MTE/system-hint aliases.

### Risks
- Extremely index-coupled data: table order, condition offsets, and opcode IDs must stay synchronized; any generator drift can silently misprint mnemonics.
- `K_Custom` IDs are opaque in this file; correctness depends on matching external custom-check implementation.
- Manual edits are high-risk and likely overwritten by regeneration.
- Chunk is partial (ends mid-sequence), so alias coverage/termination behavior must be validated with adjacent chunks.

### Study notes
- Read this file as generated bytecode-like data, not business logic.
- For behavior tracing, follow one opcode comment index into `Conds[]` and resolve:
  - register-class checks
  - immediate constraints (`K_Imm`)
  - tied operands (`K_TiedReg`)
  - feature gating (`K_Feature` / `K_OrFeature` blocks).
- Prioritize cross-checking with the generator/TableGen source when debugging alias bugs; this `.inc` is best for confirming emitted final tables.

### Chunk 4: `chunk-86cecd3b6401-00004-of-00004`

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
