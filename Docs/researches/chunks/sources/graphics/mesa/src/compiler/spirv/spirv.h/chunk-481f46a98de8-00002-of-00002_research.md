## Chunk Notes: `sources/graphics/mesa/src/compiler/spirv/spirv.h` (chunk-481f46a98de8-00002-of-00002)

### Purpose
This chunk is the tail of a large opcode-to-string utility switch (likely `SpvOp` -> `"Op..."` name), gated by `SPV_ENABLE_UTILITY_CODE`.  
Its role is human-readable decoding of SPIR-V opcodes for diagnostics, dumps, tooling, and debugging paths.

### Important symbols / configuration
- `SpvOp*` enum cases (core + many extensions/vendors).
- String literals like `"OpImageSampleImplicitLod"`, `"OpTraceRayKHR"`, `"OpSubgroupShuffleINTEL"`, etc.
- `default: return "Unknown";` fallback for unmapped opcode values.
- Preprocessor guard: `#endif /* SPV_ENABLE_UTILITY_CODE */`.

### Dependencies
- Relies on `SpvOp` enum definitions declared earlier in the same header (or included generation block).
- No runtime dependencies in this chunk beyond C switch semantics and enum constants.

### Integration role
- Central mapping layer used anywhere Mesa’s SPIR-V compiler path needs opcode names (logging/error reporting/trace output).
- Because it includes many `KHR/EXT/NV/AMD/INTEL/ARM/QCOM/VALVE/ALTERA` opcodes, it supports broad extension visibility in tooling.

### Risks
- Synchronization risk: new SPIR-V opcodes not added here will degrade to `"Unknown"`.
- Maintenance burden: very large switch is easy to drift if header generation/sync process breaks.
- Header utility code may increase compile size if included broadly (depending on `static inline`/translation-unit usage outside this chunk).

### Study notes
- Treat this as generated/spec-synchronized data rather than handwritten logic.
- For future research, confirm where this mapping is generated from and whether Mesa mirrors upstream SPIRV-Headers automatically.
- Verify call sites that handle `"Unknown"` to ensure graceful behavior for forward-compatible binaries.
