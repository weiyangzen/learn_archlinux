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
