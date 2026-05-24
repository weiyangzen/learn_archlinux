## Chunk `chunk-ce4a005e1998-00002-of-00004` — `sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp`

### Purpose
This chunk is the core of the generated Vulkan structure pretty-printer layer for `vulkaninfo`: it declares/defines many `DumpVk*` functions that serialize Vulkan feature/property structs to a `Printer`, and starts the `phys_device_props2_chain` helper that builds a `VkPhysicalDeviceProperties2` `pNext` query chain based on supported extensions/API version.

### Important symbols and configuration
- `DumpVk*` functions (hundreds): one function per Vulkan struct/enum family, typically:
  - open scoped output via `ObjectWrapper`
  - set formatting width with `p.SetMinKeyWidth(...)`
  - print scalars (`PrintKeyValue`), bools (`PrintKeyBool`), strings (`PrintKeyString`)
  - recurse into nested dumpers (`DumpVkExtent2D`, `DumpVkShaderStageFlags`, etc.)
- `DumpVkPhysicalDeviceLimits` and `DumpVkPhysicalDeviceSparseProperties`: special formatting path for JSON vs text (`p.Type() == OutputType::json`).
- `phys_device_props2_chain`:
  - owns many property structs as members (e.g., `VkPhysicalDeviceVulkan14Properties`, `VkPhysicalDeviceRayTracingPipelinePropertiesKHR`)
  - includes backing vectors for variable-length fields (e.g., `pCopySrcLayouts`, `pLayeredApis`)
  - `initialize_chain(...)` sets every member’s `sType` and conditionally appends to `chain_members` if extension is present and/or promotion rules require it.
- Compile-time guards:
  - `#ifdef VK_USE_PLATFORM_WIN32_KHR` (Win32-only surface capability dump)
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS` (portability subset structs)

### Dependencies
- Vulkan headers/types/constants (`VkPhysicalDevice*`, `VK_STRUCTURE_TYPE_*`, extension name macros).
- Local output helpers: `Printer`, `ObjectWrapper`, `ArrayWrapper`, `OutputType`, `to_hex_str(...)`.
- GPU/context helpers: `AppInstance`, `AppGpu`, especially `AppGpu::CheckPhysicalDeviceExtensionIncluded(...)` and `gpu.api_version`.

### Integration role
This code is the generated translation layer between raw Vulkan query results and human/JSON output in `vulkaninfo`. The `phys_device_props2_chain` logic is critical for requesting optional property structs safely and only when relevant, then these `DumpVk*` functions render the retrieved results.

### Risks and sharp edges
- Generated duplication is intentional but high-churn; manual edits are likely to be overwritten.
- Correctness depends on strict `sType` initialization and extension gating; any mismatch can break `pNext` traversal or produce invalid queries.
- Promotion handling (`api_version < ... || show_promoted_structs`) can cause duplicate/omitted output if policy changes.
- Pointer/count handling is careful in shown code (`count==0 || ptr==nullptr` checks), but this pattern must remain consistent across all chunks.

### Study notes
- Read this as a schema-driven emitter, not hand-authored logic.
- For behavior changes, trace call sites that populate structs and invoke `DumpVk*`, plus code that consumes `phys_device_props2_chain::start_of_chain`.
- If auditing output discrepancies, prioritize:
  1. extension inclusion checks,
  2. API-version promotion conditions,
  3. pointer-backed array population paths.
