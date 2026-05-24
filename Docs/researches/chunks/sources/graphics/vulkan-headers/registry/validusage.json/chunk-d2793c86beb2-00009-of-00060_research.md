## `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00009-of-00060`)

### Purpose
This chunk is a dense slice of Vulkan Valid Usage IDs (VUIDs): machine-readable validation rules tied to spec chapters (`pipelines.html`, `memory.html`, then `resources.html`). It encodes preconditions for API calls and struct fields.

### Important symbols / configuration patterns
- `vuid`, `text`, `page` triplets are the core schema.
- Heavy coverage of pipeline and memory domains:
  - Pipeline cache/binary lifecycle (`vkGetPipelineCacheData`, `vkCreatePipelineBinariesKHR`, `vkDestroyPipelineBinaryKHR`, `vkReleaseCapturedPipelineDataKHR`)
  - Pipeline binding/executable introspection (`vkCmdBindPipeline`, `vkGetPipelineExecutable*KHR`)
  - Memory allocation/import/export/mapping (`vkAllocateMemory`, `VkMemoryAllocateInfo`, `vkMapMemory`, `vkMapMemory2`, `vkUnmapMemory2`)
- Repeated invariants:
  - `sType` must match exact enum.
  - `pNext` allowed-type whitelist and `sType` uniqueness.
  - Parent/ownership constraints (handle must come from same `VkDevice`).
  - Feature-gated rules (`pipelineExecutableInfo`, `bufferDeviceAddress*`, `memoryMapPlaced`, etc.).
  - External handle type compatibility (Win32, FD, Android AHB, QNX Screen, Zircon, Metal).

### Dependencies and integration role
- Depends on Vulkan spec anchors/types/extensions (KHR/EXT/NV/AMD/QCOM/ARM/HUAWEI/FUCHSIA/QNX).
- Acts as canonical input for validation tooling/codegen (e.g., mapping runtime errors to stable VUIDs and spec pages).

### Risks in this area
- High combinatorial complexity across platform-specific external memory paths.
- Rule overlap/near-duplication across legacy/new APIs (`vkMapMemory` vs `vkMapMemory2`) risks inconsistent enforcement.
- Textual rules are long and nuanced; parsers relying on string patterns are brittle.
- Extension churn can invalidate assumptions quickly.

### Study notes
- Treat this as a rule graph by topic: pipeline lifecycle, bind-time constraints, memory import/export, host mapping.
- Track “gating triad” per rule: feature bit, handle type, `pNext` structure presence.
- Pay attention to alignment/range constraints (`nonCoherentAtomSize`, placed-map alignment), which commonly cause subtle bugs.
- Chunk ends mid-`VkBufferCreateInfo`, so buffer-creation constraints are incomplete in this slice.
