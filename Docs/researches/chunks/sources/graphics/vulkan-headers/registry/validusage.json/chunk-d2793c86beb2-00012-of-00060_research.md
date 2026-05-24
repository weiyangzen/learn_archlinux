### `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00012-of-00060`)

**Purpose**
- This chunk is a machine-readable slice of Vulkan Valid Usage rules: JSON entries keyed by API command/struct (for example `vkCreateSampler`, `VkSamplerCreateInfo`, `VkPipelineLayoutCreateInfo`), each carrying `vuid`, human-readable rule text, and spec `page`.

**Important symbols/configuration**
- Core schema pattern:  
  - `<API or type name>` → `core` → list of `{ vuid, text, page }`.
- Strongly represented rule families in this chunk:
  - Samplers and YCbCr conversion (`vkCreateSampler*`, `VkSampler*`).
  - Descriptor heap/buffer ecosystem (`vkWrite*DescriptorsEXT`, `VkResourceDescriptorInfoEXT`, heap bind/push-data mapping structs).
  - Descriptor set/pipeline layout limits and feature-gated behavior (`VkDescriptorSetLayoutCreateInfo`, `VkPipelineLayoutCreateInfo`, pool/set allocation structs).
- Repeated invariant classes:
  - `sType` exact value, `pNext` allowed types/uniqueness.
  - Feature/extension gates (EXT/NV/QCOM/ARM/KHR).
  - Alignment and size constraints (descriptor alignments, push offsets, heap alignments).
  - Device/property/limit caps (many `VkPhysicalDevice*Properties` and `VkPhysicalDeviceLimits` checks).

**Dependencies**
- Depends on Vulkan spec chapters referenced in `page` (`resources.html`, `samplers.html`, `descriptorheaps.html`, `descriptorsets.html`).
- Depends on Vulkan type/enum namespace consistency (`Vk*` handles, feature structs, extension enums).
- Cross-links heavily to physical-device features/properties queried elsewhere (`vkGetPhysicalDevice*`, limits structs).

**Integration role**
- Acts as authoritative validation metadata consumed by tooling (notably validation-layer style VUID reporting and spec-linked diagnostics).
- Bridges API surface + extension capability model to concrete runtime/static checks.

**Risks / sharp edges**
- High change volatility: extension-heavy sections (ARM tensor, descriptor heaps, QCOM/NV paths) are likely to churn.
- Rule density and cross-feature coupling create regression risk when feature bits or limits handling changes.
- Contains embedded HTML fragments inside `text`; consumers must treat text as markup-bearing strings.
- Chunk boundaries are partial (starts/ends mid-entry), so standalone interpretation is incomplete.

**Study notes**
- Best read by subsystem:  
  1. Sampler creation/destruction + YCbCr,  
  2. Descriptor heap write/bind/mapping,  
  3. Descriptor set/pipeline layout limits.
- Track `VUID-*` prefixes by object for fast lookup and diffing across Vulkan header/spec updates.
- For implementation work, prioritize extracting reusable validators for recurring patterns: `sType/pNext`, feature gating, alignment, and limit-budget accounting.
