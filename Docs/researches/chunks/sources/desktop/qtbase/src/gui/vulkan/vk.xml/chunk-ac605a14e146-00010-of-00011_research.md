### CHUNK Notes — `sources/desktop/qtbase/src/gui/vulkan/vk.xml` (bytes `2359296-2621440`)

**Purpose**
- This chunk is the tail of the `<extensions>` registry (roughly extension numbers 420–618), then the start of `<formats>`.
- It encodes Vulkan API surface metadata: extension identity/versioning, feature gates, new enums/types/commands, and format layout definitions.

**Important symbols/configuration**
- Extension schema is driven by `<extension ...>` attributes:
  - `name`, `number`, `type` (`device`/`instance`), `supported`, `depends`, `promotedto`, `ratified`, `platform`, `specialuse`, `nofeatures`, `provisional`.
- Each `<require>` block contributes concrete API pieces:
  - `<enum>` additions/aliases/bit positions
  - `<type>` declarations
  - `<command>` entry points
  - `<feature name=... struct=...>` capability toggles
- High-impact extension families in this chunk:
  - Maintenance/promotions: `VK_KHR_maintenance5/6/7/8`, `VK_KHR_*` promoted to Vulkan 1.4.
  - Pipeline/shader control: `VK_EXT_extended_dynamic_state3`, `VK_EXT_shader_object`, `VK_KHR_pipeline_binary`, `VK_EXT_device_generated_commands`.
  - Ray tracing acceleration growth: multiple `VK_NV_*` + `VK_KHR_ray_tracing_position_fetch`.
  - Video stack expansion: `VK_KHR_video_decode_av1`, `VK_KHR_video_encode_av1`, `VK_KHR_video_maintenance1/2`, `VK_KHR_video_encode_quantization_map`.
- Start of `<formats>` defines per-format packing/components:
  - attrs like `class`, `blockSize`, `texelsPerBlock`, `packed`
  - channel-level `<component ...>` + optional `<spirvimageformat ...>` mapping.

**Dependencies**
- Heavy use of dependency expressions in `depends` (nested `+`, `,`, parentheses, version guards).
- Conditional `<require depends="...">` blocks add symbols only when prerequisite extensions/features are present.
- Platform/API scoping appears (`android`, `metal`, `screen`, `sci`, `vulkansc`).
- Feature-to-feature dependencies appear as string predicates (for example `VkPhysicalDevice...::featureName`).

**Integration role**
- This section is a registry data source for Vulkan codegen/metadata consumers in Qt’s Vulkan area.
- It is especially critical for:
  - dynamic command availability and dispatch table completeness,
  - feature/property struct-chain support,
  - enum aliasing across promoted KHR/core paths,
  - format introspection via the `<formats>` model.

**Risks**
- `supported="disabled"` placeholder extensions contain reserved bits/enums; accidental inclusion can cause invalid API exposure.
- Alias-heavy promoted extensions can create duplicate-symbol or wrong-precedence issues if parser logic is weak.
- Complex dependency expressions and feature-qualified conditions are easy to misinterpret.
- Provisional/beta symbols (e.g., guarded by `VK_ENABLE_BETA_EXTENSIONS`) require explicit gating.
- Parser must correctly transition from `<extensions>` semantics to `<formats>` semantics at the section boundary.

**Study notes**
- Prioritize understanding parser behavior for `depends` grammar and alias resolution.
- Build a map of promotion chains (`EXT/KHR -> core 1.4`) from this chunk.
- For capability planning, track major clusters: maintenance, shader/pipeline control, ray tracing, and video AV1/quantization.
- For format handling, verify that component order and packed layout are consumed exactly as declared.
