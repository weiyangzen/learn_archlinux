## CHUNK: `sources/graphics/vulkan-headers/include/vulkan/vulkan_format_traits.hpp` (bytes `0-262144`)

### Purpose
- Generated Vulkan-Hpp trait header mapping `VULKAN_HPP_NAMESPACE::Format` to metadata used for format introspection.
- Provides constexpr-style utility queries for block geometry, memory size, component layout, and numeric interpretation.

### Important symbols/configuration
- Preprocessor/module wiring:
  - `VULKAN_FORMAT_TRAITS_HPP` include guard.
  - `VULKAN_HPP_CXX_MODULE` toggles `export` vs `#include <vulkan/vulkan.hpp>`.
  - Heavy use of `VULKAN_HPP_EXPORT`, `VULKAN_HPP_INLINE`, `VULKAN_HPP_CONSTEXPR_14`, `VULKAN_HPP_ASSERT`.
- Key functions defined in this chunk:
  - `blockExtent(Format)` -> block dimensions (`std::array<uint8_t,3>`), with compressed/packed special cases.
  - `blockSize(Format)` -> bytes per texel block.
  - `compatibilityClass(Format)` -> textual class (e.g. `"32-bit"`, `"BC7"`, `"D24S8"`).
  - `componentBits(Format, component)` -> per-component bit width.
  - `componentCount(Format)` -> number of logical components.
  - `componentName(Format, component)` -> channel names (`R/G/B/A/D/S`).
  - `componentNumericFormat(Format, component)` -> type tags (`UNORM`, `SNORM`, `UINT`, `SRGB`, etc.), partial in this chunk (truncated mid-function).
- Forward declarations show a larger API surface (plane helpers, color/depth format lists, compression flags, etc.) whose definitions are likely in later bytes/chunks.

### Dependencies
- Depends directly on Vulkan-Hpp core (`<vulkan/vulkan.hpp>`) for `Format` enum and helper macros.
- Uses STL containers/types: `std::array`, `std::vector`, `uint8_t`.
- Data source is Khronos Vulkan XML registry (generated file, not hand-maintained).

### Integration role
- Central metadata table for higher-level Vulkan code that needs deterministic format facts without runtime Vulkan queries.
- Likely used by allocators, image upload/conversion paths, validation helpers, and tooling that computes block footprint/plane interpretation.

### Risks
- Large generated `switch` tables are easy to misuse if callers assume unknown formats are impossible.
- Default behavior is inconsistent across functions:
  - Some defaults assert (`blockSize`, `compatibilityClass`).
  - Some silently return sentinel values (`componentBits/componentCount/componentName` return `0`/`""`).
  - This can mask unsupported-format bugs in release builds (asserts compiled out).
- Comment/behavior mismatch to watch: `componentBits` comment says compressed formats return `0`, but some compressed-like entries (e.g. EAC) have explicit nonzero bit values.
- String-return APIs (`const char *`) are lightweight but non-type-safe for downstream logic.

### Study notes
- Treat this file as generated truth-table data; avoid manual edits.
- When consuming these APIs, guard component index with `componentCount(format)` before calling per-component helpers.
- For robust callers, treat `0`/`""` returns as “unknown/unsupported” and fail fast.
- Compare remaining chunk(s) to confirm full definitions for declared helpers (`planeCount`, `isCompressed`, `getAllFormats`, etc.) and whether fallback semantics are consistent across the entire trait set.
