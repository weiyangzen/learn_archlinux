### `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00047-of-00060`)

**Purpose**
- This chunk is a declarative valid-usage rule block: API command/struct names map to `core` arrays of `{vuid, text, page}` constraints.
- It captures normative Vulkan requirements used for validation and spec traceability.

**Key symbols/configuration present**
- High-volume rule sets for:
  - `vkCmdSubpassShadingHUAWEI`
  - `vkCmdExecuteGeneratedCommandsNV`
  - Device-generated commands objects/APIs (`vkCreateIndirectCommandsLayoutEXT/NV`, `VkIndirectCommandsLayoutCreateInfoEXT/NV`, `vkCreateIndirectExecutionSetEXT`, update/destroy/write calls, memory requirement queries).
  - CUDA/NV and ARM scheduling commands (`vkCmdCudaLaunchKernelNV`, `VkCudaLaunchInfoNV`, `vkCmdSetComputeOccupancyPriorityNV`, `vkCmdSetDispatchParametersARM`).
- Strong feature/extension gating via VUIDs:
  - `VK_EXT_descriptor_buffer`, descriptor heap mapping sources, indirect execution sets.
  - Vendor-specific paths (`QCOM`, `NV`, `HUAWEI`, `ARM`) and advanced features (ray tracing, micromap, tensor ARM, cubic filtering variants).
- Structural pattern: command/struct key -> `core` VUID list -> spec chapter link (`dispatch.html`, `generatedcommands.html`).

**Dependencies and cross-links**
- Depends on Vulkan spec anchors embedded in `text` (`#features-*`, `#limits-*`, `#Vk*` types, SPIR-V op anchors).
- Depends on extension feature state and device limits queried at runtime (`VkPhysicalDevice*Properties*`, `VkPhysicalDevice*Features*`).
- Uses HTML-encoded markup/entities in rule text (e.g., `&#8217;`, `<code>`, `<a href=...>`), so downstream consumers must handle mixed JSON+HTML content.

**Integration role**
- Likely input to validation-layer/spec tooling that:
  - Associates runtime checks with stable VUID IDs.
  - Generates/links diagnostics to exact spec clauses (`page` + anchor-rich `text`).
- This chunk specifically contributes dense coverage for:
  - Descriptor validity/residency/layout compatibility.
  - Shader/pipeline compatibility and robustness constraints.
  - Indirect/device-generated command layout/token correctness and update safety.

**Risks / maintenance concerns**
- Very high duplication of rule families across commands (notably `vkCmdSubpassShadingHUAWEI` vs `vkCmdExecuteGeneratedCommandsNV`), increasing drift risk during spec updates.
- Heavy vendor-extension interleaving makes correctness sensitive to feature-flag interpretation.
- Long, anchor-rich prose in JSON increases parsing/rendering fragility for custom tooling.
- Ordering-sensitive token/layout constraints (e.g., “first token”, “last token”, uniqueness) are easy to regress in code generators.

**Study notes**
- Best studied in clusters:
  1. Descriptor model rules (set binding vs descriptor buffer vs descriptor heap mappings).
  2. Image/sampler/SPIR-V type compatibility and format-feature gating.
  3. Device-generated command layout/token invariants (EXT vs NV differences).
  4. Indirect execution set lifecycle/update safety constraints.
- For implementation work, track by VUID prefix (`VUID-vkCmd...`, `VUID-VkIndirect...`) and chapter (`dispatch` vs `generatedcommands`) to avoid mixing runtime domains.
