## File: `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00043-of-00060`)

**Purpose**
- This chunk is part of the Vulkan Valid Usage ID (VUID) database: structured rules (`vuid`, `text`, `page`) for command validation.
- It focuses on draw-call validity for `vkCmdDrawClusterHUAWEI` and especially `vkCmdDrawClusterIndirectHUAWEI`.

**Important symbols / configuration**
- Command keys: `vkCmdDrawClusterHUAWEI`, `vkCmdDrawClusterIndirectHUAWEI`.
- Rule records use:
  - `vuid` (stable identifier, e.g. `VUID-vkCmdDrawClusterIndirectHUAWEI-...`)
  - `text` (human-readable normative constraint, with embedded spec links/HTML markup)
  - `page` (mostly `chapters/drawing.html`)
- Strong emphasis on:
  - shader-object vs graphics-pipeline binding rules
  - dynamic rendering compatibility (`vkCmdBeginRendering`, attachment formats, custom resolve)
  - descriptor buffer/descriptor heap mapping rules (alignment, address validity, residency)
  - dynamic-state “must have called vkCmdSet*” preconditions
  - extension/feature-gated behavior (QCOM/NV/EXT/ANDROID/ARM/VALVE/HUAWEI paths)

**Dependencies**
- Depends on Vulkan spec concepts and feature/limit namespaces referenced in text (e.g., `robustBufferAccess`, `dynamicRenderingUnusedAttachments`, `VkPhysicalDevice*` limits).
- Encodes cross-extension interactions (e.g., mesh/task shaders, custom resolve EXT, external format Android, descriptor heap EXT, image-processing QCOM ops).

**Integration role**
- Acts as machine-readable validation metadata for tooling/generation pipelines around Vulkan spec/headers.
- Enables downstream validators/docs to map runtime misuse to specific VUIDs and precise spec language.

**Risks**
- High complexity and dense conditional logic increase risk of generator drift or stale constraints if spec updates are missed.
- Heavy HTML-embedded text/escaping (`&#8217;`, tags) can break naive parsers or text processing.
- Many near-duplicate dynamic-state rules can hide subtle differences (stage/feature-specific).
- This chunk is partial (cuts off mid-entry), so local-only analysis must avoid assuming completion/order beyond visible content.

**Study notes**
- Best read by grouping VUIDs by theme instead of sequentially:
  1. Command context/lifecycle (recording state, render pass scope, query restrictions)
  2. Pipeline/shader-object compatibility and stage linkage
  3. Descriptor model path (descriptor sets vs descriptor buffers vs descriptor heaps)
  4. Dynamic rendering/custom resolve attachment-format contracts
  5. Dynamic-state prerequisites (`vkCmdSet*`) and extension-specific state coupling
- For audits, track VUID families by numeric clusters (e.g., `086xx`, `113xx`, `074xx`) to detect related rule blocks quickly.
