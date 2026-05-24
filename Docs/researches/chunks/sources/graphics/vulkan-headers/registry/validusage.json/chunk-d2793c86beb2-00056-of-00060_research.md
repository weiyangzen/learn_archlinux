## `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00056-of-00060`)

### Purpose
This chunk is a machine-readable slice of Vulkan Valid Usage rules (`vuid` + human text + spec page) focused on advanced media/compute paths. It encodes validation logic that tooling/layers can map to concrete API misuse diagnostics.

### Important symbols/configuration in this chunk
- High-density rules for `vkCmdEncodeVideoKHR`:
  - Session/profile compatibility, protected/unprotected resource constraints, layout requirements, query behavior, DPB/reference-slot consistency.
  - Feature/capability-gated behavior (`unifiedImageLayoutsVideo`, intra-refresh, quantization/emphasis map flags, rate-control mode interactions).
  - Codec-specific branches for H.264, H.265, and AV1 (`VkVideoEncode*PictureInfoKHR`, `*DpbSlotInfoKHR`, `*CapabilitiesKHR`).
- Struct-level VUs for encode objects:
  - `VkVideoEncodeInfoKHR`, `VkVideoEncodeRateControlInfoKHR`, `VkVideoEncodeRateControlLayerInfoKHR`, quantization-map and session-parameter structs.
  - Frequent invariants: `sType` correctness, `pNext` allowed-types/uniqueness, pointer validity, count/array consistency.
- NV Optical Flow section:
  - `vkGetPhysicalDeviceOpticalFlowImageFormatsNV`, `vkCreate/DestroyOpticalFlowSessionNV`, `vkBindOpticalFlowSessionImageNV`, `vkCmdOpticalFlowExecuteNV`.
  - Capability/property-constrained format/grid/flag checks via `VkPhysicalDeviceOpticalFlowPropertiesNV`.
- AMDX Execution Graph section:
  - `vkCreateExecutionGraphPipelinesAMDX`, `VkExecutionGraphPipelineCreateInfoAMDX`, node/scratch query/init APIs.
  - Heavy feature-flag and pipeline-flag compatibility rules (derivatives, descriptor-heap mode, shader enqueue features, library/layout consistency).

### Dependencies and integration role
- Depends on Vulkan spec chapters referenced in `page` fields:
  - `chapters/videocoding.html`
  - `chapters/VK_NV_optical_flow/optical_flow.html`
  - `chapters/executiongraphs.html`
- Depends semantically on extension feature/capability structs queried at runtime (many rules tie flags to `vkGetPhysicalDeviceVideoCapabilitiesKHR` or extension properties).
- Integration role: authoritative rule source for validation-layer behavior, codegen, and VUID-indexed error reporting.

### Risks / gotchas
- Extremely conditional rules across multiple structs/chains make manual implementations error-prone.
- Many constraints are cross-object and stateful (bound session parameters, active rate-control mode, query pool profile identity).
- Text includes HTML fragments/equation snippets; consumers must parse safely without losing semantics.
- Chunk ends mid-entry (`vkCmdInitializeGraphScratchMemoryAMDX`), so this is not a complete view of that command’s rules.

### Study notes
- Best read as rule families:
  1. Command-scoped encode preconditions (`vkCmdEncodeVideoKHR`).
  2. Codec-specific payload/ref-list/QP constraints (H.264/H.265/AV1).
  3. Rate-control layering and capability gates.
  4. Optical flow session lifecycle/format-grid constraints.
  5. Execution-graph pipeline creation/linking/feature constraints.
- For implementation audits, track each VUID by:
  - Trigger condition (feature/flag/capability),
  - Required invariant,
  - Target object/field,
  - Origin chapter (for spec cross-check).
