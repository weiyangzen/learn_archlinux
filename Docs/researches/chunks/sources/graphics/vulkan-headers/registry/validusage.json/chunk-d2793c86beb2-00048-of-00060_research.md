### `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00048-of-00060`)

**Purpose**
- This chunk is a dense slice of Vulkan Valid Usage rules (VUID entries), mainly for `vkCmdExecuteGeneratedCommandsNV` plus the start of `VkGeneratedCommandsInfoNV`.
- It encodes normative runtime constraints as machine-readable records: `vuid`, human-readable `text`, and spec `page`.

**Important symbols / configuration surfaced**
- Command focus: `vkCmdExecuteGeneratedCommandsNV`.
- Struct focus: `VkGeneratedCommandsInfoNV` fields (`pipeline`, `pipelineBindPoint`, `streamCount`, `sequencesCount`, `preprocessBuffer`, offsets/alignments, optional count/index buffers).
- Descriptor mapping sources: `VK_DESCRIPTOR_MAPPING_SOURCE_*_EXT` variants (`PUSH_ADDRESS`, `INDIRECT_ADDRESS`, heap indirect index forms, etc.).
- Heavy dynamic-state coverage: many `VK_DYNAMIC_STATE_*` requirements must be set before draw execution.
- Feature/limit gates repeatedly referenced: `robustBufferAccess*`, `dynamicRenderingUnusedAttachments`, `multisampledRenderToSingleSampled`, `coverageReductionMode`, `primitiveTopology*Restart`, `depthClip*`, `multiviewPerViewViewports`, etc.
- Extension-conditioned behavior: `VK_EXT_sample_locations`, `VK_EXT_discard_rectangles`, `VK_NV_*` raster/coverage families, `VK_ANDROID` external-format downsample, custom resolve paths.
- Rendering compatibility rules: attachment formats/sample counts, resolve image constraints, dynamic rendering vs pipeline creation flags, custom resolve consistency.

**Dependencies**
- Depends on Vulkan spec concepts across:
  - device generated commands (NV),
  - graphics pipeline/shader-object state model,
  - dynamic rendering and attachment compatibility,
  - descriptor heap/mapping model,
  - feature/limit/property tables and extension-defined behavior.
- Cross-references many Vulkan object types and calls (`VkPipeline*`, `VkShaderEXT`, `vkCmdSet*`, `vkCmdBeginRendering`, `vkCmdBeginCustomResolveEXT`, etc.).

**Integration role**
- Acts as authoritative validation metadata for tooling (not executable logic itself).
- Upstream/downstream consumers likely include code generation and validation layer rule checks keyed by VUID.
- This chunk specifically covers preconditions and state coherence checks that must hold at command recording/execution time.

**Risks / complexity hotspots**
- Very high combinatorial surface: dynamic states × features × extensions × shader-object vs pipeline paths.
- Easy-to-miss coupling between “must have called `vkCmdSet*`” and conditional enables (`rasterizerDiscardEnable`, test enables, attachment presence).
- Custom resolve and dynamic rendering branches introduce parallel rule sets that can drift or be inconsistently implemented.
- Address/descriptor mapping rules include strict alignment/type/provenance requirements; validation gaps here can cause subtle GPU faults.

**Study notes**
- Best read by grouping rules into buckets:
  1. Descriptor mapping/address validity/alignment,
  2. Render pass & attachment compatibility,
  3. Dynamic state initialization/lifetime requirements,
  4. Shader object binding/linkage constraints,
  5. NV device-generated-command preprocess/buffer/alignment constraints (`VkGeneratedCommandsInfoNV`).
- Track VUID families by numeric clusters (e.g., `113xx` descriptor heap mapping, `07xxx` dynamic state families, `0891x/1186x` dynamic-rendering attachment format matching) to build a mental map quickly.
