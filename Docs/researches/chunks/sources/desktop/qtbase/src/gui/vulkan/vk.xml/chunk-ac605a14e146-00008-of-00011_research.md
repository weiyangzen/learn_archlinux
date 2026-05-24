## CHUNK Notes: `sources/desktop/qtbase/src/gui/vulkan/vk.xml` (00008/00011)

### Purpose
This chunk is part of Vulkan’s XML registry extension catalog. It declares extension metadata and API surface for a large block of instance/device extensions (roughly extension numbers 62–232, plus `VK_KHR_ray_tracing_pipeline` 348 and `VK_KHR_ray_query` 349), including constants, enum additions, structs, commands, and feature bits.

### Important symbols/configuration
- Core schema patterns used repeatedly:
  - `<extension ...>` attributes: `name`, `number`, `type`, `depends`, `platform`, `supported`, `promotedto`, `deprecatedby`, `provisional`, `specialuse`, `ratified`, `nofeatures`.
  - `<require>` blocks add API pieces; `<remove>` blocks withdraw features (e.g., portability subset removing robust buffer access).
  - `<enum ... extends=... offset|bitpos|alias>` drives enum value expansion and aliasing.
  - `<type name=...>`, `<command name=...>`, `<feature name=... struct=...>` wire type/function/feature exposure.
- Heavy use of aliasing to core Vulkan names after promotion (KHR/EXT/NV aliases to core enums/types).
- Platform-scoped extensions in this chunk: `win32`, `ios`, `macos`, `metal`, `android`, `fuchsia`, `xlib_xrandr`, etc.
- Notable feature clusters present:
  - External resource interop: external memory/semaphore/fence (+ `*_win32`, `*_fd`, dma-buf, host pointers, Android AHardwareBuffer).
  - Rendering/pipeline evolution: renderpass2, imageless framebuffer, descriptor indexing, timeline semaphore, fragment shading rate, scalar block layout.
  - Ray tracing stack: `VK_KHR_acceleration_structure`, `VK_KHR_ray_tracing_pipeline`, `VK_KHR_ray_query`, plus legacy `VK_NV_ray_tracing`.
  - Debug/devtools: `VK_EXT_debug_utils`, performance query extensions, pipeline creation feedback.

### Dependencies and integration role
- Dependency expressions are complex boolean-like formulas (nested `+`, `,`, parentheses, version alternatives), requiring a capable parser.
- Feature enablement is multi-layered:
  - Extension presence (`VK_*_EXTENSION_NAME`)
  - Struct/feature chain (`VkPhysicalDevice*Features*` via `pNext`)
  - API version promotion (`promotedto`) and deprecation replacement (`deprecatedby`).
- In Qt’s Vulkan stack, this registry chunk serves as authoritative source data for generated bindings/metadata and extension capability mapping (inference from file role/path).

### Risks
- Alias/deprecation complexity can cause duplicate symbol handling bugs in generators.
- Platform/provisional guards (`platform=...`, `protect="VK_ENABLE_BETA_EXTENSIONS"`) can be mishandled if conditional emission is weak.
- Mixed ordering (e.g., extension IDs 348/349 appearing amid lower IDs) can break naive “sorted-by-number” assumptions.
- Reserved/disabled placeholders (`supported="disabled"`) must not leak into runtime-usable capability sets.

### Study notes
- Treat this file as declarative spec input, not runtime logic.
- For each extension, track:
  1. dependency expression,
  2. promoted/deprecated status,
  3. required feature structs for enablement,
  4. added commands and enum bits.
- Pay special attention to pNext-driven feature/property structs in this chunk; many APIs are unusable unless those feature bits are explicitly enabled.
