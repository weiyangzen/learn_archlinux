### Chunk `chunk-d2793c86beb2-00054-of-00060` (`sources/graphics/vulkan-headers/registry/validusage.json`)

**Purpose**
- This slice is a dense `validusage.json` rules block for Vulkan ray tracing and memory-decompression APIs, encoding normative validation constraints as VUID-tagged records (`vuid`, `text`, `page`).

**Important symbols / configuration captured**
- Command keys with `core` rule arrays: `vkCmdTraceRaysIndirectKHR`, `vkCmdTraceRaysIndirect2KHR`, `vkCmdTraceRaysNV`, `vkCmdDecompressMemoryEXT/NV`, `vkCmdDecompressMemoryIndirectCountEXT/NV`.
- Struct keys with member constraints: `VkTraceRaysIndirectCommandKHR`, `VkTraceRaysIndirectCommand2KHR`, `VkDecompressMemoryInfoEXT`, `VkDecompressMemoryRegionEXT/NV`.
- Heavy rule families:
  - Ray tracing SBT address/stride/alignment constraints (`shaderGroupBaseAlignment`, `shaderGroupHandleAlignment`, `maxShaderGroupStride`).
  - Feature gates (`rayTracingPipelineTraceRaysIndirect*`, `memoryDecompression`, robustness features, micromap-related flags).
  - Descriptor model split rules (descriptor sets vs descriptor buffers vs descriptor heaps with `VK_DESCRIPTOR_MAPPING_SOURCE_*`).
  - QCOM image-processing op constraints (`OpImageSampleWeightedQCOM`, block-match ops, sampler create flags, format feature bits).
  - Indirect address validity/alignment/range requirements for GPU addresses.

**Dependencies**
- Depends on Vulkan spec chapter anchors via `page` and inline links (`chapters/raytracing.html`, `chapters/memory_decompression.html`, later `videocoding.html`).
- Cross-references many extension/feature namespaces: `KHR`, `NV`, `EXT`, `QCOM`, `ARM`.

**Integration role**
- Acts as machine-readable source-of-truth input for validation tooling/codegen (VUID lookup, error reporting, conformance checks) rather than runtime logic.
- This chunk bridges core ray tracing validation with memory decompression validation, showing contiguous registry organization by API symbol.

**Risks / gotchas**
- High duplication across `vkCmdTraceRaysIndirectKHR`, `vkCmdTraceRaysIndirect2KHR`, and `vkCmdTraceRaysNV`; easy to drift if patching by hand.
- Subtle near-duplicates differ by feature names/types (`Indirect` vs `Indirect2`, KHR vs NV struct names), so automated transforms must preserve symbol-specific fields.
- Address/alignment rules are numerous and strict; parser/consumer mistakes can silently misclassify VUID coverage.

**Study notes**
- Best read by grouping rules into themes (resource format features, descriptor binding model, indirect address validity, SBT layout, feature toggles) rather than per-command linear scan.
- For research continuity: compare how the same conceptual constraints are mirrored across KHR/NV command variants and identify intentional deltas only.
