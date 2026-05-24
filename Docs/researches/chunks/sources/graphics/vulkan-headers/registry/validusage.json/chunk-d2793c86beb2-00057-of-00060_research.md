### `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00057-of-00060`)

**Purpose**
- This chunk is part of the Vulkan valid-usage registry: JSON entries keyed by command/struct name, each containing `core` VUID rules (`vuid`, human-readable `text`, and spec `page`).
- The covered region is dominated by execution-graph validation (`chapters/executiongraphs.html`), then transitions into NV external compute queue and ARM data-graph pipeline rules.

**Important symbols/configuration in this chunk**
- High-volume rule sets for:
  - `vkCmdDispatchGraphAMDX`
  - `vkCmdDispatchGraphIndirectAMDX`
  - `vkCmdDispatchGraphIndirectCountAMDX`
  - `VkDispatchGraphInfoAMDX`
- Repeated rule families across the three AMDX dispatch commands:
  - Descriptor/pipeline binding validity, descriptor-buffer mode, descriptor heap mapping alignment/address constraints.
  - Feature-gated robustness (`robustBufferAccess`, `robustBufferAccess2`) and protection constraints (`protectedNoFault`).
  - Format/feature requirements for sampled/storage images and texel buffers, including QCOM image-processing ops.
  - Scratch memory requirements (`scratch`, `scratchSize`, prior `vkCmdInitializeGraphScratchMemoryAMDX`).
  - Graph node limits (`maxComputeWorkGroupCount`, `maxExecutionGraphShaderPayloadCount`, `NodeMaxPayloadsAMDX`).
- Command-specific deltas:
  - Direct path uses host pointers (`pCountInfo->infos`, `payloads` host memory).
  - Indirect paths require device addresses, `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT`, and `executionGraphDispatchAddressAlignment`.
- Additional sections:
  - `VK_NV_external_compute_queue`: create/destroy/get-data commands and struct `sType/pNext` constraints.
  - Start of `vkCreateDataGraphPipelinesARM` rules (`dataGraph` feature, queue capability, cache/deferred-operation constraints).

**Dependencies and cross-links**
- Heavy dependency on extension and feature namespaces: `AMDX`, `QCOM`, `EXT`, `ARM`, `NV`, plus core descriptor/pipeline/format model.
- VUID text embeds many spec anchors (`Vk*` types, feature names, limit names), so consumers must preserve anchor-like references and HTML entities.
- Page routing spans at least:
  - `chapters/executiongraphs.html`
  - `chapters/VK_NV_external_compute_queue/...`
  - `chapters/VK_ARM_data_graph/graphs.html`

**Integration role**
- This data is suitable as a machine-readable validation rule source for tooling (validation layer mapping, docs generation, VUID lookup, conformance diagnostics).
- The near-duplicate command blocks imply downstream systems likely rely on stable key names (`vkCmd...`) plus VUID IDs rather than deduplicated rule templates.

**Risks / quality observations**
- High duplication across direct/indirect/count command blocks increases drift risk when spec updates land.
- Parsing risk: rule text contains HTML tags/entities and long conditional prose; naive text processing can lose meaning.
- Minor textual oddities appear (e.g., grammar artifacts like “a bound shader” duplication / “was be transitioned”), so strict NLP normalization may need cleanup rules.
- This chunk is partial (starts mid-token and ends mid-command list), so any completeness checks must be done against adjacent chunks.

**Study notes**
- Treat AMDX execution-graph dispatch as a “rule matrix”: shared base + mode-specific memory-address semantics.
- For implementation/testing, prioritize VUID clusters by failure likelihood:
  1. descriptor/pipeline binding mode mismatches,
  2. scratch memory initialization/size/alignment,
  3. indirect address alignment/usage-flag constraints,
  4. feature-gated format/operation constraints (QCOM/EXT/ARM paths).
