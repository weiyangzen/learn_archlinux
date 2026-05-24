## Chunk Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00027-of-00060`)

- **Purpose**
  - This chunk is a dense slice of Vulkan valid-usage metadata for `vkCmdDrawIndexedIndirect2KHR`.
  - It encodes normative validation rules as machine-readable entries: each with `vuid`, human-readable `text`, and spec `page` (`chapters/drawing.html`).

- **Important symbols/configuration**
  - Repeating schema fields: `vuid`, `text`, `page`.
  - VUID namespace is command-scoped (`VUID-vkCmdDrawIndexedIndirect2KHR-*`), indicating these are per-command preconditions.
  - Rule text embeds spec links and feature/limit names (for example `robustBufferAccess`, `dynamicRenderingUnusedAttachments`, `sampleLocationsEnable`, `primitiveTopology`).
  - This slice heavily covers:
    - Descriptor validity and descriptor-buffer / descriptor-heap mappings.
    - Shader object vs graphics pipeline binding invariants.
    - Dynamic state “must have been called and not invalidated” sequencing.
    - Dynamic rendering / custom resolve compatibility checks.
    - Attachment format/sample-count/layout constraints.
    - Vendor/extension-specific conditions (QCOM, NV, EXT, ARM, ANDROID, VALVE).

- **Dependencies**
  - Depends on Vulkan spec chapter anchors (`chapters/drawing.html`) and terminology for features, limits, and extension flags.
  - Coupled to extension feature gates and device limits (for example descriptor heap alignment limits, sample location limits, multiview limits).
  - Uses SPIR-V-facing concepts (`OpTypeImage`, `OpImageWrite`, execution modes) and object model entities (`VkPipeline`, `VkShaderEXT`, `VkRenderingInfo`, descriptor types).

- **Integration role**
  - Acts as source-of-truth input for validation tooling/codegen that maps runtime state to precise VUID error reporting.
  - Provides traceability from validation failures back to spec clauses via stable VUID identifiers.
  - Supports both core and extension-heavy validation paths for modern draw-command state models.

- **Risks**
  - Very high rule cardinality and cross-feature interactions increase risk of validator omissions or wrong precedence.
  - Frequent “if feature/extension enabled” branching can cause false positives/negatives if capability state tracking is incomplete.
  - Embedded HTML/entities and long conditional text can make parsing/normalization brittle.
  - This is a partial chunk (starts/ends mid-entry), so local reasoning can miss neighboring constraints or grouping context.

- **Study notes**
  - First pass should group VUIDs by validation domain (descriptors, dynamic state sequencing, renderpass/dynamic rendering, vertex input).
  - Build a feature-gate matrix (`feature/extension -> affected VUIDs`) to reduce cognitive load.
  - For implementation review, prioritize rules that require command-buffer history tracking (dynamic-state invalidation, prior `vkCmd*` calls).
  - Treat vendor-extension clusters (QCOM/NV/ANDROID/ARM) as separate optional modules during analysis.
