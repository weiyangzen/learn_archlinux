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
