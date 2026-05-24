## Chunk Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (descriptor-set/descriptor-buffer slice)

### Purpose
This chunk is a dense block of Vulkan Valid Usage ID (VUID) rules for descriptor-related APIs and structs. It encodes machine-readable validation constraints (with `vuid`, human-readable `text`, and spec `page`) for:
- descriptor set updates/copies
- push descriptors/push constants
- descriptor update templates
- descriptor buffer (`EXT`) workflows
- opaque capture/replay descriptor data paths

### Important Symbols / Configuration
Key API/struct keys covered in this slice include:
- `vkUpdateDescriptorSets`, `VkWriteDescriptorSet`, `VkCopyDescriptorSet`, `VkDescriptorImageInfo`, `VkDescriptorBufferInfo`
- `vkCmdBindDescriptorSets` + `vkCmdBindDescriptorSets2` and `VkBindDescriptorSetsInfo`
- `vkCmdPushDescriptorSet`/`2`, `vkCmdPushDescriptorSetWithTemplate`/`2`, related `*Info` structs
- `vkCmdPushConstants`/`2`, `VkPushConstantsInfo`
- Descriptor buffer path: `vkCmdBindDescriptorBuffersEXT`, `vkCmdSetDescriptorBufferOffsetsEXT`/`2EXT`, `vkGetDescriptorEXT`, `VkDescriptorGetInfoEXT`, `VkDescriptorAddressInfoEXT`, embedded sampler bind calls
- Capture/replay descriptor data getters for buffer/image/imageView/sampler/acceleration structure/tensor objects

Prominent feature/extension gates appearing repeatedly:
- `descriptorBuffer`, `descriptorBufferCaptureReplay`, `dynamicPipelineLayout`, `pushDescriptor`, `nullDescriptor`
- layout/pool/create flags such as `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, `...PUSH_DESCRIPTOR_BIT`, `...EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`

### Dependencies
Rules depend on cross-cutting Vulkan state and objects:
- device parentage/common-parent requirements (`VkDevice` consistency)
- queue-family capability checks for command-buffer calls
- pipeline layout compatibility and set index bounds
- physical device limits/alignment (`min*OffsetAlignment`, `max*Range`, `maxPushConstantsSize`)
- extension-specific structs in `pNext` chains and `sType` uniqueness requirements
- object creation flags required for capture/replay compatibility

### Integration Role
This data is likely consumed by validation tooling (or generated validation layers/docs) to:
- map runtime misuse to precise VUID diagnostics
- enforce feature-gated behavior and object compatibility
- ensure parity between “classic” APIs and newer `*2`/`EXT` struct-based forms by duplicating equivalent constraints

### Risks / Pitfalls
- High rule density and near-duplicate constraints across old/new APIs can cause drift if generators/parsers are inconsistent.
- Many conditions are feature-conditional; tooling must evaluate enabled features/extensions correctly to avoid false positives/negatives.
- `pNext`-chain constraints are strict (`allowed struct set`, `unique sType`), easy to violate in hand-written bindings.
- HTML entities/tags in `text` (`&#8217;`, `<code>`, links) require robust normalization if used for downstream parsing/search/indexing.

### Study Notes
- Group rules by workflow for comprehension: update/copy -> bind -> push -> descriptor-buffer -> capture/replay.
- Track repeated invariants across command and struct forms (`vkCmd*2` vs legacy) to identify semantic equivalence.
- Build a checklist around common failure classes: alignment, layout compatibility, descriptor type matching, feature gating, and object provenance (same `VkDevice`).
