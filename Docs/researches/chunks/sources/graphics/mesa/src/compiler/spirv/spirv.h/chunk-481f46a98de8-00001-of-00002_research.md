## `sources/graphics/mesa/src/compiler/spirv/spirv.h` (CHUNK `chunk-481f46a98de8-00001-of-00002`)

- **Purpose**
  - Auto-generated SPIR-V schema header: defines numeric enums/tokens, opcode IDs, and optional helper utilities for decoding/printing SPIR-V constructs.
  - Acts as a machine-readable mirror of SPIR-V spec constants (not the normative source itself).

- **Important symbols / configuration**
  - `SpvId`, `SPV_VERSION`, `SPV_REVISION`, `SpvMagicNumber`, `SpvOpCodeMask`, `SpvWordCountShift` establish core binary-format constants.
  - Large enum families encode semantic domains: `SpvSourceLanguage`, `SpvExecutionModel`, `SpvExecutionMode`, `SpvStorageClass`, `SpvDecoration`, `SpvBuiltIn`, `SpvCapability`, `SpvOp`, etc.
  - Bitflag enums come in pairs: `*Shift` and `*Mask` (e.g., `SpvImageOperandsShift/Mask`, `SpvMemorySemanticsShift/Mask`, `SpvLoopControlShift/Mask`).
  - Vendor/extension aliases are common (`KHR`/`NV`/`EXT`/`INTEL`/`AMD`/`QCOM`), often sharing identical numeric values.
  - `#ifdef SPV_ENABLE_UTILITY_CODE` gates inline helpers:
    - `SpvHasResultAndType(SpvOp, bool*, bool*)` classifies opcode result/result-type behavior.
    - `Spv*ToString(...)` functions stringify enum values.

- **Dependencies**
  - No Mesa-local includes in this chunk.
  - Uses C/C++ built-ins; conditionally includes `<stdbool.h>` for non-C++ when utility code is enabled.

- **Integration role**
  - Foundational contract layer for SPIR-V parsing, validation, translation, and debug/log output across Mesa compiler paths.
  - Other components likely depend on these exact numeric mappings for binary decode/encode and capability/decoration handling.

- **Risks**
  - Generated file: manual edits are fragile and can be overwritten/regenerate-drifted.
  - Enum aliasing with shared values can cause ambiguous reverse-mapping/logging expectations.
  - Version skew risk if generator/spec revision and consuming code assumptions diverge.
  - `SpvHasResultAndType` must stay synchronized with `SpvOp`; omissions can break parsers in subtle ways.
  - This chunk is truncated mid-`SpvOpToString`; full coverage must be confirmed in chunk 2.

- **Study notes**
  - For binary decode, start with `SpvMagicNumber`, then derive opcode/wordcount via `SpvOpCodeMask` and `SpvWordCountShift`.
  - Treat `*Mask` enums as bitwise-combinable and `*Shift` as bit positions.
  - When adding support for new extensions, verify all three layers align: enum token, `SpvHasResultAndType`, and `ToString` mapping.
