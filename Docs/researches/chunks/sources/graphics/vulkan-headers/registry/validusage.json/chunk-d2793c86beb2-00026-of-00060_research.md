### Chunk `chunk-d2793c86beb2-00026-of-00060` — `sources/graphics/vulkan-headers/registry/validusage.json`

**Purpose**
- This slice is a dense segment of Vulkan Valid Usage metadata: mostly `vkCmdDrawIndirectCount` VUID rules, then the start of `vkCmdDrawIndexedIndirect2KHR`.
- It encodes normative constraints as machine-readable records (`vuid`, human-readable `text`, spec `page` link target).

**Important symbols / structure**
- Command-keyed object entries: e.g. `"vkCmdDrawIndirectCount"`, then `"vkCmdDrawIndexedIndirect2KHR"`.
- Per-rule fields:
  - `vuid`: stable identifier (e.g. `VUID-vkCmdDrawIndirectCount-...`).
  - `text`: full condition/requirement statement.
  - `page`: spec location (`chapters/drawing.html` in this chunk).
- Rule patterns heavily reference:
  - Dynamic states (`vkCmdSet*` prerequisites and invalidation lifetime).
  - Feature/limit gates (`robustBufferAccess*`, `dynamicRenderingUnusedAttachments`, `multiviewPerViewViewports`, etc.).
  - Extension-specific paths (`VK_EXT_*`, `VK_NV_*`, `VK_QCOM_*`, `VK_ARM_*`, Android external format/custom resolve paths).

**Dependencies and configuration surface**
- Strong dependency on Vulkan feature bits, limits, and extension enablement at runtime/device creation.
- Depends on shader model choice (pipeline vs shader object path) and descriptor model (classic sets vs descriptor heaps/mappings).
- Ties directly to SPIR-V interface/ExecutionMode constraints (input/output compatibility, tessellation mode consistency, attachment reads/writes).
- Indirect draw memory contract dependencies: buffer usage flags, offsets/stride alignment, max counts, command buffer state/scope.

**Integration role**
- Serves as authoritative validation-rule data likely consumed by generated validation logic and/or doc tooling.
- Bridges prose spec requirements to executable checks and user-facing error IDs (VUIDs).
- Provides traceability from runtime validation failure back to exact spec clause.

**Risks / maintenance concerns**
- High combinatorial complexity: many mutually conditional rules can overlap (feature + extension + dynamic state + shader-object/pipeline mode).
- Easy to regress with spec evolution (renumbered/added VUIDs, new extensions, changed condition wording).
- Data consistency risks in generated consumers: command-specific rule partitioning, condition parsing assumptions, and stale mapping of `vuid -> check`.
- This chunk is partial; ends mid-rule (`...descriptor count for the identified b`), so interpretation must avoid assuming completion.

**Study notes**
- Useful mental grouping for this chunk:
  1. Descriptor heaps/mappings and device-address validity/alignment.
  2. Dynamic-state “must have called `vkCmdSet*`” preconditions.
  3. Dynamic rendering compatibility (attachment formats/counts, custom resolve, external format downsample).
  4. Shader object binding invariants (stage combinations, linked-stage constraints, independent sets flags).
  5. Indirect draw buffer/countBuffer hard requirements (usage, bounds, alignment, feature enable).
- If reviewing related codegen/validation paths, prioritize cross-checking `vkCmdDrawIndirectCount` due to breadth and extension-heavy rule density.
