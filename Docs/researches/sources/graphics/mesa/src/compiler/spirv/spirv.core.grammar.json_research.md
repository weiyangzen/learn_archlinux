# Research: sources/graphics/mesa/src/compiler/spirv/spirv.core.grammar.json

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/compiler/spirv/spirv.core.grammar.json`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/compiler/spirv/spirv.core.grammar.json/chunk-cd704b7c168d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/compiler/spirv/spirv.core.grammar.json/chunk-cd704b7c168d-00002-of-00003_research.md` |
| 3 | 524288-605922 | `Docs/researches/chunks/sources/graphics/mesa/src/compiler/spirv/spirv.core.grammar.json/chunk-cd704b7c168d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cd704b7c168d-00001-of-00003`

## `sources/graphics/mesa/src/compiler/spirv/spirv.core.grammar.json` (CHUNK 1/3)

- **Purpose**: Machine-readable SPIR-V instruction grammar used as a source-of-truth table for opcode metadata (names, numeric opcodes, operands, capabilities, extensions, version gating).
- **Key structure in this chunk**:
  - Header metadata: `magic_number: 0x07230203`, `major_version: 1`, `minor_version: 6`, `revision: 7`, Khronos copyright/license.
  - `instruction_printing_class`: category taxonomy (`Debug`, `Type-Declaration`, `Memory`, `Non-Uniform`, `Tensor`, `Graph`, `Reserved`, `@exclude`, etc.).
  - `instructions[]` entries define fields like `opname`, `opcode`, `class`, `operands`, plus optional `capabilities`, `extensions`, `version`, `lastVersion`, `aliases`, `provisional`.
  - Operand schema patterns are explicit (`IdResultType`, `IdResult`, `IdRef`, `Literal*`, pair kinds) with quantifiers (`?`, `*`) for optional/repeated operands.
- **Coverage visible in this chunk**:
  - Core SPIR-V ops from early opcodes (`OpNop`, `OpType*`, memory/control-flow/arithmetic/etc.) through many modern/extension/vendor ops.
  - Includes KHR/EXT/NV/AMD/INTEL/QCOM/ARM/AMDX domains, plus `version: "None"` extension-defined instructions and `provisional: true` items.
  - Includes compatibility/deprecation signals (`aliases`, `lastVersion`).
- **Dependencies and assumptions**:
  - Likely consumed by Mesa/SPIR-V codegen/decoder/validator table generators.
  - Depends on shared operand/enumerant vocab (`IdScope`, `IdMemorySemantics`, `Decoration`, etc.) that is typically defined in companion grammar files (not shown in this chunk).
- **Integration role**:
  - Central data file for keeping parser/validator/disassembler behavior aligned with SPIR-V spec revisions and extension ecosystems.
  - Enables feature gating by capability/extension/version instead of hardcoding rules per opcode.
- **Risks / maintenance concerns**:
  - Spec drift risk if locally edited; header explicitly warns modified files may diverge from Khronos normative registry.
  - `version: "None"` and provisional instructions require careful policy in tooling (accept/reject depending on enabled extension set).
  - Alias/deprecation handling (`aliases`, `lastVersion`) can cause subtle compatibility bugs if generators ignore those fields.
  - Chunk is partial and truncated mid-entry (`OpSu...`), so this is not a complete grammar view.
- **Study notes (next pass)**:
  - Inspect remaining chunks for completion and validate JSON continuity at truncation boundary.
  - Cross-check how Mesa ingests this file (generator scripts / parser tables) and whether all optional fields are honored.
  - Verify handling of `@exclude` class and `Reserved` class in downstream emit/print/validate paths.

### Chunk 2: `chunk-cd704b7c168d-00002-of-00003`

## `sources/graphics/mesa/src/compiler/spirv/spirv.core.grammar.json` (chunk `00002/00003`)

### Purpose
This chunk is a machine-readable SPIR-V grammar segment defining:
- Large opcode ranges (mostly vendor/extension-heavy instructions).
- Core metadata per instruction: `opname`, `opcode`, `class`, operands, required `capabilities`, optional `extensions`, `version`, aliases, and `provisional`.
- Start of `operand_kinds` tables (BitEnum/ValueEnum) used to type-check and decode instruction operands.

### Important symbols/configuration in this chunk
- INTEL AVC motion-estimation opcode families (`OpSubgroupAvc*INTEL`, ~5716–5816), covering MCE/IME/FME/BME/REF/SIC pipelines.
- INTEL/ALTERA custom memory/math/control ops, including:
  - `OpVariableLengthArrayINTEL`, `OpSaveMemoryINTEL`, `OpRestoreMemoryINTEL`.
  - Arbitrary precision float/fixed-point opcode families (`OpArbitraryFloat*`, `OpFixed*`) with ALTERA aliases to INTEL.
  - `OpLoopControlINTEL` and memory-aliasing declarations (`OpAlias*INTEL`).
- KHR ray query instruction block (`OpRayQueryGet*KHR`, ~6016+).
- Extension ops like `OpAtomicFAddEXT`, split barriers (`OpControlBarrierArriveEXT`/`WaitEXT`), INTEL subgroup matrix/2D block IO/prefetch/gather/scatter, bindless-handle conversions.
- `operand_kinds` begins here with major enums:
  - BitEnums: `ImageOperands`, `FPFastMathMode`, `LoopControl`, `MemorySemantics`, `MemoryAccess`, `RayFlags`, etc.
  - ValueEnums: `SourceLanguage`, `ExecutionModel`, `ExecutionMode`, `StorageClass`, `Decoration`, `BuiltIn`, etc.
- Repeated schema features critical to parsers:
  - `quantifier` (`?`, `*`) for optional/repeated operands.
  - `aliases` for vendor renames.
  - Capability/extension gating and `provisional` tagging.

### Dependencies
- Hard dependency on SPIR-V capability and extension model (`capabilities` + `extensions` fields gate legality).
- Consumer logic must handle vendor aliases (`ALTERA`/`INTEL`, `KHR`/`NV`) and reserved/excluded classes.
- Enum sections depend on bitmask/value decoding behavior in downstream parser/validator/generator code.

### Integration role
- Serves as canonical table data for Mesa’s SPIR-V frontend tooling/parsing logic in `compiler/spirv`.
- Drives opcode decoding, operand arity/type validation, feature gating, and likely generated lookup tables for instruction handling.

### Risks
- High churn/compat risk from vendor-specific and provisional entries.
- Alias-heavy entries can cause duplicate/precedence bugs if normalization is inconsistent.
- `class: "@exclude"` and `class: "Reserved"` entries can be mishandled if filters are brittle.
- Complex operand arity (`*`, optional trailing operands) is a common parser edge case.
- Capability/extension mismatches can create false accepts/rejects in validation.

### Study notes
- This is the “extension-dense” middle chunk; compare with chunk `00001`/`00003` to reconstruct full enum/opcode continuity.
- Focus review on how Mesa maps:
  - alias names to canonical opcodes,
  - provisional ops handling,
  - capability/extension checks for these vendor-heavy paths.
- Verify parser tests exist for:
  - variable-length operands,
  - memory model bitmasks (`MemoryAccess`/`MemorySemantics`),
  - ray query and INTEL subgroup opcodes with optional operands.

### Chunk 3: `chunk-cd704b7c168d-00003-of-00003`

### `sources/graphics/mesa/src/compiler/spirv/spirv.core.grammar.json` (chunk `00003/00003`)

**Purpose**
- This chunk defines SPIR-V grammar operand kinds and enum spaces, primarily late-file `operand_kinds` entries.
- It acts as declarative metadata for parsing/validating SPIR-V operands, especially capability/extension gating.

**Important symbols/configuration in this chunk**
- `ValueEnum` kinds: `Scope`, `GroupOperation`, `KernelEnqueueFlags`, `Capability`, `RayQuery*`, `PackedVectorFormat`, `CooperativeMatrixLayout`, `CooperativeMatrixUse`, `TensorClampMode`, `InitializationModeQualifier`, `LoadCacheControl`, `StoreCacheControl`, `NamedMaximumNumberOfRegisters`, `FPEncoding`, `CooperativeVectorMatrixLayout`, `ComponentType`.
- `BitEnum` kinds: `CooperativeMatrixOperands`, `CooperativeMatrixReduce`, `TensorAddressingOperands`, `MatrixMultiplyAccumulateOperands`, `TensorOperands`.
- Core ID/literal operand kinds are explicitly declared: `IdResultType`, `IdResult`, `IdRef`, `LiteralInteger`, `LiteralString`, etc., plus composite pairs like `PairLiteralIntegerIdRef`.
- Large `Capability` table encodes:
  - Numeric IDs (`value`)
  - Required capabilities (`capabilities`)
  - Extension gates (`extensions`)
  - Version/provisional state (`version`, `provisional`)
  - Alias compatibility (`aliases`)
- The capability list includes core (`Shader`, `Geometry`, `GroupNonUniform`) and many vendor/extension capabilities (KHR/EXT/NV/INTEL/ARM/AMD/QCOM/VALVE/ALTERA).

**Dependencies and gating model**
- Dependencies are data-driven through `capabilities` links (capability prerequisites).
- Extension coupling is explicit via `extensions` strings (e.g., `SPV_KHR_*`, `SPV_EXT_*`).
- Versioning is mixed: core versions (`1.0`-`1.6`) and `"None"` for extension-only/provisional features.
- Aliases preserve backward/vendor naming interoperability (e.g., `*KHR`/`*NV` pairs).

**Integration role in Mesa SPIR-V flow**
- This JSON is a canonical schema input for tooling/code that decodes/validates SPIR-V binary and enforces feature legality.
- The chunk particularly drives operand-kind interpretation and capability checks for advanced domains: ray tracing/query, cooperative matrix/vector/tensor, descriptor indexing, subgroup operations, vendor FPGA/INTEL extensions.

**Risks / maintenance concerns**
- High churn in extension capabilities makes this table easy to drift from upstream SPIR-V registry.
- Alias/provisional entries can create ambiguity if consumers do not normalize names consistently.
- Dependency chains in `capabilities` must be honored by validators; missing transitive checks can admit invalid modules.
- Mixed vendor namespaces increase risk of partial support assumptions in downstream logic.

**Study notes**
- Treat `Capability` as the central compatibility matrix; most other enums are operand semantics layered on top.
- For feature bring-up/debugging, trace in order: operand kind -> enumerant -> required `capabilities` -> required `extensions` -> version/provisional status.
- Pay attention to operand kinds with parameterized flags (`TensorAddressingOperands`, `TensorOperands`) since they affect operand layout, not just feature enablement.
