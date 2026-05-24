## CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (bytes 0–262144, partial)

### Purpose
This chunk is a machine-readable **Valid Usage** rule database for Vulkan (API `1.4.352`, schema `2`), mapping Vulkan commands/structs to normative constraints (`VUID`, human text, spec page). It is a primary input for validation tooling and documentation cross-linking.

### Important Symbols / Configuration
- Top-level metadata:
  - `version info.schema version = 2`
  - `version info.api version = "1.4.352"`
  - source provenance includes git commit/date.
- Main payload:
  - `validation` object keyed by API symbol name (e.g., `vkCreateInstance`, `VkDeviceCreateInfo`).
  - Each symbol has `core` array entries with:
    - `vuid` (stable rule identifier)
    - `text` (normative “must” rule, HTML-linked)
    - `page` (spec chapter path such as `chapters/initialization.html`).
- In this partial, high-density rule areas include:
  - instance/device creation (`vkCreateInstance`, `vkCreateDevice`)
  - large `pNext` allowlists + `sType` uniqueness constraints
  - queue/submit synchronization (`vkQueueSubmit`, `vkQueueSubmit2`, `VkSubmitInfo`, `VkSubmitInfo2`)
  - command buffer lifecycle and inheritance (`vkBeginCommandBuffer`, `vkEndCommandBuffer`, inheritance structs).

### Dependencies
- Strongly coupled to Vulkan spec structure and anchors (`#Vk...`, `#vk...`, `chapters/...html`).
- Encodes extension/feature interactions (e.g., `VK_EXT_*`, `VK_KHR_*`, feature booleans).
- Consumers depend on exact symbol names and VUID strings for diagnostics and tests.

### Integration Role
- Acts as a canonical validation-rule data source for generated validation logic and error reporting.
- Enables tooling to map runtime/API misuse to precise spec-backed VUID messages.
- Supports consistency checks across core + extension behavior via explicit cross-feature constraints.

### Risks
- **Chunk is incomplete** (ends mid-entry at `VkD3D12FenceSubmitInfoKHR`), so local parsing of this excerpt alone is unsafe.
- Rule volatility across Vulkan revisions can cause downstream mismatch if consumers assume fixed VUID sets.
- Very large allowlists (`pNext` legal types) are brittle for manual maintenance and easy to desync from spec updates.
- HTML-rich `text` fields require careful handling if consumers expect plain text.

### Study Notes
- Treat this as generated/authoritative data, not hand-edited source.
- For analysis, index by:
  - symbol → VUIDs
  - chapter (`page`)
  - rule class (`sType`, `pNext`, feature gating, parent/child handle ownership, queue sync).
- High-value learning path in this chunk:
  1. `VkInstanceCreateInfo` / `VkDeviceCreateInfo` dependency rules,
  2. command buffer state machine VUIDs,
  3. `vkQueueSubmit` vs `vkQueueSubmit2` synchronization differences.
