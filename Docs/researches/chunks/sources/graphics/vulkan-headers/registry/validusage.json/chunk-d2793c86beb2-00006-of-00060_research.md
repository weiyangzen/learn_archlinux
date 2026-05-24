## Chunk `chunk-d2793c86beb2-00006-of-00060` — `sources/graphics/vulkan-headers/registry/validusage.json`

**Purpose**
- Partial machine-readable validity database for Vulkan, containing `vuid` + human-readable rule text + spec `page` link targets.
- This slice is dominated by `renderpass` and `shaders` validity rules, especially feature-gated behavior and object/parameter constraints.

**Important symbols/configuration in this chunk**
- Core object/command keys covered: `VkSubpassDependency2`, `vkDestroyRenderPass`, `vkCreateFramebuffer`, `VkFramebufferCreateInfo`, `vkCmdBeginRenderPass`, `vkCmdBeginRenderPass2`, `VkRenderPassBeginInfo`, `vkCmdNextSubpass(2)`, `vkCmdEndRenderPass(2)`, `vkCreateShadersEXT`, `VkShaderCreateInfoEXT`, `vkCmdBindShadersEXT`, `vkCreateShaderModule`, `VkShaderModuleCreateInfo`, and related helper structs.
- Rule ID pattern: `VUID-<API/Struct>-<field>-<id>` (or `-parameter`, `-parent`, `-arraylength`, etc.), enabling stable mapping to validation errors.
- Heavy use of feature/extension gates:
  - Render pass path: `synchronization2`, `imagelessFramebuffer`, `maintenance7`, `nestedCommandBuffer`, multiview, fragment density/shading rate features, QCOM/ARM/VALVE extension features.
  - Shader path: `shaderObject`, `descriptorHeap`, `meshShader`, `taskShader`, tessellation/geometry feature gates, subgroup controls, device-generated commands, shader module identifier.
- Frequent hard constraints on:
  - `pNext` allowed struct types and `sType` uniqueness.
  - Queue family capability requirements (`GRAPHICS`, `COMPUTE`).
  - Limits (`maxFramebuffer*`, tessellation/geometry limits, descriptor/sampler limits).
  - Handle parenting/common-device rules.

**Dependencies and cross-references**
- Internal references point to spec chapters via `"page"` (`chapters/renderpass.html`, `chapters/shaders.html`) and anchor links in text.
- Many constraints depend on physical device features/limits and extension-enabled behavior.
- SPIR-V validity is explicitly referenced for shader creation/module paths, tying Vulkan validity to SPIR-V environment rules.

**Integration role**
- Acts as a structured source of truth for validity text keyed by VUID.
- Integrates render-pass lifecycle checks (create/begin/subpass/end/destroy) with shader-object/module creation and binding validation.
- Supports consistent error reporting and traceability from runtime validation output back to spec sections.

**Risks / maintenance concerns**
- High combinatorial complexity from feature/flag/extension conditionals; easy to regress when new features are added.
- Near-duplicate rule families (`vkCmdBeginRenderPass` vs `vkCmdBeginRenderPass2`, `NextSubpass` vs `NextSubpass2`, etc.) increase drift risk.
- HTML fragments embedded in `text` (lists/equations) require robust downstream parsing if consumers expect plain text.
- Chunk starts/ends mid-stream, so local analysis must avoid assuming completeness of adjacent objects/rules.

**Study notes**
- Read by rule clusters: lifecycle (`create/destroy`), compatibility (`renderPass/framebuffer/attachments`), and command recording state/capability constraints.
- For shader-object rules, build a matrix by `stage × flags × required feature` to make constraints tractable.
- Treat VUID suffix categories (`parameter`, `parent`, `sType`, feature-specific numeric IDs) as indexing handles for tooling and test-case generation.
