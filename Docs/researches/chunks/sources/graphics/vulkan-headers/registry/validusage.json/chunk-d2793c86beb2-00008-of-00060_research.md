## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00008-of-00060)

### Purpose
This chunk is a dense segment of Vulkan Valid Usage IDs (VUIDs) focused on pipeline-related correctness rules. It encodes machine-readable validation constraints (condition + required behavior) that downstream tooling can map to spec text and runtime validation errors.

### Important Symbols / Configuration in This Chunk
- `VkGraphicsPipelineCreateInfo` rules dominate early chunk content.
- Heavy coverage of:
  - Dynamic rendering vs `renderPass` compatibility (`VK_NULL_HANDLE` paths).
  - Graphics pipeline library composition via `VkGraphicsPipelineLibraryCreateInfoEXT` and `VkPipelineLibraryCreateInfoKHR`.
  - Feature-gated dynamic states, especially many `extendedDynamicState3*` gates.
  - Layout/set compatibility constraints, including `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`.
  - Multiview/viewMask constraints and stage restrictions.
  - External format resolve constraints (`VkExternalFormatANDROID`, sample/blend/shading-rate restrictions).
- Ray tracing section includes:
  - `vkCreateRayTracingPipelinesKHR` and `vkCreateRayTracingPipelinesNV`.
  - `VkRayTracingPipelineCreateInfoKHR/NV`, group structs, and shader-handle query commands.
  - Flags/feature gates for micromaps, descriptor heap mode, protected access, capture/replay, library linking.
- Pipeline cache lifecycle section begins:
  - `vkCreatePipelineCache`, `VkPipelineCacheCreateInfo`, `vkMergePipelineCaches`, `vkGetPipelineCacheData`.
  - Synchronization and header-version restrictions.

### Dependencies and Cross-References
- Cross-structure coupling is explicit through VUID text:
  - `VkPipelineRenderingCreateInfo`, `VkCustomResolveCreateInfoEXT`, `VkAttachmentSampleCountInfo*`.
  - `VkPipelineCreateFlags2CreateInfoKHR` bits affect layout-nullability and library compatibility.
  - Feature toggles from physical device features (e.g., `dynamicRenderingLocalRead`, `pipelineCreationCacheControl`, `micromap`, `extendedDynamicState3*`).
- Many rules depend on shader interface semantics (stage participation, execution modes, built-ins), not just struct field values.

### Integration Role
- Acts as normative data driving:
  - Validation layer message mapping (`vuid` keys),
  - Spec tooling consistency checks,
  - Potential codegen/lookup tables for API parameter/state validation.
- The chunk links graphics pipeline, ray tracing pipeline, and cache management rules in one continuous registry stream, reflecting centralized validation metadata rather than per-module code.

### Risks / Maintenance Concerns
- High combinatorial complexity (feature bits × flags × library subsets × dynamic state presence) increases regression risk in validators.
- Near-duplicate KHR/NV ray tracing rule sets can drift semantically.
- Textual conditions are precise but brittle for naive parsing; implementations should rely on VUID identity, not keyword heuristics.
- Some constraints are cross-object and temporal (creation-time consistency across linked libraries/caches), requiring stateful validation context.

### Study Notes
- Treat `VkGraphicsPipelineCreateInfo` VUIDs here as a “compatibility matrix” between:
  - state subsets,
  - dynamic/static state ownership,
  - linked library contracts,
  - render-pass vs dynamic-rendering modes.
- For ray tracing, separate concerns into:
  - creation preconditions,
  - feature/flag legality,
  - library compatibility,
  - post-creation handle query constraints.
- For cache APIs, note synchronization and data provenance rules as part of pipeline reproducibility behavior.
