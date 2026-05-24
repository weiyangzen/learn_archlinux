## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_descriptor.cpp` (chunk `00002-of-00002`)

### Purpose
This chunk is the descriptor-focused validation backend for `CoreChecks`, covering:
- Push descriptor commands (`vkCmdPushDescriptorSet*`, `*WithTemplate*`, `*2*` variants).
- Descriptor update template creation/use validation.
- Pipeline layout descriptor-limit validation against physical-device limits.
- Push constants range/stage compatibility checks.
- Sampler creation and descriptor-heap resource write validation.
- Descriptor heap bind/reserved-range conflict checks and secondary-CB inheritance constraints.

### Important symbols and configuration
- Core entry points: `PreCallValidate*` wrappers delegating into shared validators like `ValidateCmdPushDescriptorSet`, `ValidateCmdPushDescriptorSetWithTemplate`, `ValidateCmdPushConstants`.
- Descriptor counting helpers:
  - `GetDescriptorCountMaxPerStage(...)`
  - `GetDescriptorSum(...)`
  - `GetInlineUniformBlockBindingCount(...)`
  - `DSL_DESCRIPTOR_GROUPS` enum categorizes per-stage/per-set accounting.
- Feature/extension gates drive behavior:
  - `vk_khr_push_descriptor`, `pushDescriptor`
  - `vk_ext_descriptor_indexing`
  - `maintenance7`
  - `vk_ext_fragment_density_map2`
  - `descriptorHeap`, portability subset, ycbcr conversion features.
- Heavy use of VUID-specific `LogError(...)` paths; function variant (`KHR`, `2`) chooses distinct VUIDs.
- Uses proxy/decoded objects to reuse generic descriptor validation:
  - `vvl::DescriptorSet` proxy for push updates
  - `vvl::DecodedTemplateUpdate` for template-to-write expansion.

### Dependencies
- State trackers: `vvl::CommandBuffer`, `PipelineLayout`, `DescriptorSetLayout`, `DescriptorUpdateTemplate`, `Image`, `Sampler`, `SamplerYcbcrConversion`.
- Device capability sources: `phys_dev_props`, `phys_dev_props_core12/core13`, extension property structs, `enabled_features`, extension flags.
- Cross-validator helpers: `ValidateCmd`, `ValidatePipelineBindPoint`, `ValidateDeviceAddressRange`, `ValidateImageViewCreateInfo`, layout compatibility helpers.
- Utility infrastructure: `Location/Field` pathing, `FormatHandle`, `string_Vk*`, locking and sparse range overlap logic for reserved descriptor heap addresses.

### Integration role
- This code is on the API-call validation path and enforces spec correctness before dispatch.
- It bridges command-level checks with global device/resource state and limit tables.
- It centralizes multi-feature interactions (descriptor indexing + maintenance7 + descriptor heap + push descriptors), reducing duplicated per-command logic.

### Risks and edge cases
- High maintenance risk from large VUID switch/mapping blocks; easy to regress variant-specific VUID selection.
- Descriptor-limit accounting is complex (per-stage vs total, update-after-bind vs normal, feature-conditional limits), so subtle miscount bugs are possible.
- Reserved-range overlap logic depends on correct synchronized global range maps; concurrency/ordering mistakes could cause false positives/negatives.
- Many early returns on missing state (e.g., dynamic pipeline layout/template invalid) intentionally avoid crashes, but can mask follow-on diagnostics.

### Study notes
- Read this chunk as layered validators:
  1. Command validity and inheritance constraints.
  2. Object/type compatibility (layout/set/template/bind point).
  3. Device-limit accounting and feature-gated alternative limits.
  4. Deep resource shape checks (image view/type/aspect/usage/address).
- For onboarding, track one API family end-to-end (e.g., `CmdPushDescriptorSetWithTemplate`) to understand wrapper-to-core validation reuse.
- The descriptor-limit helpers (`GetDescriptorCountMaxPerStage`, `GetDescriptorSum`) are the key reusable mental model for pipeline layout checks.
