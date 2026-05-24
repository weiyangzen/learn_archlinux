# Research: sources/graphics/vulkan-validation-layers/layers/stateless/stateless_validation.h

Source group: `group-022059-d524e3f858ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/stateless/stateless_validation.h`

- **Purpose**
  - Declares the stateless parameter-validation layer interfaces for Vulkan instance/device entrypoints.
  - Centralizes pre-call checks for argument shape/validity (null checks, counts, enum/flag ranges, `sType`/`pNext` correctness, extension/version gating) before deeper stateful validation.

- **Important symbols / configuration**
  - `enum FlagType`: policy for flag validation (`required/optional`, `single-bit` variants).
  - `stateless::Context`: per-call validation context carrying `Logger`, `ErrorObject`, `DeviceExtensions`, and `ignore_unknown_enums` (notably for maintenance5 behavior on physical-device calls).
  - `Context` helper templates: `ValidateArray`, `ValidatePointerArray`, `ValidateStructType*`, `ValidateHandleArray`, `ValidateRangedEnum*`, flag helpers, and enum/flag description/extension lookup hooks.
  - `stateless::Instance : vvl::BaseInstance`: instance-level manual validators and record hooks; tracks per-physical-device properties/extensions maps.
  - `stateless::Device : vvl::BaseDevice`: very large set of device-level manual validators across pipelines, render pass, descriptors, sync/barriers, swapchain, ray tracing, micromaps, indirect execution, platform handles, etc.
  - Generated integration points: `generated/stateless_instance_methods.h` and `generated/stateless_device_methods.h` indicate mixed auto-generated + handwritten validation.
  - Platform conditionals: `VK_USE_PLATFORM_*` blocks gate OS-specific surface/handle validators.
  - Stateful exception inside “stateless”: `renderpasses_states` + `renderpass_map_mutex` used to simplify framebuffer/renderpass-related checks.
  - Device behavior flags: `discard_rectangles_extension_version`, `scissor_exclusive_extension_version`, `has_zero_queues`.

- **Dependencies**
  - Vulkan core/utility headers (`vulkan_core.h`, `vk_struct_helper.hpp`).
  - Layer framework types from `chassis/validation_object.h` (base objects, lock guards, logging/error types).
  - Generated metadata helpers (`error_location_helper.h`, `device_features.h`) and `vvl::*` typed enums/flags/extensions.
  - Relies on string/enum helpers like `string_VkStructureType`, `String(...)`, and `DescribeEnum(...)` for diagnostics.

- **Integration role**
  - Sits at the API boundary in validation-layer call flow: `PreCallValidate*` rejects bad parameters with VUID-linked errors; `PostCallRecord*` captures minimal state needed for later checks.
  - Acts as the spec-conformance gate for parameter contracts, while leaving heavy object-lifetime/usage-state logic to other validation components.

- **Risks / maintenance concerns**
  - Very high API surface and frequent Vulkan extension churn increase risk of missing validators or stale VUID/wiring.
  - Naming overlap (`ValidateStructTypeArray` overloads, many similarly named manual validators) can make wrong-call mistakes easy during edits.
  - Partial state in a nominally stateless component (`renderpasses_states`) introduces locking and lifecycle complexity.
  - Platform-guarded methods can silently drift if not built/tested across all targets.
  - `ignore_unknown_enums` behavior must remain tightly scoped to avoid suppressing real errors.

- **Study notes**
  - Read implementation files alongside this header to map each declaration to concrete VUIDs and error text patterns.
  - Track generated vs manual coverage first; generated headers define much of the call surface and help identify where custom logic is injected.
  - For onboarding, focus first on `Context` helpers, then one domain slice (for example render pass or pipeline creation) to learn validation style end-to-end.


