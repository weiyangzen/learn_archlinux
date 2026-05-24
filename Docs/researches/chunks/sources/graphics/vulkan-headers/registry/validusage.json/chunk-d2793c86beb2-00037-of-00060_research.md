## CHUNK: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00037-of-00060`)

- **Purpose**
  - This chunk is part of Vulkan’s machine-readable valid-usage database, encoding normative validation rules (`VUID-*`) for draw commands.
  - It primarily covers `vkCmdDrawMeshTasksEXT` and begins `vkCmdDrawMeshTasksIndirect2EXT`, with each rule carrying human text and a spec page anchor (`chapters/drawing.html`).

- **Important symbols / configuration**
  - JSON shape in this region: command name key → `"core"` array → objects with `vuid`, `text`, `page`.
  - Heavy concentration of dynamic-state prerequisites (`vkCmdSet*` sequencing, invalidation rules) and feature/extension gates.
  - High-signal identifiers include:
    - Mesh/task/shader-object paths: `VK_SHADER_STAGE_MESH_BIT_EXT`, `VK_SHADER_STAGE_TASK_BIT_EXT`, `vkCmdBindShadersEXT`.
    - Descriptor-heap / descriptor-buffer paths: `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`, `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, `vkCmdSetDescriptorBufferOffsetsEXT`.
    - Dynamic rendering/custom resolve compatibility: `vkCmdBeginRendering`, `VkPipelineRenderingCreateInfo`, `VkCustomResolveCreateInfoEXT`.
    - Robustness and bounds constraints: `robustBufferAccess`, `robustBufferAccess2`, `VkDeviceAddressRangeKHR`.
    - Many extension-specific dynamic states (NV/EXT/KHR/QCOM/ANDROID feature families).

- **Dependencies**
  - Depends semantically on Vulkan spec sections referenced by `page` and embedded anchors in `text`.
  - Tied to extension/feature capability model (e.g., `VK_EXT_*`, `VK_NV_*`, `VK_KHR_*`, `VK_QCOM_*`, `VK_ANDROID_*`).
  - Consumed by validation tooling/layer generation that maps command usage to VUID diagnostics.

- **Integration role**
  - Acts as authoritative rule payload for runtime validation and conformance messaging.
  - Bridges command-level API calls and feature/state-dependent legality checks, especially for complex mesh-shader + dynamic-state pipelines.
  - Supports precise error reporting via stable `vuid` keys.

- **Risks / pitfalls**
  - Rule interaction density is very high; conflicting or overlapping preconditions are easy to mishandle in downstream validators.
  - Extension-conditioned branches can regress when feature matrices change.
  - Partial chunk boundaries (start/end mid-entries) make local reasoning incomplete; full-command rule completeness must be verified against adjacent chunks.
  - Formatting includes long HTML-rich text; fragile parsers may break if assuming plain text.

- **Study notes**
  - Read by thematic clusters rather than linearly:
    - Descriptor mapping/addressing and bounds safety.
    - Dynamic rendering + attachment format/sample-count compatibility.
    - Dynamic-state “must have called `vkCmdSet*`” lifetimes.
    - Mesh/task pipeline-stage legality and query restrictions.
  - Use `vuid` prefixes (`074xx`, `086xx`, `11xxx`, etc.) to group related validation epochs/features.
  - For implementation/debugging, build a matrix: `{feature enabled?} x {pipeline vs shader object} x {dynamic state set?}`; most failures in this chunk reduce to that matrix.
