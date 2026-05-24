### CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00044-of-00060`)

- **Purpose**
  - This chunk is a large block of Vulkan **Valid Usage** records: `vuid` + normative `text` + spec `page`.
  - It codifies API/struct constraints for validation tooling and spec cross-linking (not executable logic).

- **Important symbols/configuration in this chunk**
  - Record shape: `{"vuid","text","page"}` under per-command/per-struct keys.
  - Heavy coverage of:
    - Vertex input and binding APIs: `VkPipelineVertexInputStateCreateInfo`, `vkCmdSetVertexInputEXT`, `vkCmdBindVertexBuffers*`.
    - Transform feedback flows: bind/begin/end (`*TransformFeedback*EXT`, `*2EXT`) and related info structs.
    - Viewport/scissor/rasterization dynamic state commands (`vkCmdSetViewport*`, `vkCmdSetScissor*`, `vkCmdSetCullMode`, `vkCmdSetPolygonModeEXT`, etc.).
    - Fragment shading rate and shading-rate-image paths (`vkCmdSetFragmentShadingRateKHR`, `vkCmdSetFragmentShadingRateEnumNV`, `vkCmdBindShadingRateImageNV`).
    - Conservative rasterization, line rasterization, depth bias, discard rectangles.
  - Normative anchors repeatedly reference feature bits, limits, and extension gates (`shaderObject`, `extendedDynamicState*`, `multiViewport`, `transformFeedback`, `depthClipControl`, etc.).

- **Dependencies / gating patterns**
  - **Feature gating** is dominant: many commands require at least one feature or API-version path.
  - **Extension-specific constraints** are frequent (`VK_EXT_*`, `VK_NV_*`, `VK_KHR_*`, `VK_HUAWEI_*`).
  - **Device limit coupling** appears throughout (`maxViewports`, `maxVertexInputBindings`, `maxTransformFeedbackBuffers`, etc.).
  - **Command buffer lifecycle constraints** are repeated: valid handle, recording state, graphics-capable pool, outside video coding scope.
  - **Cross-object compatibility** checks: common parent `VkDevice`, buffer/image usage flags, matching formats/sample counts/layouts.

- **Integration role**
  - Serves as machine-readable source material for:
    - Validation rule generation/enforcement (by VUID).
    - Spec page linkage (`chapters/fxvertex.html`, `vertexpostproc.html`, `primsrast.html`, `fragops.html`, `drawing.html`).
    - API conformance messaging keyed by stable VUID identifiers.

- **Risks / pitfalls**
  - Chunk begins/ends mid-entry; local parsing without full-file context can break.
  - Dense extension/feature combinatorics increase risk of misapplying rules if consumers ignore gating clauses.
  - Similar command families (`*EXT`, `*KHR`, legacy variants) have near-duplicate but not identical constraints.
  - Text contains embedded HTML and escaped entities; naive plain-text processing can lose semantics.
  - Duplicate-looking VUID themes across commands are intentional; dedup logic must stay command-scoped.

- **Study notes**
  - Best way to read this region is by **state domain**:
    1. Vertex input/binding
    2. Transform feedback
    3. Viewport/scissor
    4. Rasterization/line/depth bias
    5. Fragment shading rate
    6. Discard rectangle
  - Track each rule as: **(feature/extension precondition) + (numeric/usage/layout constraint) + (CB state constraints)**.
  - For tooling, index by `vuid` plus owning command/struct key; do not rely on text matching alone.
