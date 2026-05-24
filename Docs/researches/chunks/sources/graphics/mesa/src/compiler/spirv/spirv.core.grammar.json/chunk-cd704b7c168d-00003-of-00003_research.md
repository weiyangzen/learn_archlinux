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
