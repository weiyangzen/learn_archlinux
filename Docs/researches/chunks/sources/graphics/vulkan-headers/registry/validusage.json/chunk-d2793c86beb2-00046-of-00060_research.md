### `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00046-of-00060`)

**Purpose**
- This chunk is a dense slice of Vulkan Valid Usage IDs (VUIDs) for compute/tile dispatch-related commands.
- It defines normative runtime constraints for:
  - `vkCmdDispatchIndirect2KHR`
  - `vkCmdDispatchIndirect`
  - `VkDispatchIndirectCommand`
  - `vkCmdDispatchBase`
  - `vkCmdDispatchTileQCOM`
  - `VkDispatchTileInfoQCOM`
  - beginning of `vkCmdSubpassShadingHUAWEI`

**Important symbols/configuration**
- **Descriptor mapping + descriptor heap model** (EXT-heavy):
  - `VK_DESCRIPTOR_MAPPING_SOURCE_*_EXT` (`PUSH_ADDRESS`, `INDIRECT_ADDRESS`, `HEAP_WITH_INDIRECT_INDEX*`, etc.)
  - Heap binding and bounds rules (`vkCmdBind*HeapEXT`, `vkCmdPushDataEXT`, reserved sampler range limits).
- **Robustness gates**:
  - `robustBufferAccess`, `robustBufferAccess2`
  - `VK_PIPELINE_ROBUSTNESS_BUFFER_BEHAVIOR_*`
  - Many VUIDs switch from “must be in-range” vs relaxed behavior based on these flags/features.
- **Descriptor delivery mode split**:
  - Descriptor sets path (`vkCmdBindDescriptorSets`) vs descriptor buffer path (`vkCmdSetDescriptorBufferOffsetsEXT`)
  - Pipeline creation flag coupling (`VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`) is enforced.
- **Image/sampler format feature checks**:
  - Linear/minmax/cubic filtering flags
  - Unnormalized coordinates constraints
  - SPIR-V `OpTypeImage`/`OpImageWrite` compatibility checks
  - QCOM image-processing op constraints (`OpImageSampleWeightedQCOM`, block-match ops).
- **Protected/tile/per-tile execution constraints**:
  - `protectedNoFault`, protected vs unprotected command/resource rules
  - per-tile execution model constraints, tile shading feature requirements
  - QCOM tile memory binding constraints.
- **Dispatch argument constraints**:
  - Indirect buffer usage/offset/size checks
  - `VkDispatchIndirectCommand` x/y/z max workgroup count limits
  - `vkCmdDispatchBase` base/group count bounds and required dispatch-base flags.

**Dependencies and cross-links**
- Strongly tied to Vulkan spec chapter `chapters/dispatch.html` (all entries point there).
- Depends on many extension/feature namespaces: `EXT`, `KHR`, `QCOM`, `ARM`, `HUAWEI`, `NV`.
- Semantics rely on SPIR-V instruction/type rules (`OpTypeImage`, `OpImageWrite`, RayQuery, tensor types).

**Integration role**
- This JSON is a machine-readable validation rule source used by tooling/layers/spec pipelines to map runtime errors to stable VUIDs.
- The chunk shows a templated pattern: largely shared rule blocks replicated across dispatch commands, with command-specific deltas (render-pass scope, tile dispatch, indirect buffer args, protected behavior).

**Risks / maintenance concerns**
- High duplication across command entries increases drift risk when spec text changes.
- Feature-gated logic is combinatorial; easy to mis-handle in validators (especially descriptor mapping + robustness + protected/tile interactions).
- Subtle command-context inversions are present (`must be inside` render pass for tile command vs `outside` for standard dispatch variants).
- Vendor/extension-specific clauses (QCOM/ARM/HUAWEI/NV) add portability and testing complexity.

**Study notes**
- Best read strategy: compare shared VUID clusters across `vkCmdDispatchIndirect`, `vkCmdDispatchBase`, `vkCmdDispatchTileQCOM` to identify core template vs per-command exceptions.
- Track these high-value clusters first:
  1. Descriptor binding model (set-based vs descriptor-buffer vs descriptor-heaps mapping)
  2. Robustness/bounds rules
  3. Image/sampler format-feature requirements
  4. Protected/per-tile execution constraints
  5. Dispatch parameter bounds (`offset`, group counts, struct limits).
