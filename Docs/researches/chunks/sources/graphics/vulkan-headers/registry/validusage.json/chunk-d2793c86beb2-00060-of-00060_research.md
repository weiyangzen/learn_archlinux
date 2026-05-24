### CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00060-of-00060`)

**Purpose**
- This tail chunk is a large `validusage.json` segment encoding Vulkan valid-usage rules as structured entries (`vuid`, human-readable `text`, spec `page`).
- It captures runtime SPIR-V constraints plus extension API/struct parameter rules.

**Important symbols/configuration observed**
- Repeated schema pattern: object key (command/struct/topic) → `"core"` array of rule objects.
- Rule object fields:
  - `vuid`: stable validation ID (e.g., `VUID-RuntimeSpirv-...`).
  - `text`: normative constraint text.
  - `page`: spec anchor source (`appendices/spirvenv.html`, `appendices/extensions.html`).
- Major rule families in this chunk:
  - Cooperative matrix/vector constraints (KHR/NV/QCOM variants): type/shape/scope/sign/alignment/stage support.
  - Mesh/task shader limits: workgroup sizes, payload/shared/output memory, execution-mode call constraints.
  - Ray tracing/ray query/hit object constraints: finite/non-NaN rays, `tmin/tmax` ordering, flag exclusivity, motion requirements.
  - Storage feature gating: 8/16-bit access, float atomics, subgroup usage, `maintenance*` feature gates.
  - Descriptor/resource heap rules: descriptor alignment, mapping-source restrictions, constant-indexing requirements.
  - Tile shading and QCOM image-processing constraints.
  - ARM tensor/data-graph constraints and AMDX execution-graph payload limits.
  - NVX CUDA interop (`vkCreateCuModuleNVX`, `vkCmdCuLaunchKernelNVX`, etc.) and VALVE host descriptor mapping structs/functions.

**Dependencies**
- Strongly tied to Vulkan spec anchors and extension namespaces (`KHR`, `EXT`, `NV`, `QCOM`, `ARM`, `AMDX`, `VALVE`, `SEC`, `NVX`).
- Semantically depends on device features, limits, pipeline creation flags, execution models, and SPIR-V capabilities/execution modes.

**Integration role**
- Acts as a machine-readable source of truth for VUID-to-rule text mapping.
- Likely consumed by validation tooling/codegen/docs pipelines to emit precise diagnostics and link errors back to spec sections.

**Risks / maintenance concerns**
- Extremely high coupling to spec evolution: VUID churn, renamed features, or anchor changes can break downstream mappings.
- Long free-form `text` fields include complex conditional logic; parser/renderer bugs can mis-handle formatting or HTML entities.
- Cross-feature interactions are dense (e.g., 64-bit indexing flags + execution modes + operand type constraints), making partial updates error-prone.

**Study notes**
- Treat this chunk as “coverage-heavy tail content”: mostly advanced/extension/runtime checks rather than core object creation basics.
- For research indexing, grouping by subsystem (cooperative ops, mesh/task, ray tracing, descriptor heaps, tile shading, tensor/graph) will improve navigability more than raw VUID order.
- Preserve exact `vuid` strings during any transformation; they are the primary join key across validation messages, tests, and spec references.
