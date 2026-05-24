### File: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00018-of-00060`)

**Purpose**
- This chunk is a data slice of Vulkan valid-usage rules: each API/struct key maps to `core` rule arrays containing `vuid`, human-readable `text`, and `page` (`chapters/drawing.html`).
- It encodes machine-consumable conformance/validation constraints, not executable logic.

**Important symbols/configuration in this chunk**
- Command/struct keys covered heavily here:
  - `vkCmdSetPrimitiveRestartIndexEXT`, `vkCmdSetPrimitiveTopology`
  - `vkCmdBindIndexBuffer3KHR`, `VkBindIndexBuffer3InfoKHR`
  - `vkCmdBindIndexBuffer2`, `vkCmdBindIndexBuffer`
  - Large `vkCmdDraw` block (many hundreds of VUID conditions)
- Repeated baseline constraints:
  - `commandBuffer` validity/recording state
  - command pool must support `VK_QUEUE_GRAPHICS_BIT`
  - must be outside video coding scope
- Major feature/extension gates appearing:
  - `extendedDynamicState`, `shaderObject`, `maintenance6`, `indexTypeUint8`, `nullDescriptor`
  - Dynamic rendering compatibility gates (`dynamicRenderingUnusedAttachments`, `vkCmdBeginRendering` constraints)
  - Robustness/descriptor pathways (`robustBufferAccess*`, descriptor buffers/heaps, push-address/indirect mappings)
  - Vendor/extension-heavy rules: `QCOM`, `NV`, `EXT`, `ARM`, `ANDROID`, `KHR`.

**Dependencies**
- Strong semantic dependency on Vulkan spec concepts and symbols referenced in text (`Vk*` types, features, limits, extensions, SPIR-V ops).
- `page: "chapters/drawing.html"` indicates linkage to drawing chapter source in the spec build/doc pipeline.
- Consumers likely include validation tooling and VUID-indexed diagnostics.

**Integration role**
- Serves as canonical rule payload for draw/index-binding validation domains.
- `vuid` identifiers provide stable keys for error reporting, test expectations, and traceability from runtime validation to spec clauses.

**Risks / maintenance concerns**
- High complexity and duplication in `vkCmdDraw` rules increases risk of drift/inconsistency across related dynamic-state VUIDs.
- Mixed legacy + modern paths (pipelines vs shader objects, descriptor sets vs descriptor buffers/heaps, render pass vs dynamic rendering) create combinatorial edge cases.
- Rule text includes embedded HTML and long conditional prose; downstream parsers/renderers must handle markup safely.
- This chunk is partial (starts mid-token, ends truncated at `dynamicRenderingUnusedA`), so any local interpretation is incomplete by definition.

**Study notes**
- Best way to study this area is by buckets:
  - Index binding rules (`vkCmdBindIndexBuffer*`, `VkBindIndexBuffer3InfoKHR`) for address/usage/alignment/feature checks.
  - `vkCmdDraw` descriptor validity + resource format/layout compatibility.
  - Dynamic state “must have called `vkCmdSet*`” prerequisites.
  - Dynamic rendering/pipeline compatibility and attachment-format/sample-count matching.
- For audits, track repeated VUID patterns and verify feature-gated variants (pipeline path vs shader-object path) stay synchronized.
