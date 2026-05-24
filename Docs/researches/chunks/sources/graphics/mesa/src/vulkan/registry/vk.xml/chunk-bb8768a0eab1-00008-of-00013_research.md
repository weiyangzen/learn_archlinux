### CHUNK: `sources/graphics/mesa/src/vulkan/registry/vk.xml` (bytes `1835008-2097152`)

**Purpose**
- This chunk is a registry-definition segment that does two major jobs:
- It enumerates a large block of Vulkan command signatures (many vendor/extension commands, plus aliases to core forms).
- It defines core API composition for Vulkan 1.0→1.4 using internal staged features (`VK_BASE_VERSION_*`, `VK_COMPUTE_VERSION_*`, `VK_GRAPHICS_VERSION_*`) and then starts the `<extensions>` catalog (`VK_KHR_surface`, `VK_KHR_swapchain`, etc.).

**Important symbols / configuration patterns**
- Command metadata fields are critical: `queues`, `renderpass`, `cmdbufferlevel`, `tasks`, `conditionalrendering`, `externsync`, `successcodes`, `errorcodes`, `optional`, `len`, `alias`, `export="vulkan"`, `allownoqueues`.
- High-volume command families in this slice include:
- Micromap / acceleration-structure-adjacent (`vkCmdCopyMicromapEXT`, `vkGetMicromapBuildSizesEXT`, etc.).
- Shader object and binary paths (`vkCreateShadersEXT`, `vkCmdBindShadersEXT`, `vkGetShaderBinaryDataEXT`).
- Descriptor/push modernization (`vkCmdBindDescriptorSets2`, `vkCmdPushConstants2`, `vkCmdPushDescriptorSet2`).
- Vendor compute/graph/tensor blocks (AMDX execution graph, ARM data graph/tensor/instrumentation, NV optical flow/latency, QCOM tile/perf, OHOS native buffer).
- Core version decomposition is explicit and layered:
- Internal feature nodes (`VK_BASE/COMPUTE/GRAPHICS_VERSION_X_Y`) define types/enums/commands.
- Public `VK_VERSION_X_Y` nodes mostly express required feature bits and dependency wiring.
- Promotion/deprecation mapping is encoded in-place via `<require comment="Promoted from ...">` and `<deprecate ... supersededby=...>`.

**Dependencies and relationships**
- Dependency chains are explicit (`depends="VK_GRAPHICS_VERSION_1_0"`, `VK_VERSION_1_4 depends on VK_GRAPHICS_VERSION_1_4`, etc.).
- Many core capabilities are tied to extension provenance (e.g., sync2, dynamic rendering, maintenance5/6, map_memory2).
- Vulkan SC (`VKSC_VERSION_1_0`) inherits then removes unsupported Vulkan pieces via `<remove>` blocks, which is a major compatibility branch in this schema.

**Integration role**
- Downstream generators (headers, dispatch tables, validation metadata, docs) rely on these exact XML attributes.
- Mesa/Vulkan tooling uses this file as normative input for command prototypes, aliasing, feature availability, and promotion/deprecation behavior.
- The internal base/compute/graphics split is a key normalization layer before emitting final public API surfaces.

**Risks**
- Alias/supersession drift can cause duplicate or missing entrypoints in generated code.
- Misreading `depends` and feature requirements can enable APIs without required feature bits.
- Vendor-heavy command blocks increase parser fragility if tooling assumes only core/KHR patterns.
- `externsync`, `optional`, and `len` metadata are easy to mishandle and can propagate into incorrect validation behavior.

**Study notes**
- Treat this chunk as schema, not implementation: semantics live in tag attributes.
- Build a crosswalk table while studying:
- `command -> extension/core version -> alias -> queue/renderpass/task constraints -> success/error codes`.
- Separately track promotion timelines (`KHR/EXT -> VK_VERSION_1.x`) and deprecations; this is where most compatibility logic originates.
- This chunk is partial (starts/ends mid-stream), so avoid concluding full extension coverage from it alone.
