## CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00058-of-00060)

### Purpose
This chunk captures `core` valid-usage rules (VUID → human-readable constraint text) for:
- New `VK_ARM_data_graph` / `QCOM` data-graph APIs (pipeline creation, sessions, memory binding, dispatch, optical flow, engine queries).
- A long tail of feature/property structs where the primary rule is correct `sType` in `pNext` chains.

### Important Symbols / Configuration
- High-density Data Graph objects and commands:
  - `vkCreateDataGraphPipelinesARM`, `VkDataGraphPipelineCreateInfoARM`
  - `VkDataGraphPipelineShaderModuleCreateInfoARM`, `...Identifier...`, `...BuiltinModel...`, `...SingleNode...`, `...OpticalFlow...`
  - `vkCreateDataGraphPipelineSessionARM`, `vkGet...BindPointRequirementsARM`, `vkGet...MemoryRequirementsARM`, `vkBind...SessionMemoryARM`, `vkCmdDispatchDataGraphARM`
- Strong `pNext`/`sType` discipline:
  - “one-and-only-one” alternative structs in `pNext`
  - `sType` uniqueness across chains
  - explicit allowed extension-struct sets per chain
- Feature-gated flags/behavior:
  - `dataGraph*`, `pipelineCreationCacheControl`, `pipelineProtectedAccess`, `protectedMemory`, `unifiedImageLayouts`, descriptor-buffer mode, etc.
- Dispatch consistency constraints:
  - Bound pipeline must match session’s pipeline
  - Descriptor-set path vs descriptor-buffer path must match pipeline creation flags
  - Queue family capabilities and optical-flow node/type coherence are enforced

### Dependencies
- Depends on Vulkan spec chapter anchors (`chapters/VK_ARM_data_graph/graphs.html`, `features.html`, `limits.html`, `extensions.html`).
- Cross-references many Vulkan core and extension structs/enums/features.
- Implicitly consumed by Vulkan validation logic/tooling generated from `validusage.json`.

### Integration Role
- This is validation-source metadata, not runtime logic.
- It drives rule generation/checking in validation layers and documentation tooling.
- The Data Graph section forms an end-to-end validation workflow: enumerate capabilities → create pipeline/session → query requirements → bind memory/resources → dispatch with matching pipeline/descriptor model.

### Risks / Fragility
- Easy-to-break workflow ordering (especially session bind-point and memory requirement preconditions).
- High risk of feature-flag mismatch (descriptor buffer, protected memory, optical flow options, neural stats permissions).
- `pNext` combinatorics are complex; wrong chain composition or duplicate `sType` can trigger multiple VUID failures.
- Foreign processing-engine rules add export-handle-type constraints that are easy to overlook.
- Chunk ends mid-entry (`VkPhysicalDeviceRobustnes...`), so this view is partial.

### Study Notes
- Best way to digest: group by lifecycle, not alphabetically:
  1. Pipeline creation (`VkDataGraphPipelineCreateInfoARM` + `pNext` variants)
  2. Session creation and capability queries
  3. Memory requirements/binding invariants
  4. Dispatch-time invariants (pipeline identity, descriptor mode, protection, engine compatibility)
- Separate “semantic” VUIDs (feature/ordering/resource correctness) from repetitive structural VUIDs (`sType`, pointer validity, array lengths) to reduce cognitive load.

