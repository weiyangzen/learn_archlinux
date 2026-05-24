## CHUNK Notes: `sources/graphics/vulkan-headers/registry/vk.xml` (`chunk-f61c74bee677-00011-of-00013`)

### Purpose
This chunk is a mid/late portion of Vulkan’s extension registry, defining extension IDs roughly `330` through `508`. It encodes authoritative metadata used by header/code generators: extension names, spec versions, enums, struct types, commands, features, and dependency gating.

### Important symbols and configuration
- Extension records use attributes like `name`, `number`, `type` (`device`/`instance`), `depends`, `supported`, `ratified`, `promotedto`, `deprecatedby`, `provisional`, `platform`, `specialuse`, `nofeatures`.
- `require` blocks introduce:
- `enum` additions (new tokens, bit positions, structure type IDs, aliases).
- `type` declarations (new structs/flags/handles).
- `command` declarations (new API entry points).
- `feature` mappings (`feature name="..." struct="..."`) that connect extension capabilities to feature structs.
- `deprecate` blocks mark legacy flag types superseded by 64-bit variants (notably in `VK_KHR_format_feature_flags2` and `VK_KHR_maintenance5`).
- Heavy aliasing/promotion patterns appear across vendor-to-KHR/EXT transitions (example families: mutable descriptors, rasterization-order access, micromap/ray tracing, maintenance, copy/decompression).

### Dependency patterns
- Dependency expressions are nontrivial and compositional, using `+`, `,`, and parentheses; these are semantically important for generator logic.
- Many features are conditionally required on other extension features or core versions (`VK_VERSION_1_3`, `VK_VERSION_1_4`, etc.).
- Platform-gated extensions are present (`win32`, `directfb`, `fuchsia`, `screen`, `sci`, `ohos`, `android`), requiring per-platform guard handling.
- This chunk includes both active extensions and many `supported="disabled"` placeholders reserving IDs/bit positions.

### Integration role
- This is a schema input for generated Vulkan headers, loader symbols, validation layers, and language bindings.
- Consumers rely on exact enum offsets/bitpos and alias chains to maintain ABI/API compatibility across promoted and deprecated names.
- It links extension feature structs to runtime capability queries (`VkPhysicalDevice*Features*`) and command availability.

### Risks and gotchas
- Alias/deprecation density can cause duplicate symbol handling bugs if generators don’t canonicalize names correctly.
- Reserved/disabled entries still mutate enum spaces (bit reservations); naive filtering can break future compatibility.
- `depends` expressions that include feature members (for example `Struct::field`) require parser support beyond simple extension-name matching.
- Provisional/beta entries guarded by `VK_ENABLE_BETA_EXTENSIONS` must not leak into stable builds unintentionally.
- Cross-extension command reuse and type reuse (especially in dynamic state/shader object/maintenance5 families) increases chance of conflicting generation paths.

### Study notes
- Read this region as a capability graph, not a flat list.
- First pass: map extension lifecycle (`promotedto`/`deprecatedby`) and platform scope.
- Second pass: track major clusters in this chunk:
- Dynamic state and shader control (`VK_EXT_extended_dynamic_state2/3`, `VK_EXT_shader_object`).
- Maintenance and flag migration (`VK_KHR_maintenance4/5`, `format_feature_flags2`).
- Ray tracing/micromap pipeline (`VK_EXT_opacity_micromap`, `VK_KHR_ray_tracing_*`, vendor follow-ons).
- New compute/ML-style domains (`VK_ARM_tensors`, `VK_ARM_data_graph`, cooperative matrix/vector).
- Presentation/swapchain evolution (`present_id2`, `present_wait2`, surface/swapchain maintenance1).
- Treat disabled `VK_*_extension_*` entries as intentional registry scaffolding, not dead text.
