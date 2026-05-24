### CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00053-of-00060)

**Purpose**
This chunk is a dense slice of Vulkan Valid Usage rules (`vuid` + human text + spec page) covering ray tracing acceleration structures, micromaps, and ray dispatch commands. It acts as machine-readable validation policy input for tooling/layers/docs.

**Important symbols/configuration**
- Top-level keys are API commands/structs, e.g. `vkBuildAccelerationStructuresKHR`, `vkCopyAccelerationStructureKHR`, `vkCmdBuildMicromapsEXT`, `vkCmdTraceRaysKHR`, `vkCmdTraceRaysIndirectKHR`, and related `Vk*Info*` structs.
- Each rule entry uses:
  - `vuid`: stable validation ID (e.g. `VUID-vkCmdTraceRaysKHR-...`)
  - `text`: normative “must”/“must not” constraint
  - `page`: spec chapter path (`chapters/accelstructures.html`, `chapters/.../micromaps.html`, `chapters/raytracing.html`)
- Strong recurring constraint families:
  - Feature gating (`accelerationStructureHostCommands`, `micromap`, `micromapHostCommands`, etc.)
  - Memory binding/visibility (`host-visible`, non-multi-instance allocations)
  - Address validity/alignment (16-byte host pointers, 256-byte device addresses, scratch alignment limits)
  - Non-overlap requirements for destination/scratch regions
  - Descriptor/pipeline/layout compatibility and robustness rules
  - Shader Binding Table alignment/usage for `vkCmdTraceRaysKHR`

**Dependencies**
- Depends on many Vulkan KHR/EXT/NV/HUAWEI/QCOM/ARM feature and extension concepts (micromaps, descriptor buffer/heap mapping, tensor descriptors, invocation mask, cubic filtering, block matching).
- Cross-references many struct/property limits from physical-device properties and feature structs.
- Implies consumers must resolve links between command VUIDs and feature/property enablement state.

**Integration role**
- This data feeds validation ecosystems (e.g., runtime checks, conformance-oriented diagnostics, doc generation).
- The chunk shows mirrored host/device command pairs with parallel rule sets, useful for generators that share rule logic with command-specific deltas.
- `page` anchors provide traceability from tooling errors to spec chapters.

**Risks / quality flags**
- High complexity and repetition increase parser/modeling risk (many near-duplicate constraints across direct/indirect trace commands).
- Easy to mis-handle subtle distinctions: host vs device address rules, `VK_INDEX_TYPE_NONE_*` branches, and descriptor-buffer vs descriptor-set pathways.
- One visible text anomaly appears (`must must` in `VUID-vkCmdCopyMicromapEXT-buffer-07530`), suggesting occasional upstream text imperfections consumers should tolerate.
- This is a partial chunk; full semantic coverage of surrounding keys is not guaranteed from this slice alone.

**Study notes**
- Best read by grouping rules per command into buckets: feature gates, memory/address, command-buffer state, descriptor/pipeline validity, and operation-specific limits.
- `vkCmdTraceRaysKHR`/`vkCmdTraceRaysIndirectKHR` sections are especially broad; build a checklist-driven map rather than linear reading.
- Track repeated VUIDs like deferred-operation completion (`...-03678`) across commands to identify shared validation primitives.
