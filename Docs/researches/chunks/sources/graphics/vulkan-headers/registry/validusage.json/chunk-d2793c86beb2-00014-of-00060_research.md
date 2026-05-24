## CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00014-of-00060`)

### Purpose
This chunk is part of Vulkan’s machine-readable **Valid Usage** registry (VUID rules). It maps API commands, structs, and SPIR-V decorations to explicit constraints used by validation layers, spec tooling, and downstream bindings/docs generation.

### Important symbols / configuration in this chunk
- **Dynamic rendering local read** rules:
  - `vkCmdSetRenderingAttachmentLocations`, `VkRenderingAttachmentLocationInfo`
  - `vkCmdSetRenderingInputAttachmentIndices`, `VkRenderingInputAttachmentIndexInfo`
  - Strong coupling to `dynamicRenderingLocalRead`, `maxColorAttachments`, `maxPerStageDescriptorInputAttachments`, and active render-pass state.
- **SPIR-V decoration validity blocks** (large portion):
  - Built-in/decorations like `BaryCoord*`, `FragCoord`, `PrimitiveId`, `ViewportIndex`, `WorkgroupId`, `LaunchIdKHR`, ray tracing built-ins, mesh/task built-ins, vendor-specific (`HUAWEI`, `QCOM`, `AMDX`, `ARM`, `NV`).
  - Repeated pattern: allowed execution models, storage class requirements (`Input`/`Output`), type/shape constraints, sometimes feature gating and array-size coupling (`OutputPrimitivesEXT`, `PerPrimitiveEXT`).
- **Query subsystem rules**:
  - `vkCreateQueryPool`, `VkQueryPoolCreateInfo`, `VkQueryPoolPerformanceCreateInfoKHR`
  - `vkCmdResetQueryPool` / `vkResetQueryPool`
  - `vkCmdBeginQuery` / `vkCmdBeginQueryIndexedEXT` / `vkCmdEndQuery` / `vkCmdEndQueryIndexedEXT`
  - `vkGetQueryPoolResults`
  - `vkCmdCopyQueryPoolResultsToMemoryKHR` (chunk ends mid-entry)

### Dependencies
- Heavy dependence on Vulkan feature bits/properties: e.g. `pipelineStatisticsQuery`, `hostQueryReset`, `meshShaderQueries`, `primitivesGeneratedQuery`, `performanceCounterQueryPools`, video encode/decode features.
- Depends on queue-family capabilities (`GRAPHICS`, `COMPUTE`, `VIDEO_*`, etc.) and command-buffer state machine constraints.
- Cross-links to many struct types in `pNext` chains and extension-specific behavior.

### Integration role
- Serves as a normative data source for:
  - runtime validation error mapping (`VUID-*`)
  - generated spec pages (`page` paths like `chapters/interfaces.html`, `chapters/queries.html`)
  - ecosystem tools that need deterministic validity logic without hand-parsing prose spec text.

### Risks
- **High complexity/fragility**: many near-duplicate rules differ by small conditions (feature bit, execution model, query type), easy to misapply in custom tooling.
- **Extension churn risk**: vendor/extension-specific VUIDs can change between header/spec revisions.
- **Partial-chunk caution**: this excerpt starts/ends mid-object; do not infer full rule coverage from this slice alone.

### Study notes
- Best read by theme, not linearly:
  1. Dynamic rendering local-read constraints.
  2. SPIR-V decoration matrix (execution model × storage class × type).
  3. Query lifecycle/state rules (create → reset → begin/end → results/copy).
- For implementation/testing, focus on VUID families (`0943x`, `070xx`, `10xxx`, etc.) to build targeted validation cases.
