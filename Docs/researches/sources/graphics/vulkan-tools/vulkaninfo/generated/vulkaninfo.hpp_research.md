# Research: sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp/chunk-ce4a005e1998-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp/chunk-ce4a005e1998-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp/chunk-ce4a005e1998-00003-of-00004_research.md` |
| 4 | 786432-940402 | `Docs/researches/chunks/sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp/chunk-ce4a005e1998-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ce4a005e1998-00001-of-00004`

## Chunk Notes: `sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp` (bytes `0-262144`)

### Purpose
This generated header provides Vulkan/StdVideo value-to-text serialization helpers for `vulkaninfo` output.  
In this chunk, it is mostly enum/bitflag stringification plus `Dump*` wrappers that emit through a `Printer` abstraction.

### Important symbols and configuration
- `to_hex_str<T>(...)` and `to_hex_str(Printer&, ...)`: hex/numeric formatting with output-mode awareness.
- Repeated pattern:
  - `XxxString(enum)` -> canonical token string (with `UNKNOWN_* + numeric` fallback).
  - `DumpXxx(Printer&, name, value)` -> writes key/value via `Printer`.
- For bitmasks:
  - `XxxFlagBitsGetStrings(bits)` collects active flags.
  - `DumpXxxFlags(...)` prints arrays (special handling when value is `0`).
  - `DumpXxxFlagBits(...)` prints first matched symbolic bit.
- Strong output-mode branching by `OutputType`:
  - `json`: usually prefixes values with `VK_`.
  - `vkconfig_output`: special quoting behavior for some helpers.
  - text: raw symbolic tokens.
- Domain coverage in this chunk is broad: StdVideo (H264/H265/AV1/VP9), core Vulkan enums (`VkFormat`, `VkResult`, `VkImageLayout`, etc.), many video encode/decode and extension flags.
- Ends with a long block of forward declarations for `DumpVk*` struct dumpers.

### Dependencies
- Local includes: `vulkaninfo.h`, `outputprinter.h`.
- Uses `Printer`, `OutputType`, `ArrayWrapper`, and many Vulkan/StdVideo types/constants (`Vk*`, `STD_VIDEO_*`).
- Depends on generated API enum completeness from Khronos XML registry.

### Integration role
This file is a central formatting layer between raw queried Vulkan capabilities/properties and final rendered `vulkaninfo` output (human text, JSON, vkconfig-oriented output). Other code can call consistent `Dump*` functions without duplicating formatting logic.

### Risks / caveats
- Generated mega-file complexity: large switch/flag tables increase compile size and make manual edits brittle.
- Regeneration requirement: manual edits are likely overwritten.
- Unknown value behavior is string fallback with numeric suffix; useful for forward compatibility but can hide missing generator updates.
- Zero-bit behavior is inconsistent semantically across enums (`"None"` vs specific default tokens like `VIDEO_*_DEFAULT_KHR`), so consumers must not assume one convention.
- `to_hex_str` uses `std::setw(sizeof(T))` (bytes, not hex digit count), which may under-pad expected fixed-width hex output.

### Study notes
- Treat this as generated infrastructure, not hand-maintained business logic.
- When adding/changing enum output behavior, update generator inputs/templates (Khronos XML-driven pipeline), then regenerate.
- For parser consumers, rely on stable `VK_...` JSON token shape where present, and account for `UNKNOWN_*` fallbacks.

### Chunk 2: `chunk-ce4a005e1998-00002-of-00004`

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

### Chunk 3: `chunk-ce4a005e1998-00003-of-00004`

## Chunk Notes: `sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp` (bytes `524288-786432`)

### Purpose
This chunk is generated VulkanInfo plumbing for `pNext`-chain management and printing of:
- `VkPhysicalDeviceProperties2` extension/property structs
- `VkPhysicalDeviceMemoryProperties2` extension/property structs
- `VkPhysicalDeviceFeatures2` extension/feature structs

It builds query chains conditionally by extension/API version, then iterates returned structs and dispatches to `DumpVk*` printers.

### Important Symbols / Configuration
- Chain builders:
  - `phys_device_props2_chain::initialize_chain(...)`
  - `phys_device_mem_props2_chain::initialize_chain(...)`
  - `phys_device_features2_chain::initialize_chain(...)`
- Setup helpers:
  - `setup_phys_device_props2_chain(...)`
  - `setup_phys_device_mem_props2_chain(...)`
  - `setup_phys_device_features2_chain(...)`
- Iterators/printers:
  - `chain_iterator_phys_device_props2(...)`
  - `chain_iterator_phys_device_features2(...)` (partial in this chunk)
- Two-call vector prep:
  - `prepare_phys_device_props2_twocall_chain_vectors(...)`
  - `prepare_phys_device_mem_props2_twocall_chain_vectors(...)`
- Gating knobs:
  - `gpu.CheckPhysicalDeviceExtensionIncluded(...)`
  - `inst.CheckExtensionEnabled(...)`
  - `gpu.api_version` checks vs `VK_API_VERSION_1_1..1_4`
  - `show_promoted_structs` (prints/queries promoted + legacy names)
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS` for portability subset paths
  - JSON special-case skip for portability subset printing (`p.Type() != OutputType::json`)

### Dependencies
- Vulkan core/extension types and `VK_STRUCTURE_TYPE_*` constants.
- Local integration types: `AppGpu`, `AppInstance`, `Printer`.
- Generated dump functions: `DumpVkPhysicalDevice*`.
- STL + C runtime: `std::vector`, `std::unique_ptr`, `strcmp`, `reinterpret_cast`.

### Integration Role
This is the generated compatibility layer between runtime device capability discovery and user-facing output:
1. Build `pNext` chains from enabled extensions/promotions.
2. Query Vulkan with those chains (outside this chunk).
3. Traverse returned chain and print normalized or alias names (KHR/EXT/NV/QCOM/ARM, promoted core names).
4. Handle two-call array-backed fields for structs with count+pointer members.

### Risks / Maintenance Hotspots
- High drift risk: every new extension needs updates in multiple places (member, `sType`, chain include condition, iterator dispatch, naming aliases, optional two-call vectors).
- Alias/promotion complexity can cause duplicate/missing output if conditions are inconsistent.
- `pNext` ordering is generated but fragile if manual edits occur.
- Two-call vector sizing must be synchronized with count fields before second query call.
- `prepare_phys_device_mem_props2_twocall_chain_vectors()` returns `false` (currently no vector-backed payload there); callers must not assume `true`.
- Chunk ends mid-function (`...VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_UNIF...`), so full iterator coverage is not visible here.

### Study Notes
- Repeating pattern to learn:
  1. Declare struct field in chain container.
  2. Set `sType`.
  3. Conditionally append to `chain_members`.
  4. Link `pNext`.
  5. In iterator: `sType` match, choose display name based on promotion/alias, call `DumpVk...`, optionally print promoted/legacy alias when `show_promoted_structs`.
- Useful mental model: this file is generated “capability matrix glue,” not business logic.

### Chunk 4: `chunk-ce4a005e1998-00004-of-00004`

## Chunk Notes: `sources/graphics/vulkan-tools/vulkaninfo/generated/vulkaninfo.hpp` (chunk 4/4)

### Purpose
This chunk is the generated “capability plumbing” layer for `vulkaninfo`:
- Builds `pNext` chains for multiple Vulkan query families (surface/format/queue/video).
- Iterates returned chained structs and prints them via `DumpVk*` helpers.
- Enumerates supported video encode/decode profiles by combinatorially trying codec/profile/chroma/bit-depth combinations and keeping only supported ones.

### Important symbols and configuration
- Chain builders and iterators:
- `surface_capabilities2_chain`, `format_properties2_chain`, `queue_properties2_chain`
- `video_profile_info_chain`, `video_capabilities_chain`, `video_format_properties_chain`
- `setup_*_chain(...)`, `chain_iterator_* (...)`
- Placeholder two-call helpers currently inactive:
- `prepare_*_twocall_chain_vectors(...)` all return `false`.
- Promotion/alias naming logic based on API version + extension presence:
- Example: `VkFormatProperties3` vs `VkFormatProperties3KHR`, multiple KHR/EXT aliases.
- Platform gate:
- `#ifdef VK_USE_PLATFORM_WIN32_KHR` controls fullscreen-exclusive surface capability struct inclusion.
- Utility comparisons/formatting:
- `operator==` for surface/extents/format structs.
- `operator<<` for `VkExtent2D`/`VkExtent3D`.
- Format availability table:
- `format_ranges` maps API-version/extension gates to numeric `VkFormat` ranges.
- Video helpers:
- `is_video_format_same(...)` compares chained video format structs by `sType` and raw payload `memcmp`.
- `enumerate_supported_video_profiles(AppGpu&)` creates `AppVideoProfile` objects for H.264/H.265/VP9/AV1 decode and H.264/H.265/AV1 encode variants.

### Dependencies
- Vulkan C structs/constants (`Vk*`, `VK_STRUCTURE_TYPE_*`, extension name macros, codec/profile enums).
- Local framework types:
- `AppGpu`, `AppInstance`, `Printer`, `AppVideoProfile`.
- Generated print functions:
- `DumpVk...(...)` for each chained struct type.
- Runtime extension checks:
- `gpu.CheckPhysicalDeviceExtensionIncluded(...)`, `inst.CheckExtensionEnabled(...)`.

### Integration role
- Serves as generated glue between raw Vulkan querying and human-readable `vulkaninfo` output.
- Ensures query-time `pNext` chains only include extension-relevant structs.
- Supplies the video subsystem with exhaustive candidate profiles and format usages (decode output/DPB, encode input/DPB, quantization/emphasis maps), then filters by actual driver support via `AppVideoProfile::supported`.

### Risks / edge cases
- High combinatorial cost in `enumerate_supported_video_profiles` (many chroma/bit-depth/profile permutations), potentially slow on drivers with extensive video support.
- `is_video_format_same` uses `memcmp` on struct payloads; padding/undefined bytes can cause false mismatch if not fully initialized by producer.
- Chain comparison assumes same `pNext` ordering for equivalent results.
- All `prepare_*_twocall_chain_vectors` stubs are inactive (`false`), so any intended two-call vector-prep path is currently unimplemented here.
- Alias handling includes legacy typo-compatible names (e.g., `VariablePointerFeaturesKHR` vs `VariablePointersFeaturesKHR`), which is useful but fragile if naming rules change.

### Study notes
- The pattern repeats consistently:
- initialize `sType` -> conditionally append to `chain_members` -> link via `pNext` -> assign `start_of_chain`.
- Iterator side mirrors builder side: switch by `sType`, choose display name based on promotion/extension state, dump struct.
- Video profile enumeration is declarative via lambdas:
- per-codec profile-info chain creator
- per-codec capabilities chain creator
- per-usage format-property chain creator
- per-profile initializer (sets codec-specific profile enum flags)  
This is the core to understand if adding new Vulkan video extensions/codecs.
