## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00045-of-00060`)

- **Purpose**
  - This chunk is a dense slice of Vulkan Valid Usage rules mapping API symbols (commands/structs) to `core` VUID entries.
  - Each entry ties a stable `vuid` to human-readable constraint text plus a spec `page` anchor (mostly `chapters/fragops.html`, `framebuffer.html`, `dispatch.html`).

- **Important symbols/configuration in this chunk**
  - Dynamic state + fragment ops families: `vkCmdSetScissor`, `vkCmdSetDepth*`, `vkCmdSetStencil*`, `vkCmdSetColorBlend*`, `vkCmdSetColorWrite*`, `vkCmdSetLogicOp*`.
  - Struct validation blocks: e.g. `VkPipelineDepthStencilStateCreateInfo`, `VkPipelineColorBlendStateCreateInfo`, `VkColorBlendEquationEXT`, `VkDispatchIndirect2InfoKHR`.
  - Heavy compute dispatch validation: large rule sets for `vkCmdDispatch` and `vkCmdDispatchIndirect2KHR`.
  - Common gating patterns:
    - Feature/extension gates (`extendedDynamicState*`, `shaderObject`, `colorWriteEnable`, `VK_EXT_*`, `VK_NV_*`, `VK_QCOM_*`, portability subset).
    - Device limits (`maxViewports`, `maxColorAttachments`, `maxComputeWorkGroupCount`, alignment limits).
    - Command state/context (`commandBuffer` recording state, queue capability via command pool, outside video coding scope, render pass/tile-shading restrictions).

- **Dependencies and cross-links**
  - Depends on Vulkan spec concepts: descriptor validity/layout compatibility, SPIR-V type compatibility, image/buffer format feature bits, robustness behavior, protected memory, descriptor buffer/heap mapping model.
  - Cross-references many extension-specific capabilities (QCOM image processing/tile memory, ARM tensor, EXT/NV advanced blend/coverage/depth clamp, KHR portability subset, descriptor heap mapping sources).

- **Integration role**
  - Serves as machine-readable source for validation rule lookup/generation and tooling that maps runtime validation failures to exact VUIDs and spec pages.
  - The repeated structure suggests downstream consumers can uniformly index by API symbol and emit diagnostics from `vuid` + `text` + `page`.

- **Risks / maintenance concerns**
  - Very high rule duplication between `vkCmdDispatch` and `vkCmdDispatchIndirect2KHR`; drift risk if one side updates and the other lags.
  - Complex conditional text (nested feature/extension and descriptor model branches) is error-prone for parsers and for humans implementing validators.
  - Mixed legacy/new models (descriptor sets, descriptor buffers, descriptor heaps, shader objects) increases combinatorial validation paths.

- **Study notes**
  - Read by invariant families, not linearly:
    - universal command preconditions,
    - feature/extension gates,
    - resource format/usage/layout constraints,
    - descriptor binding models,
    - protected-memory/tile-shading special cases.
  - Track VUID clusters by command to compare direct vs indirect dispatch parity and spot divergence quickly.

