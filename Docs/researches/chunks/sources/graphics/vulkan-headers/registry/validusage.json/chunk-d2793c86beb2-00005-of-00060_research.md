## `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00005-of-00060`)

- **Purpose**: This chunk is a dense block of Vulkan Valid Usage IDs (VUIDs) for `renderpass`-related APIs and structs, especially dynamic rendering and render-pass creation/attachments. It encodes machine-readable validation rules used by tooling/layers, with human-facing text and spec page linkage (`chapters/renderpass.html`).

- **Important symbols/configuration**:
  - Dynamic rendering path: `VkRenderingInfo`, `VkRenderingAttachmentInfo`, `vkCmdEndRendering`, `vkCmdEndRendering2KHR`, `VkRenderingEndInfoKHR`.
  - Attachment/resolve controls: `resolveMode`, `imageView`/`resolveImageView`, sample-count constraints, layout prohibitions, sRGB transfer-function flags, feedback-loop constraints.
  - Feature/limit gates appear repeatedly: `dynamicRenderingLocalRead`, `externalFormatResolve`, `multisampledRenderToSingleSampled`, `resolveSrgbFormatSupportsTransferFunctionControl`, `attachmentFeedbackLoopLayout`, `synchronization2`, `separateDepthStencilLayouts`, `multiview`, `maintenance10`, plus many extension-specific flags.
  - Legacy vs newer APIs are mirrored: `VkRenderPassCreateInfo` + `VkSubpassDescription` + `VkAttachmentDescription` and `VkRenderPassCreateInfo2` + `VkSubpassDescription2` + `VkAttachmentDescription2`.
  - pNext schema rules are explicit: allowed extension structs and `sType` uniqueness constraints are validated per struct.
  - Synchronization/dependency validation: `VkSubpassDependency`/`VkSubpassDependency2` stage/access masks, ordering (`srcSubpass <= dstSubpass` unless external), view-local rules.

- **Dependencies and cross-links**:
  - Strongly tied to Vulkan enum/flag namespaces (`VkImageLayout`, `VkResolveModeFlagBits*`, `VkPipelineStageFlagBits`, `VkDependencyFlagBits`, etc.).
  - Many rules depend on queried physical-device properties/limits and enabled features/extensions.
  - Text references spec anchors and extension structs (QCOM/ARM/ANDROID/KHR/EXT/NV/HUAWEI paths), showing high coupling to extension ecosystem.

- **Integration role**:
  - Acts as canonical validation metadata consumed by Vulkan validation logic generation and/or runtime checks.
  - Bridges prose spec requirements into structured records (`vuid`, `text`, `page`) for deterministic diagnostics.

- **Risks**:
  - Extremely high combinatorial complexity (feature gates + extension interactions + layout/sample/format matrices) increases risk of subtle invalid states.
  - Duplication across “1.x” and “2” struct families can cause maintenance drift.
  - Embedded HTML fragments and long math expressions in `text` fields complicate downstream parsing/rendering.
  - Vendor/feature-conditional rules (external format resolve, tile memory, transfer-function control) are easy to misapply if capability probing is incomplete.

- **Study notes**:
  - Read this chunk by rule clusters, not by raw order: (1) dynamic rendering attachments, (2) render-pass creation invariants, (3) subpass/dependency sync rules, (4) depth-stencil resolve, (5) extension-specific branches.
  - Track recurring invariant patterns: “if feature disabled, forbid enum/layout/flag”, “if attachment used, index/layout/format/sample must align”, “if `pNext` includes X, then Y must hold.”
  - `VkRenderPassCreateInfo2`/`VkSubpassDescription2` sections are the richest source of modern compatibility constraints and are worth prioritizing for implementation validation logic.
