## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/stateless_validation_helper.cpp` (chunk `6b3dec23cf7c-00008-of-00009`)

- **Purpose**
  - Generated `PreCallValidate*` implementations for Vulkan stateless parameter validation.
  - This chunk focuses on extension-heavy APIs (FUCHSIA, HUAWEI, EXT/NV/ARM/QCOM/VALVE/OHOS/QNX), validating struct shapes, enums, flags, handles, pointers, array lengths, and `pNext` chains before dispatch.

- **Important symbols/configuration**
  - `Device::PreCallValidate*` and `Instance::PreCallValidate*` methods are the entry points.
  - `Context context(*this, error_obj, extensions...)` is the core validator wrapper.
  - Common validators used repeatedly: `ValidateStructType`, `ValidateStructPnext`, `ValidateFlags`, `ValidateRangedEnum`, `ValidateRequiredHandle`, `ValidateRequiredPointer`, `ValidateArray`, `ValidateStructTypeArray`, `ValidateBool32`.
  - Extension gating pattern: `IsExtEnabled(...)` + `OutputExtensionError(...)`.
  - Generated constants/patterns: `GeneratedVulkanHeaderVersion`, `AllVk*FlagBits`, `kOptionalFlags`, `kRequiredFlags`, `kRequiredSingleBit`, `kVUIDUndefined`.
  - Manual handoff points appear for semantic checks not handled by generator, e.g. `manual_PreCallValidateCreateMicromapEXT`, `manual_PreCallValidateCreateShadersEXT`, `manual_PreCallValidateCmdDecompressMemoryEXT`, etc.
  - Platform guards in this chunk: `#ifdef VK_USE_PLATFORM_FUCHSIA`, `QNX`, `OHOS`.

- **Dependencies**
  - Depends on generated Vulkan type metadata/enums/flag masks and VUID strings.
  - Depends on validation framework internals (`Context`, `Location`, logging/error plumbing).
  - Depends on extension bitfields stored in `extensions` / `physical_device_extensions`.

- **Integration role**
  - Sits in the Vulkan validation-layer call path as a fast pre-dispatch filter for malformed API usage.
  - Complements stateful/manual validation by catching stateless contract violations early, then defers complex rules to `manual_PreCallValidate*`.
  - Broad API coverage here includes newer feature families: micromaps, shader objects, ARM tensors/data-graph, NV optical flow/latency/cooperative vector/acceleration-structure variants.

- **Risks / limitations seen in chunk**
  - Many checks use `kVUIDUndefined`, which weakens spec-linked diagnostics for some paths.
  - Purely stateless checks cannot enforce cross-object/stateful constraints; correctness relies on manual/stateful layers.
  - Generated allowlists for `pNext` (`allowed_structs_*`) are brittle to spec evolution if generation is stale.
  - High repetition across extension APIs increases review burden; subtle mismatches can hide in boilerplate.
  - Chunk ends mid-function (`PreCallValidateCmdBuildPartitionedAccelerationStructuresNV`), so final logic for that function is not visible.

- **Study notes**
  - Read this as a template-driven output: scan one function family, then pattern-match others.
  - Track where validation escalates to manual functions; those are likely where semantic complexity lives.
  - For debugging VUID issues, follow: API -> `PreCallValidate*` -> specific `Context::Validate*` call -> VUID literal.
  - For extension onboarding, verify three things first: extension gate, struct/pNext allowlist, and required handle/pointer checks.
