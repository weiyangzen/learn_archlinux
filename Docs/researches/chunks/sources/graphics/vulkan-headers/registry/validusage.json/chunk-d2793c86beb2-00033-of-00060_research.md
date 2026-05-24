## Chunk Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00033-of-00060`)

### Purpose
This chunk is part of Vulkan’s machine-readable valid-usage registry: per-command/per-struct VUID rules used for validation and spec traceability (`vuid`, human-readable `text`, and `page`).

### Important symbols / configuration
- Top-level keys in this slice:
  - `vkCmdDrawIndirectByteCountEXT` (large `core` rule set)
  - `vkCmdBeginConditionalRenderingEXT`
  - `VkConditionalRenderingBeginInfoEXT`
  - `vkCmdBeginConditionalRendering2EXT`
  - `VkConditionalRenderingBeginInfo2EXT`
  - `vkCmdEndConditionalRenderingEXT`
  - beginning of `vkCmdDrawMeshTasksNV`
- Rule schema is consistent: `{ "vuid": "...", "text": "...", "page": "chapters/drawing.html" }`.
- VUIDs encode command + condition IDs (e.g., `...-dynamicRenderingUnusedAttachments-08913`), making them stable lookup keys.

### Dependencies and feature gates visible here
- Heavy gating on extensions/features and dynamic state: dynamic rendering, custom resolve, shader objects, descriptor buffer/heap mappings, multiview, conservative rasterization, line stipple modes, sample locations, coverage/fragment density, transform feedback, etc.
- Cross-links in `text` reference many Vulkan symbols (`Vk*` structs, `VK_*` enums/flags, commands like `vkCmdSet*`), meaning this JSON depends on full Vulkan registry/spec symbol consistency.

### Integration role
- Acts as normative validation input for tooling (not executable code): likely consumed by validation-layer generation and spec tooling to produce runtime checks and documentation links.
- The `page` field ties each rule back to spec chapters for diagnostics.

### Risks / gotchas
- This chunk starts and ends mid-stream (partial JSON view), so local parsing is unsafe without surrounding chunks.
- Rule text includes HTML markup/entities (`<a>`, `<code>`, `&#8217;`), which consumers must decode/render correctly.
- High combinatorial complexity: many conditional VUIDs overlap (feature + dynamic state + attachment state), easy to mis-handle in downstream validators.

### Study notes
- For `vkCmdDrawIndirectByteCountEXT`, themes are: required prior `vkCmdSet*` dynamic-state calls, attachment format/sample compatibility, shader-object vs pipeline constraints, and render-pass/dynamic-rendering compatibility.
- Conditional rendering entries are comparatively compact and focus on activation state, buffer/address constraints, and command-buffer scope rules.
- `vkCmdDrawMeshTasksNV` starts a very broad validation set (sampler/image format features, descriptor validity paths, robustness/protected memory, descriptor heap mappings), indicating this command’s validation surface is especially large.
