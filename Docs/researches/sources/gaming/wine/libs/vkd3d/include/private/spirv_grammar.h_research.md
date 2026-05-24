# Research: sources/gaming/wine/libs/vkd3d/include/private/spirv_grammar.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/vkd3d/include/private/spirv_grammar.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/include/private/spirv_grammar.h/chunk-1460b3a6145f-00001-of-00002_research.md` |
| 2 | 262144-367082 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/include/private/spirv_grammar.h/chunk-1460b3a6145f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1460b3a6145f-00001-of-00002`

## `sources/gaming/wine/libs/vkd3d/include/private/spirv_grammar.h` (chunk 1/2)

### Purpose
- Auto-generated SPIR-V grammar metadata (version `1.6.4`) used to describe operand kinds and opcode signatures for a parser.
- Encodes spec data, not parser logic: names, numeric values, operand categories, and instruction operand layouts.

### Important symbols / configuration
- `enum spirv_parser_operand_category`: high-level operand classes (`BIT_ENUM`, `VALUE_ENUM`, `ID`, `LITERAL`, `COMPOSITE`).
- `enum spirv_parser_operand_type`: exhaustive operand type IDs (core + many vendor/extension types).
- `spirv_parser_operand_type_info[]`: per operand type:
  - `name`
  - `category`
  - `enumerant_count`
  - `enumerants[]` with `value`, `name`, and optional parameter operand types.
- `spirv_parser_opcode_info[]`: per opcode:
  - opcode word (`op`)
  - mnemonic (`name`)
  - ordered operand schema via `spirv_parser_instruction_operand { type, quantifier }`.
- Quantifier semantics visible in data:
  - `?` optional operand
  - `*` repeated tail operands

### Dependencies
- Uses fixed-width and size types (`uint16_t`, `uint32_t`, `size_t`), so it depends on standard integer/size type headers included elsewhere.
- Depends on parser-side code that interprets these tables; this file itself provides declarative grammar data only.
- Source-of-truth dependency is Khronos machine-readable SPIR-V grammar; header warns local edits may diverge from standard.

### Integration role
- Acts as the lookup backbone for SPIR-V decoding/validation paths in vkd3d:
  - map raw numeric enums/opcodes to semantic names
  - know expected operand types/order/count
  - handle extension/vendor instructions through the same generic mechanism.
- Enables parser behavior changes via regenerated data rather than hand-written opcode switch logic.

### Risks
- Manual modification risk: file explicitly warns edits can desynchronize from Khronos spec.
- Version skew risk: parser behavior can lag/new opcodes may be absent until regeneration.
- Large static tables increase binary/data size and make manual review difficult.
- Extension-heavy surface (KHR/NV/AMD/INTEL/QCOM/AMDX) raises compatibility/testing burden.
- This is a partial chunk; opcode table is cut mid-entry, so full opcode coverage cannot be concluded from chunk 1 alone.

### Study notes
- Next step is to inspect chunk 2 for completion of `spirv_parser_opcode_info[]`.
- Then trace consumers of `spirv_parser_operand_type_info` and `spirv_parser_opcode_info` to see:
  - how unknown opcodes/enumerants are handled
  - whether capability/extension gating is enforced at parse or later validation stages
  - error-reporting paths when quantifier-based operand counts mismatch.

### Chunk 2: `chunk-1460b3a6145f-00002-of-00002`

## `sources/gaming/wine/libs/vkd3d/include/private/spirv_grammar.h` (chunk `262144-367082`, partial)

**Purpose**
- This chunk is a large slice of the SPIR-V instruction grammar table: opcode value, mnemonic string, operand count, and per-operand type descriptors.
- It primarily covers extension/vendor opcodes (mostly `INTEL`, plus `KHR`, `EXT`, `NV`) rather than core baseline SPIR-V ops.

**Important symbols / configuration visible in chunk**
- Instruction entry shape: `{ opcode_hex, "OpName", operand_count, (struct spirv_parser_instruction_operand[]){...} }`.
- Operand descriptor type: `SPIRV_PARSER_OPERAND_TYPE_*` enums (e.g., `ID_RESULT_TYPE`, `ID_RESULT`, `ID_REF`, `LITERAL_INTEGER`, `ID_SCOPE`, `ID_MEMORY_SEMANTICS`).
- Cardinality modifiers in operand descriptors:
- `'*'` = variadic/repeated operand list (e.g., `OpFunctionPointerCallINTEL`, continued composite ops).
- `'?'` = optional trailing operand(s) (e.g., memory access / flags fields).
- Major opcode families in this range:
- Ray query (`OpRayQuery*KHR`, `OpRayQuery*NV`)
- Subgroup + block/matrix ops (`OpSubgroup*INTEL`, `OpSubgroupMatrixMultiplyAccumulateINTEL`)
- AVC/VME video motion-estimation pipeline (`OpSubgroupAvc*INTEL`, `OpTypeAvc*INTEL`)
- Arbitrary/fixed-precision math (`OpArbitraryFloat*INTEL`, `OpFixed*INTEL`)
- Atomics/barriers (`OpAtomicF*EXT`, `OpControlBarrier*INTEL`)
- Group reductions/logic (`OpGroup*KHR`)
- Misc Intel features (task sequence, BF16 convert, TF32 rounding, masked gather/scatter)

**Dependencies**
- Depends on parser-side enums/struct definitions for operand kinds and quantifiers.
- Semantically depends on external SPIR-V extension specs (KHR/EXT/NV/INTEL) for correctness of operand meaning and validity rules.
- Downstream parser/validator code must interpret this table consistently for decode + validation.

**Integration role**
- Acts as declarative grammar input for SPIR-V binary parsing in vkd3d/Wine.
- Enables opcode dispatch and structural validation (expected operand kinds/counts) before translation/lowering.
- Extension-heavy coverage here is critical for accepting shaders generated with vendor capabilities even if later stages partially support them.

**Risks**
- Spec drift risk: extension op definitions can evolve; stale tables can mis-parse modern binaries.
- High maintenance surface: long repetitive sections (especially `OpSubgroupAvc*INTEL` and `OpArbitraryFloat*INTEL`) are error-prone for copy/paste mistakes.
- Variadic/optional operand handling is fragile if parser logic mismatches `'*'` / `'?'` semantics.
- Parse support does not imply execution support; accepted ops may still fail or degrade later in translation/backend paths.

**Study notes**
- The chunk is a “tail/extensions block” of the grammar table, not algorithmic code.
- Operand pattern is usually:
- Producing ops: `ResultType`, `Result`, then inputs.
- Side-effect ops: only refs/scopes/semantics, no result IDs.
- Good verification targets when auditing:
- Opcode uniqueness and ordering.
- Operand count vs descriptor array length.
- Correct use of scope/semantics operand types for atomic/barrier ops.
- Correct variadic/optional markers on continued/composite/task ops.
