## `sources/graphics/vulkan-headers/registry/vk.xml` (chunk `f61c74bee677-00010-of-00013`)

### Purpose
This chunk is the extension-registry core for mid/late Vulkan extensions (roughly extension numbers `167` through `329`). It declares extension metadata and the API surface each extension contributes: enums, struct types, feature bits, commands, aliases, promotion/deprecation links, and conditional requirements.

### Important symbols and configuration patterns
- Extension identity fields repeat throughout: `name`, `number`, `type` (`instance`/`device`), `supported`, `depends`, `promotedto`, `deprecatedby`, `ratified`, `nofeatures`.
- API payload is expressed via `<require>` blocks adding:
  - `enum` constants and bit positions.
  - `type` declarations (feature/property structs, handles, flags).
  - `command` entries (new Vulkan entry points).
  - `feature` bindings mapping feature names to controlling structs.
- Alias and migration wiring is extensive:
  - `alias=` bridges EXT/NV/KHR/core names.
  - `promotedto=` and `deprecatedby=` document canonical upgrade paths.
  - `<deprecate>` blocks explicitly mark superseded types/commands (notably in `VK_KHR_synchronization2` and `VK_KHR_device_address_commands`).
- Conditional composition is heavily used:
  - `<require depends="...">` gates symbols behind other extensions/core versions.
  - Some symbols are platform-protected (`platform="win32"`, `metal`, `fuchsia`, `ggp`, provisional/beta guards like `VK_ENABLE_BETA_EXTENSIONS`).

### Notable extension clusters in this chunk
- Synchronization/model evolution: `VK_KHR_timeline_semaphore`, `VK_KHR_synchronization2`.
- Dynamic rendering/pipeline modernization: `VK_KHR_dynamic_rendering_local_read`, `VK_EXT_graphics_pipeline_library`, `VK_KHR_pipeline_library`.
- Device-address and descriptor evolution: `VK_KHR_buffer_device_address`, `VK_EXT_descriptor_buffer`, `VK_KHR_device_address_commands`.
- Mesh/task and shader capability growth: `VK_NV_mesh_shader`, `VK_EXT_mesh_shader`, subgroup/dot-product/atomic-float families.
- Video/media pipeline additions: `VK_KHR_video_encode_queue`, `VK_KHR_video_decode_h265`.
- Platform/display/surface branches: full-screen exclusive (Win32), headless surface, metal surface/objects, DRM acquire.
- Tooling/devtools paths: pipeline executable properties, tooling info, performance query, memory report.

### Dependency and integration role
- This chunk is a schema-like source of truth consumed by header/codegen tooling; downstream generated headers/loaders rely on these declarations for:
  - symbol availability,
  - compile-time names,
  - runtime capability negotiation,
  - extension-to-core migration compatibility.
- Dependency expressions define legal enablement order and prevent invalid API exposure when prerequisites are absent.

### Risks and maintenance concerns
- Alias density increases risk of duplicate or conflicting symbol handling in generators/loaders.
- Complex `depends` expressions can be misinterpreted if parser logic is weak.
- Promotions/deprecations require consistent fallback behavior; mixing old/new command paths is error-prone.
- Platform/provisional guards (`supported="disabled"`, provisional extensions, beta-protected enums) can cause accidental exposure if filters are incorrect.
- Chunk boundaries are partial (starts/ends mid-context), so full validation needs adjacent chunks.

### Study notes
- Prioritize understanding `<require depends="...">` semantics and `<deprecate>` mapping rules.
- Build a small matrix for major migrations in this chunk:
  - `VK_EXT_buffer_device_address` → `VK_KHR_buffer_device_address`.
  - legacy sync/barrier API → `VK_KHR_synchronization2`.
  - legacy buffer/indirect commands → `VK_KHR_device_address_commands`.
- Track feature struct names (`VkPhysicalDevice*Features*`) alongside command additions; those pairings define enablement and usage contracts.
