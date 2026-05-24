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
