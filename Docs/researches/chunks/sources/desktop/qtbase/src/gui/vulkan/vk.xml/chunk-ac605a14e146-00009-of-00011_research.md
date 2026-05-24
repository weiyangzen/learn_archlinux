## `sources/desktop/qtbase/src/gui/vulkan/vk.xml` (CHUNK `ac605a14e146-00009-of-00011`)

### Purpose
This chunk is an extension-registry slice for Vulkan, covering extension IDs roughly `233` through `419`. It declares extension metadata and API surface additions (enums, structs, commands, feature bits), not implementation code.

### Important symbols and configuration
- Core schema element is `<extension ...>` with control attributes:
  - `name`, `number`, `type` (`device`/`instance`), `depends`, `supported`
  - lifecycle/status fields: `promotedto`, `deprecatedby`, `ratified`, `provisional`, `nofeatures`, `specialuse`, `platform`
- `<require>` blocks contribute:
  - spec constants: `*_SPEC_VERSION`, `*_EXTENSION_NAME`
  - enum/bit additions via `extends=...` (e.g., `VkStructureType`, `VkPipelineStageFlagBits2`, `VkAccessFlagBits2`)
  - new types and commands
  - feature-gating via `<feature name="..." struct="..."/>`
- High-impact extensions in this slice:
  - Synchronization model: `VK_KHR_synchronization2`
  - Descriptor model: `VK_EXT_descriptor_buffer`
  - Pipeline composition/introspection: `VK_KHR_pipeline_library`, `VK_EXT_graphics_pipeline_library`, `VK_KHR_pipeline_executable_properties`
  - Dynamic state families: `VK_EXT_extended_dynamic_state`, `...2`, `VK_EXT_vertex_input_dynamic_state`, `VK_EXT_color_write_enable`
  - Video: `VK_KHR_video_encode_queue`
  - Mesh/ray features: `VK_EXT_mesh_shader`, `VK_EXT_opacity_micromap`, `VK_NV_displacement_micromap`, `VK_KHR_ray_tracing_maintenance1`
  - Platform-specific interop/surfaces: Metal/Fuchsia/QNX/DirectFB/Win32-specific extensions

### Dependencies
- Heavy cross-extension dependency graph through `depends=...` expressions, including conjunction/disjunction patterns.
- Frequent baseline dependency: `VK_KHR_get_physical_device_properties2` + `VK_VERSION_1_1`.
- Promotion/alias chains are common (`EXT/KHR` aliases into core 1.2/1.3/1.4), requiring careful symbol deduplication.
- Conditional `<require depends="...">` blocks add symbols only when secondary extensions exist.

### Integration role
- Serves as authoritative registry input for downstream Vulkan codegen/validation layers/wrappers in Qt’s Vulkan integration path.
- Enables generated bindings to expose correct extension names, feature structs, commands, and promoted aliases across API versions/platforms.
- Encodes compatibility and capability discovery contracts used at runtime (`vkGetPhysicalDevice*` + feature chaining).

### Risks
- Alias and promotion complexity can cause duplicate or conflicting symbols in generators.
- `supported="disabled"` and placeholder/reserved extensions can be misinterpreted as usable features.
- Provisional/platform-scoped extensions (`platform=...`, `provisional=true`) can leak into unsupported builds if filters are wrong.
- Feature dependencies are subtle (`<feature ...>` plus conditional requires); incorrect gating can produce invalid runtime enable paths.

### Study notes
- Track extensions by category rather than number: synchronization, descriptor/pipeline, video, ray tracing, platform interop.
- When auditing generator behavior, focus on:
  - handling of `depends` expressions
  - alias normalization (`*_EXT`/`*_KHR`/core)
  - exclusion rules for `supported="disabled"` and platform-guarded entries
- `VK_KHR_synchronization2` and `VK_EXT_descriptor_buffer` are key “graph hubs” in this chunk and worth deeper dependency tracing first.
