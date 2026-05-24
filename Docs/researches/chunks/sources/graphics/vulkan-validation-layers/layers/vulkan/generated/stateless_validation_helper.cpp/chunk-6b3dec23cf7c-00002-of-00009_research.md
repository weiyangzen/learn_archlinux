## CHUNK Notes — `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/stateless_validation_helper.cpp` (bytes 262144–524288)

**Purpose**
- This chunk is generated stateless validation logic for `pNext` chain structs, primarily inside `Context::ValidatePnextStructContents(...)`.
- It validates struct member shape/type/range/flag/pointer correctness and accumulates failures in `skip`.

**Important symbols and configuration**
- Core control flow: large `switch (header->sType)` with one case per Vulkan struct type.
- Validation primitives used repeatedly: `ValidateBool32`, `ValidateFlags`, `ValidateReservedFlags`, `ValidateRangedEnum`, `ValidateArray`, `ValidateStructType`, `ValidateStructTypeArray`, `ValidateStructPnext`, `ValidateRequiredPointer`, `ValidateRequiredHandle`.
- Location/error plumbing: `Location`, `Field::*`, `Struct::*`, VUID strings, `kVUIDUndefined`.
- Enum/flags registries: `vvl::Enum::*`, `vvl::FlagBitmask::*`, `AllVk*` bitmask sets, plus `kRequiredFlags`/`kOptionalFlags`/`kRequiredSingleBit` etc.
- Conditional compilation gates extension/platform coverage (`VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_ANDROID_KHR`, `VK_ENABLE_BETA_EXTENSIONS`).

**Dependencies**
- Depends on generated Vulkan type metadata and header-version constants (`GeneratedVulkanHeaderVersion`).
- Depends on Vulkan struct/enum definitions and extension tokens (`VK_STRUCTURE_TYPE_*`, `Vk*` structs).
- Depends on shared validation framework APIs (the `Validate*` helpers) not shown in this chunk.

**Integration role**
- Acts as a central stateless “schema validator” for many extension/core `pNext` structs before deeper stateful validation.
- Enforces generic API-valid-usage rules (VUID mapping) and platform-specific branches in one generated dispatch layer.
- Includes frequent “No Validation code” comments, indicating recognized structs that currently only get `sType` handling.

**Risks / maintenance concerns**
- High generated-code volume and repetition makes manual edits risky; changes should be in generator, not this output.
- Coverage gaps are explicit (“No Validation code…”): easy to assume full validation when only minimal checks exist.
- Complex nested validation for descriptor mapping/video structs increases chance of subtle pointer/count mismatch bugs if generator rules drift.
- Platform-guarded cases can hide regressions on less-tested build targets.

**Study notes**
- Treat this file as generated artifact; trace behavior by following `sType` case + called `Validate*` helper semantics.
- For debugging a validation error, map reported VUID to the exact case and field path (`pNext_loc.dot(...)`) here.
- For feature/property structs, this chunk also shows bool32 sweeps (e.g., ray tracing/mesh/video paths), useful for understanding extension onboarding breadth.
