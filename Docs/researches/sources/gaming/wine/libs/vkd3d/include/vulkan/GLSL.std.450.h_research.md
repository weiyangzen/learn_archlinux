# Research: sources/gaming/wine/libs/vkd3d/include/vulkan/GLSL.std.450.h

Source group: `group-020258-dec31ac4c767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/vkd3d/include/vulkan/GLSL.std.450.h`

- **Purpose**: Defines numeric IDs for the `GLSL.std.450` extended instruction set used by SPIR-V `OpExtInst` instructions.
- **Important symbols/config**:
  - `GLSLstd450Version = 100`, `GLSLstd450Revision = 3`.
  - `enum GLSLstd450` entries map opcode names to fixed IDs (`Round`, `Sin`, `Pow`, `Pack*`, `Unpack*`, `Interpolate*`, etc.).
  - `GLSLstd450Count` is the enum terminator/count marker.
  - Notable semantic notes in enum comments:
    - `GLSLstd450Modf` and `GLSLstd450Frexp` require writable `OpVariable` out operands.
    - `GLSLstd450IMix` is marked reserved.
- **Dependencies**:
  - No includes; standalone constants.
  - Semantically coupled to SPIR-V parsing/emission logic (especially `OpExtInstImport` + `OpExtInst` from `spirv.h`).
- **Integration role**:
  - Canonical lookup table for translators/validators that emit or interpret GLSL extended math intrinsics in shader IR.
- **Risks**:
  - Header warns local modifications may diverge from Khronos registry; stale IDs can silently break shader correctness.
  - Treating `GLSLstd450Count` as a valid opcode is a common boundary bug.
- **Study notes**:
  - This file is value-definition only; behavior comes from SPIR-V spec + consumer logic.
  - Keep in sync with Khronos when updating SPIR-V toolchain versions.

## `sources/gaming/wine/libs/vkd3d/include/vulkan/spirv.h`

- **Purpose**: Auto-generated master token header for SPIR-V binary format: core constants, enums for grammar entities, capabilities, and opcodes.
- **Important symbols/config**:
  - Binary constants: `SPV_VERSION`, `SPV_REVISION`, `SpvMagicNumber`, `SpvOpCodeMask`, `SpvWordCountShift`.
  - Large enum families: `SpvExecutionModel`, `SpvStorageClass`, `SpvDecoration`, `SpvCapability`, `SpvOp`, plus many `*Shift`/`*Mask` pairs.
  - Vendor/extension aliasing is explicit (`KHR/NV/EXT/INTEL` names often share the same numeric value).
  - Optional utility (`#ifdef SPV_ENABLE_UTILITY_CODE`): `SpvHasResultAndType(SpvOp, bool*, bool*)` classifies opcode result/type presence.
- **Dependencies**:
  - No external project headers required for enums.
  - If utility block is enabled in C mode, caller must ensure `bool` is available (typically `<stdbool.h>`).
- **Integration role**:
  - Foundation contract for any SPIR-V reader/writer/validator in the repo: decoding instruction words, interpreting operands, and checking capability/decorations/opcodes.
- **Risks**:
  - Version drift vs compiler/runtime SPIR-V level can cause invalid module generation or rejected shaders.
  - Confusing `*Shift` vs `*Mask` enums can produce incorrect bitfield logic.
  - Alias enumerants with same numeric value can break stringification/switch assumptions.
- **Study notes**:
  - Instruction decode pattern: `opcode = word & SpvOpCodeMask`, `wordCount = word >> SpvWordCountShift`.
  - `Max = 0x7fffffff` members are sentinels, not valid SPIR-V semantic values.
  - `SpvHasResultAndType` is useful for lightweight validation/parsing scaffolding.

