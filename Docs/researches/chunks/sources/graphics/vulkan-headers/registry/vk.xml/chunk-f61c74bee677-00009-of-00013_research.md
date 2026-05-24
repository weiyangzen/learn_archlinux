## CHUNK Research Notes — `sources/graphics/vulkan-headers/registry/vk.xml` (`chunk-f61c74bee677-00009-of-00013`)

**Purpose**
- This chunk is the Vulkan extension registry block defining extension metadata and API surface additions (roughly extension numbers `18` through `166`, plus `348/349` references).
- It drives header/codegen inputs: extension names/spec versions, enum/value reservations, struct/type introductions, command declarations, feature gates, promotion/deprecation aliases, and dependency logic.

**Important symbols / configuration patterns**
- Core extension metadata fields heavily used here: `name`, `number`, `type` (`instance`/`device`), `depends`, `supported`, `ratified`, `promotedto`, `deprecatedby`, `obsoletedby`, `nofeatures`, `platform`, `provisional`.
- API surface is declared via `<require>` entries adding:
  - `<enum>` (new constants, bit flags, `VkStructureType` tags, aliases)
  - `<type>` (new structs/handles/flag enums)
  - `<command>` (new Vulkan entrypoints)
  - `<feature>` (feature-bit exposure mapping to feature structs)
- Compatibility/lifecycle controls appear via:
  - `<deprecate>` blocks (legacy APIs superseded by newer ones)
  - `<remove>` (e.g., portability subset adjustments)
  - extensive aliasing from KHR/EXT/NV names to core names.
- Notable high-impact extension families present:
  - Video: `VK_KHR_video_queue`, `video_decode_queue`, `video_encode_h264/h265`, `video_decode_h264`.
  - Debug/tooling: `VK_EXT_debug_marker`, `VK_EXT_debug_utils`, `VK_KHR_performance_query`.
  - Dynamic rendering/renderpass evolution: `VK_KHR_dynamic_rendering`, `VK_KHR_create_renderpass2`, `VK_KHR_imageless_framebuffer`.
  - External resource interop: external memory/semaphore/fence capability + Win32/FD variants.
  - Ray tracing stack: `VK_KHR_acceleration_structure`, `VK_KHR_ray_tracing_pipeline`, `VK_KHR_ray_query`, legacy `VK_NV_ray_tracing`.
  - Descriptor model evolution: `VK_EXT_descriptor_indexing`, `VK_EXT_descriptor_heap` (major deprecate blocks for legacy descriptor/resource object model).

**Dependencies and constraints**
- `depends` expressions are complex boolean-like formulas combining extension and core-version requirements, often nested.
- Platform-specific guards are frequent (`win32`, `android`, `ios`, `macos`, `xlib_xrandr`, `ggp`, `vi`, `provisional`).
- Some symbols are conditionally protected (e.g., `protect="VK_ENABLE_BETA_EXTENSIONS"` in provisional/beta features).

**Integration role**
- This chunk is a canonical contract between spec and tooling: generators consume it to emit headers, loader prototypes, feature/property structs, and extension constants consistently across Vulkan and Vulkan SC.
- Promotion/alias data here is critical for maintaining source compatibility across extension-to-core transitions.

**Risks / pitfalls**
- Parser fragility risk from deeply nested `depends` expressions and multi-`<require>` conditional blocks.
- Alias/deprecation overlap can cause duplicate symbol handling mistakes if codegen ordering is wrong.
- Mixed lifecycle states (`disabled`, `provisional`, `deprecated`, `promoted`) require strict filtering by target API/profile.
- This chunk starts/ends mid-context (begins inside AMD extension sequence, ends truncated in `VK_NV_ray_tracing`), so final conclusions about nearby definitions need full-file confirmation.

**Study notes**
- First pass should index extensions by lifecycle (`active/promoted/deprecated/disabled/provisional`) and by platform.
- Second pass should map dependency graph roots: `VK_KHR_get_physical_device_properties2`, `VK_KHR_swapchain`, `VK_VERSION_1_1/1_2/1_3`.
- For implementation research, prioritize reading full definitions around:
  - `VK_EXT_descriptor_heap` (large model shift, many deprecations),
  - `VK_KHR_acceleration_structure` + `VK_KHR_ray_tracing_pipeline`,
  - `VK_KHR_video_*` family (broad new object/command surface).
