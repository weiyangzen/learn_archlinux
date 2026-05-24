# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_descriptor.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_descriptor.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_descriptor.cpp/chunk-394448afe8d3-00001-of-00002_research.md` |
| 2 | 262144-384506 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/core_checks/cc_descriptor.cpp/chunk-394448afe8d3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-394448afe8d3-00001-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_descriptor.cpp` (chunk `00001/00002`)

### Purpose
This chunk is the core descriptor-validation engine for Vulkan Validation Layers `CoreChecks`. It enforces spec VUIDs across descriptor set layout creation, descriptor updates/copies, command-time descriptor binding, descriptor-buffer (`VK_EXT_descriptor_buffer`) flows, and pool allocation/free/reset safety.

### Important symbols and configuration
- `CoreChecks::VerifyDescriptorSetLayoutIsCompatibile`, `VerifyDescriptorSetIsCompatibile`, `VerifyPipelineLayoutCompatibility*`:
  - Compares DSL shape and flags (count/type/stage flags/immutable samplers/binding flags/create flags).
- `ValidateCmdBindDescriptorSets` + `PreCallValidateCmdBindDescriptorSets*`:
  - Validates bind range, set/layout compatibility, dynamic offset count/alignment/range, host-only pool/layout restrictions.
- `ValidateDescriptorSetLayoutCreateInfo` and `ValidateDescriptorSetLayoutBindingFlags`:
  - Enforces feature-gated binding flags (`UPDATE_AFTER_BIND`, `PARTIALLY_BOUND`, variable descriptor count, push-descriptor constraints, inline uniform rules).
- `ValidateWriteUpdate`, `ValidateCopyUpdate`, `VerifyUpdateDescriptorRange`, `VerifyWriteUpdateContents`:
  - Checks descriptor write/copy semantics including mutable descriptors, inline uniform blocks, AS/Tensor pNext payloads, immutable sampler behavior.
- `ValidateImageUpdate`, `ValidateBufferUpdate`, `ValidateDescriptorAddressInfoEXT`, `ValidateGetDescriptorDataSize`:
  - Resource usage, layout legality, address/range/alignment, descriptor-buffer data-size correctness.
- Heavy use of runtime config:
  - `enabled_features.*`, `extensions.*`, `phys_dev_props.*`, `phys_dev_ext_props.descriptor_buffer_props.*`.
- Error plumbing:
  - `LogError/LogWarning`, `Location`, `Field`, per-function VUID switching (notably “*2” command variants).

### Dependencies
- State-tracker objects: `DescriptorSet/Layout`, `PipelineLayout`, `Buffer`, `ImageView/Image`, `Sampler`, `AccelerationStructure*`, `CommandBuffer`, `DescriptorPool`.
- Draw/dispatch validator hook: `vvl::DescriptorValidator` for draw-time descriptor state checks.
- Address resolution helpers like `GetBuffersByAddress` and `BufferAddressValidation<>`.
- Generated helpers and Vulkan stringifiers for enums/flags/VUID diagnostics.

### Integration role
- This file is the descriptor-focused validation gate in the `PreCallValidate*` pipeline.
- It bridges API parameters to tracked object state and physical-device capabilities.
- It is central for both legacy descriptor-set APIs and modern descriptor-buffer APIs, so many commands funnel here before dispatch.

### Risks / maintenance concerns
- Very large, monolithic validation surface: high regression risk when adding new descriptor types/extensions.
- Hardcoded VUID branching by API variant can drift with spec changes.
- Extensive feature/extension combinatorics (`nullDescriptor`, GPL, descriptor buffer, maintenance, tensor/AS variants) increase edge-case fragility.
- Many early returns after first severe error are pragmatic but can mask secondary issues during debugging.

### Study notes
- Read by API flow: `PreCallValidate*` entrypoint -> helper validator -> resource/type-specific checks.
- Track “mode switches” first:
  - `loc.function` (`vkCmd*` vs `*2` variants), `enabled_features`, layout/pool create flags.
- For failures around descriptor buffers, focus on:
  - Address ownership (`GetBuffersByAddress`), usage-bit compatibility, offset range limits, and set-layout byte size computations.
- This is chunk `1/2`; the provided text ends mid-function (`ValidateCmdPushDescriptorSet`), so full push-descriptor coverage continues in chunk 2.

### Chunk 2: `chunk-394448afe8d3-00002-of-00002`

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
