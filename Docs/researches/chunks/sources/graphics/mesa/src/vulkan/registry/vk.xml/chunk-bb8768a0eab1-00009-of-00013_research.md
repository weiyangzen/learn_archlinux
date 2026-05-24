### `sources/graphics/mesa/src/vulkan/registry/vk.xml` (chunk `bb8768a0...00009/00013`)

**Purpose**
- This chunk is the Vulkan extension registry segment defining extension IDs roughly `19` through `166` (plus KHR ray-tracing IDs `348/349`).
- It declares extension metadata and machine-readable API deltas used by code generators/loaders: constants, enum/value additions, struct/handle types, commands, feature bits, promotion/deprecation lineage, and dependency gates.

**Important symbols/configuration patterns**
- Extension metadata attributes heavily used here:
  - `type` (`instance`/`device`)
  - `depends` (boolean-like dependency expressions)
  - lifecycle flags: `promotedto`, `deprecatedby`, `obsoletedby`
  - status/scope: `supported`, `ratified`, `provisional`, `platform`, `specialuse`, `nofeatures`
- Core XML blocks:
  - `<require>`: adds enums/types/commands/features under conditions
  - `<deprecate>` / `<remove>`: migration and portability adjustments
- Common generated identifiers:
  - `*_SPEC_VERSION`, `*_EXTENSION_NAME`
  - `VK_STRUCTURE_TYPE_*`, `VK_OBJECT_TYPE_*`, `VK_*_BIT*`, `VK_*_FEATURE*`
- Notable large extension families in this slice:
  - Video: `VK_KHR_video_queue`, decode/encode H264/H265 extensions
  - External resource sharing: `VK_KHR_external_memory/*`, `external_semaphore/*`, `external_fence/*`, plus Win32/FD variants
  - Modern rendering/pipeline: `VK_KHR_dynamic_rendering`, `VK_EXT_descriptor_indexing`, `VK_EXT_descriptor_heap`
  - Ray tracing: `VK_KHR_acceleration_structure`, `VK_KHR_ray_tracing_pipeline`, `VK_KHR_ray_query`, legacy `VK_NV_ray_tracing`
  - Platform surfaces/presentation: GGP, NN, MVK iOS/macOS, display/control extensions

**Dependencies and integration role**
- This section is dependency-dense and acts as a compatibility contract between extensions and core versions (`VK_VERSION_1_1/1_2/1_3/1_4`) and between peer extensions (`VK_KHR_get_physical_device_properties2`, `VK_KHR_synchronization2`, etc.).
- Alias mapping is pervasive to unify extension names with promoted core symbols; generators must preserve aliases to support old/new API names.
- Platform-guarded entries (`platform="win32"`, `android`, `macos`, `ios`, `xlib_xrandr`) define conditional API surface for loader/runtime build targets.

**Risks / gotchas**
- Dependency expressions are complex; incorrect parser logic can enable invalid symbol sets.
- Alias + deprecated symbol coexistence can cause duplicate-definition or wrong-feature gating bugs in bindings.
- Reserved/disabled extensions and placeholder enums exist; treating them as active can pollute generated APIs.
- Provisional/beta (`protect="VK_ENABLE_BETA_EXTENSIONS"`, `platform="provisional"`) must be compile-time gated.
- Mixed lifecycle states (promoted/deprecated/obsoleted) require careful feature-resolution order in tooling.

**Study notes**
- Best studied as thematic clusters: video, external handles/sync, rendering modernization, ray tracing.
- For each extension, track:
  1. enable condition (`depends`, platform, API version),
  2. new commands/types,
  3. promoted/deprecated aliases,
  4. required feature struct fields.
- Pay extra attention to `VK_EXT_descriptor_heap` and ray-tracing extensions: they include broad API surface and many cross-extension hooks.
