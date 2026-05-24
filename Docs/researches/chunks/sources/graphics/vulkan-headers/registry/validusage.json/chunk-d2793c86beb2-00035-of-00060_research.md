## CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00035-of-00060`)

- **Purpose:** This chunk is part of Vulkan’s machine-readable valid usage registry. It enumerates VUID-tagged constraints mainly for `vkCmdDrawMeshTasksIndirectNV`, then `VkDrawMeshTasksIndirectCommandNV`, and the beginning of `vkCmdDrawMeshTasksIndirectCountNV`.
- **Data shape / symbols:** Entries are JSON objects with `vuid`, `text`, and `page` (`chapters/drawing.html`). The chunk is heavily rule-dense and includes many feature/extension gates plus dynamic-state preconditions.
- **Key command/struct blocks present:** `vkCmdDrawMeshTasksIndirectNV` (large rule set), `VkDrawMeshTasksIndirectCommandNV` (`taskCount` limit), and early `vkCmdDrawMeshTasksIndirectCountNV` rules (sampler/image/descriptor/layout robustness and descriptor-heap mapping constraints).

- **Important configuration/state themes in this slice:**
- Dynamic state lifetime requirements (“must have been called and not invalidated”) for many states: viewport/scissor/count variants, depth/stencil/blend/line/cull/rasterization/sample-location/shading-rate/etc.
- Feature/extension-conditioned behavior: e.g. `VK_EXT_sample_locations`, `VK_EXT_discard_rectangles`, `VK_NV_clip_space_w_scaling`, `VK_NV_framebuffer_mixed_samples`, `VK_EXT_shader_object`, custom resolve, dynamic rendering, multiview-related bits, and many others.
- Dynamic rendering compatibility checks: render-pass begin mode, attachment formats/counts, resolve/custom-resolve consistency, read-only layout write prohibitions, view mask alignment.
- Shader object vs pipeline mutual constraints: required bound stages, link-stage grouping, push constant/layout compatibility, independent descriptor set flags.
- Indirect draw buffer constraints: usage flags, alignment, bounds (`offset`, `stride`, `drawCount`, `maxDrawIndirectCount`), and render-pass/queue/recording scope requirements.
- Start of broad shader resource validity rules under `vkCmdDrawMeshTasksIndirectCountNV`: image format feature requirements, descriptor validity/layout matching, robustness bounds, descriptor-buffer residency, descriptor heap mapping alignment/address rules.

- **Dependencies / cross-references:**
- Depends on Vulkan feature bits, extension enables, limits/properties structs, and command semantics referenced via HTML anchors.
- Intended consumers are spec tooling and validation ecosystems that map runtime violations to stable VUIDs.
- Strong coupling to `chapters/drawing.html` semantics and naming consistency of Vulkan API identifiers.

- **Integration role in repository:**
- Acts as authoritative rule data for mesh-task indirect draw validation and diagnostics.
- Supports generation/lookup of precise validation messages by VUID across a very large rule matrix.

- **Risks / maintenance concerns:**
- Very high rule count with near-duplicate patterns increases risk of drift/inconsistency across related commands/states.
- Rule correctness depends on subtle combinations of dynamic state, feature gates, and render-pass mode; easy to misread during debugging.
- Chunk is partial (starts/ends mid-stream), so local interpretation can miss preceding/following companion rules.

- **Study notes:**
- Best read by clustering rules into families: dynamic-state prerequisites, dynamic rendering attachment compatibility, shader-object binding contracts, descriptor/resource validity, indirect-buffer bounds.
- For debugging, trace by VUID first, then map to the specific gate chain in `text` (`feature/extension enabled` + `state value` + `required prior command`).
- Treat similar VUID groups as templates; differences are often the specific state command, attachment dimension, or feature toggle.
