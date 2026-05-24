## `sources/graphics/vulkan-headers/registry/vk.xml` (chunk `f61c74bee677-00012-of-00013`)

### Purpose
This chunk is the late-extension registry segment plus the start of the global `formats` catalog. It defines Vulkan extension metadata (IDs ~509–693), feature gating, new enums/types/commands, and then canonical pixel format descriptors used for codegen and spec/tool consistency.

### Important symbols/configuration
- Extension schema fields heavily used here:
  - `name`, `number`, `type` (`device`/`instance`), `depends`, `supported`, `promotedto`, `ratified`, `nofeatures`, `platform`, `specialuse`, `deprecatedby`.
- `require` blocks map extension content:
  - `enum` additions via `offset`, `bitpos`, `extends`, `alias`.
  - `type` registrations (feature/property structs, flag enums, payload structs).
  - `command` registrations (new entry points).
  - `feature name="..." struct="..."` capability toggles.
- Large thematic clusters in this slice:
  - Video pipeline evolution (`VK_KHR_video_*`, AV1/VP9 decode/encode, maintenance, quantization maps).
  - Maintenance generations (`VK_KHR_maintenance6`…`11`).
  - Ray tracing/micromap/AS expansion (`VK_KHR_opacity_micromap`, `VK_NV_*acceleration_structure*`, invocation reorder).
  - Device-generated/indirect execution (`VK_EXT_device_generated_commands`, `VK_KHR_copy_memory_indirect`, memory decompression).
  - Vendor/platform-specific surfaces/memory (`VK_OHOS_surface`, `VK_SEC_ubm_surface`, `VK_EXT_external_memory_metal`, `VK_QNX_external_memory_screen_buffer`).
  - ARM/QCOM data-graph family (ML/optical-flow/neural stats).
- `formats` section starts canonical format declarations:
  - Per-format `class`, `blockSize`, `texelsPerBlock`, optional `packed`, `compressed`, `blockExtent`.
  - Per-component `bits` + `numericFormat`.
  - Optional `spirvimageformat` mapping for SPIR-V image type compatibility.

### Dependencies and integration role
- Dependency expressions are compositional (`+`, `,`, nested parentheses), encoding “must-have together” vs “either/or” version-extension paths.
- Integration points:
  - Header generator: emits constants/types/prototypes and promoted aliases.
  - Loader/dispatch: consumes command declarations.
  - Validation/tooling: consumes dependency logic, feature structs, and reserved-bit occupancy.
  - Shader/toolchain: consumes format-to-SPIR-V mappings and numeric format semantics.

### Risks / gotchas
- Many `supported="disabled"` placeholders reserve IDs/bits; generators must avoid exposing them as usable runtime features.
- Alias/promoted entries can cause duplicate symbol handling bugs if promotion logic is wrong.
- Complex `depends` parsing is error-prone (nested conjunction/disjunction).
- Reused commands/types across related extensions (for example ARM data-graph families) require dedup-safe generation.
- This chunk is partial: ends mid-`formats` list (`VK_FORMAT_ASTC_10x10_SRGB_BLOCK` line cut), so downstream analysis must merge with next chunk before asserting completeness.

### Study notes
- When reviewing behavior, prioritize:
  1. Extension enablement graph (especially maintenance/video/ray-tracing branches).
  2. Promotion/alias reconciliation to core versions.
  3. Format metadata consistency checks (`blockSize`, `texelsPerBlock`, `compressed` class, SPIR-V image format mapping).
