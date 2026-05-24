# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/spirv_validation_helper.cpp

Source group: `group-022078-b1881e4f378b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/spirv_validation_helper.cpp`

**Purpose**
Generated SPIR-V/Vulkan compatibility helper used by stateless shader validation. It validates `OpCapability` and `OpExtension` declarations against Vulkan API version, enabled features, and enabled device extensions, and provides enum/string/image-format mapping utilities for diagnostics.

**Important symbols and configuration**
- `FeaturePointer`: wraps a `DeviceFeatures` bool-member pointer into a callable `IsEnabled`.
- `RequiredSpirvInfo`: one requirement slot (`version` or `feature` or `extension` or property-based check).
- `GetSpirvCapabilites()`: multimap of SPIR-V capability -> acceptable Vulkan requirement(s) (OR semantics across entries).
- `GetSpirvExtensions()`: multimap of SPIR-V extension string -> acceptable Vulkan requirement(s).
- `string_SpvCapability(...)`: capability enum-to-name for error messages.
- `CompatibleSpirvImageFormat(...)` / `string_SpirvImageFormat(...)`: SPIR-V image format <-> `VkFormat` mapping used by format checks and messaging.
- `SpvCapabilityRequirements(...)` / `SpvExtensionRequirements(...)`: human-readable requirement text used in validation errors.
- `stateless::SpirvValidator::ValidateShaderCapabilitiesAndExtensions(...)`: core validation routine; emits VUIDs:
  - Unsupported capability/extension: `08739` / `08741`
  - Missing required support: `08740` / `08742`
  - Plus portability subset check `06325` for `InterpolationFunction`.

**Dependencies**
- SPIR-V enums: `<spirv/unified1/spirv.hpp>`.
- Vulkan feature/extension tracking: `generated/device_features.h`, `vk_extension_helper.h`.
- Shader IR wrappers and validation context: `state_tracker/shader_instruction.h`, `state_tracker/shader_module.h`, `stateless/sl_spirv.h`.
- Error reporting/location: `error_message/error_location.h`.
- Relies on validator state (`api_version`, `enabled_features`, `extensions`, `phys_dev_props_core11/core12`, `LogError`).

**Integration role**
This is the generated policy table + checker that bridges Vulkan XML metadata into runtime shader-module checks. It is called per instruction during SPIR-V scanning and is a key gate for spec-conformant capability/extension usage in both `vkCreateShaderModule` and `vkCreateShadersEXT` paths.

**Risks / maintenance concerns**
- Generated file: manual edits will be lost; real fixes must go into `spirv_validation_generator.py` / source metadata.
- Table drift risk between capabilities/extensions and requirement-string maps; `SpvCapabilityRequirements`/`SpvExtensionRequirements` use `find()` then dereference without explicit `end()` guard.
- Duplicate entries exist (same capability repeated in several places); functionally mostly harmless (OR logic) but can obscure intent and complicate audits.
- Special-case logic (e.g., `ShaderViewportIndexLayerEXT`, debug printf note for `SPV_KHR_non_semantic_info`) indicates nuanced behavior that can regress if generator inputs change.
- Support gating differs slightly for extension checks (`IsExtEnabledByCreateinfo` vs `IsExtEnabled`) by design; easy area for accidental inconsistency.

**Study notes**
- Treat this file as generated data + thin control flow; read it by table categories (core version, feature bit, extension, property-based).
- For behavior changes, trace back to generator and Vulkan XML/SPIR-V registry sources, not this file.
- The validation algorithm is “known item required + any-of requirements satisfied”; this mental model explains most outcomes quickly.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/spirv_validation_helper.h`

**Purpose**
Small generated interface exposing SPIR-V image-format conversion helpers used elsewhere in validation.

**Important symbols**
- `VkFormat CompatibleSpirvImageFormat(uint32_t spirv_image_format);`
- `const char* string_SpirvImageFormat(VkFormat format);`

**Dependencies**
- `#include <vulkan/vulkan_core.h>` only.

**Integration role**
Header allows non-generated validation code to map SPIR-V image format operands to Vulkan formats and produce readable SPIR-V format names in error messages.

**Risks / maintenance concerns**
- API surface is minimal, but mapping correctness depends entirely on the generated `.cpp` switch tables staying synced with SPIR-V headers and Vulkan formats.
- As generated code, edits must be made in the generator path.

**Study notes**
- Use this header as an entry point; actual policy/data lives in the `.cpp` tables.

