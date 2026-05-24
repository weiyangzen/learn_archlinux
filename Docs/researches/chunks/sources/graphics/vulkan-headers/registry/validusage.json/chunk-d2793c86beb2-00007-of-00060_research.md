## CHUNK: `sources/graphics/vulkan-headers/registry/validusage.json` (bytes `1572864-1835008`)

### Purpose
This chunk is part of Vulkan’s machine-readable **valid usage database**: a JSON map from API symbol names (commands/structs) to arrays of VUID rules (`vuid`, `text`, `page`). It captures normative constraints used by validation tooling and spec linkage.

### Important symbols/configuration in this chunk
- Cooperative matrix/vector APIs:
  - `vkGetPhysicalDeviceCooperativeMatrix*` (`NV`, `KHR`) property enumeration patterns.
  - `vkConvertCooperativeVectorMatrixNV` and `vkCmdConvertCooperativeVectorMatrixNV` with strict size, alignment (64-byte), overlap, and component/layout constraints.
- Validation cache lifecycle (`EXT`):
  - `vkCreateValidationCacheEXT`, `vkMergeValidationCachesEXT`, `vkGetValidationCacheDataEXT`, `vkDestroyValidationCacheEXT`.
- CUDA interop lifecycle (`NV`):
  - `vkCreateCudaModuleNV`, `vkCreateCudaFunctionNV`, destroy/get-cache commands and create-info constraints (`dataSize`, UTF-8 names, parent device).
- ARM shader instrumentation lifecycle:
  - enumerate metrics, create/destroy instrumentation, begin/end command buffer scopes, get/clear values.
- Pipeline-heavy section:
  - `vkCreateComputePipelines`, `VkComputePipelineCreateInfo`.
  - `VkPipelineShaderStageCreateInfo`, `VkPipelineShaderStageRequiredSubgroupSizeCreateInfo`.
  - `vkCreateGraphicsPipelines`, large part of `VkGraphicsPipelineCreateInfo`.
  - `VkPipelineRobustnessCreateInfo`, module identifier (`EXT`), indirect buffer info (`NV`), update command (`vkCmdUpdatePipelineIndirectBufferNV`).
- Configuration pattern highlights:
  - Repeated `sType` exact-match and `pNext` allowlist/uniqueness rules.
  - Feature-gated flags and extension-gated dynamic states.
  - Limits-driven checks (`max*`, `min*`, subgroup/workgroup, sampler/descriptor heap caps).

### Dependencies and cross-links
- Strong dependency on Vulkan core types/handles (`VkDevice`, `VkPhysicalDevice`, `VkPipeline*`, `VkCommandBuffer`).
- Cross-references to spec chapters via `"page"` (`chapters/shaders.html`, `chapters/pipelines.html`).
- Many rules depend on:
  - Feature structs/booleans (e.g., `pipelineRobustness`, `dynamicRendering`, `descriptorHeap`, `shader64BitIndexing`).
  - Device limits (`VkPhysicalDeviceLimits` and extension limits).
  - Extension-specific enums/structs (`NV`, `EXT`, `KHR`, `ARM`, `HUAWEI`, `AMDX`).

### Integration role
This chunk is a central validation knowledge source for shader/pipeline domains and vendor extensions. Tooling can key by API symbol, then emit/diagnose exact VUIDs during parameter, state, and feature/limit validation.

### Risks
- High complexity and high churn area: pipeline VUIDs are dense and extension-sensitive.
- Easy to mis-handle `pNext` logic (allowed struct sets, uniqueness, feature-conditioned alternatives).
- Parsing risk: `text` includes HTML fragments and lists, not plain text.
- Frequent pointer/count dual-call idioms and parent-handle rules can cause subtle false positives if validator state tracking is incomplete.
- This is a partial chunk (starts/ends mid-file), so full schema/context must be confirmed elsewhere.

### Study notes
- Build a taxonomy first: lifecycle APIs, pipeline creation, shader stage constraints, feature/limit gates.
- Prioritize recurring rule families:
  - `sType/pNext`
  - feature-enabled flag legality
  - dynamic-state vs static-state mutual constraints
  - parent/common-parent handle provenance
- For pipeline analysis, track compute and graphics in parallel; many constraint patterns mirror each other.
- Keep vendor-extension paths (`NV/EXT/ARM/HUAWEI/AMDX`) isolated in notes to reduce cognitive load.
