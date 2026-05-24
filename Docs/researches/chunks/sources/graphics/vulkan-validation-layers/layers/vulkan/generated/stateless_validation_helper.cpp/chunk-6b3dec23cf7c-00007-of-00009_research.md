## CHUNK: `stateless_validation_helper.cpp` (chunk-6b3dec23cf7c-00007-of-00009)

**Source file:** `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/stateless_validation_helper.cpp`  
**Scope note:** This is a mid-file partial view; the chunk ends inside `PreCallValidateSetBufferCollectionImageConstraintsFUCHSIA`.

### Purpose
This chunk is generated **stateless pre-call validation** for many Vulkan entry points.  
Each `PreCallValidate*` method checks API parameter shape/typing/extension enablement before dispatch, and accumulates failure state in `skip`.

### Important symbols/configuration
- Core pattern:
  - `Context context(*this, error_obj, extensions...)`
  - `skip |= context.Validate*...`
  - `if (!IsExtEnabled(...)) skip |= OutputExtensionError(...)`
- Common validators:
  - `ValidateStructType`, `ValidateStructTypeArray`
  - `ValidateStructPnext` with per-struct allowed `pNext` type lists
  - `ValidateRequiredPointer`, `ValidateRequiredHandle`
  - `ValidateRangedEnum`, `ValidateFlags`, `ValidateBool32`, `ValidateArray`, `ValidatePointerArray`
- Spec/version anchors:
  - VUID strings (e.g., `"VUID-..."`)
  - `GeneratedVulkanHeaderVersion`
  - `kVUIDUndefined`
- Generated/manual hybrid:
  - Several functions call `manual_PreCallValidate*` only when generated checks pass.
- Compile-time gates:
  - `#ifdef VK_USE_PLATFORM_*` (Android/Fuchsia/Metal/Win32/DirectFB)
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS`

### Dependencies
- Internal validation-layer utilities/types:
  - `Context`, `Location`, `ErrorObject`
  - `vvl::Enum`, `vvl::FlagBitmask`, extension enum constants
  - `AllVk*` bitmask sets, required/optional flag policies
- Extension state:
  - `extensions` and `physical_device_extensions`
- Vulkan generated type universe (many extension structs and enums).

### Integration role
This file is a large generated validation surface connecting Vulkan API entry points to:
1. extension-presence gating,
2. structural/enum/flags/pointer checks,
3. handoff to manual, stateful, or cross-parameter checks where needed.

It is effectively the first defensive layer for API correctness diagnostics.

### Risks / review focus
- **Spec drift risk:** VUID strings and allowed `pNext` lists must track spec/header updates exactly.
- **Coverage asymmetry:** Some APIs have only minimal checks (extension + one handle/pointer), relying on downstream/manual logic.
- **Large generated surface:** Easy to miss regressions when generator templates change.
- **Pointer/count coupling:** Loops over `*pCount` after array validation appear frequently; correctness depends on validator contracts.

### Study notes
- Read this as a **template expansion**, not hand-authored logic.
- Good way to analyze behavior:
  1. Locate extension gate.
  2. Trace struct/type/pNext validation chain.
  3. Check whether `manual_PreCallValidate*` is invoked.
- This chunk heavily covers extension families including AMD GPA, AMDX shader enqueue (beta), EXT descriptor heap/buffer/host image copy/present timing, NV ray tracing/device generated commands/mesh, INTEL performance, QCOM tile/perf hints, and multiple platform-surface/external-handle paths.
