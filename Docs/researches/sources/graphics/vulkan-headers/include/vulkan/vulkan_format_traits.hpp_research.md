# Research: sources/graphics/vulkan-headers/include/vulkan/vulkan_format_traits.hpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-headers/include/vulkan/vulkan_format_traits.hpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-headers/include/vulkan/vulkan_format_traits.hpp/chunk-06c7b480f3fb-00001-of-00002_research.md` |
| 2 | 262144-428684 | `Docs/researches/chunks/sources/graphics/vulkan-headers/include/vulkan/vulkan_format_traits.hpp/chunk-06c7b480f3fb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-06c7b480f3fb-00001-of-00002`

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

### Chunk 2: `chunk-06c7b480f3fb-00002-of-00002`

### `sources/graphics/vulkan-headers/include/vulkan/vulkan_format_traits.hpp` (chunk `...00002-of-00002`)

**Purpose**
- This chunk is the trait/lookup backbone for Vulkan `Format` metadata in C++: component encoding, compression family, channel presence, packing, plane compatibility, plane geometry, and texel-block size.

**Important symbols and configuration**
- Per-format trait functions implemented as exhaustive `switch (Format)` tables:
  - `componentPlaneIndex(format, component)`
  - `componentsAreCompressed(format)` and `compressionScheme(format)`
  - Format catalogs: `getAllFormats()`, `getColorFormats()`, `getDepthFormats()`, `getDepthStencilFormats()`, `getStencilFormats()`
  - Channel tests: `hasAlphaComponent`, `hasBlueComponent`, `hasDepthComponent`, `hasGreenComponent`, `hasRedComponent`, `hasStencilComponent`
  - Derived predicates: `isColor`, `isCompressed`
  - Packing/layout: `packed(format)`, `texelsPerBlock(format)`
  - Multi-planar mapping: `planeCompatibleFormat(format, plane)`, `planeCount(format)`, `planeHeightDivisor(format, plane)`, `planeWidthDivisor(format, plane)`
- Includes many extension/vendor formats (`IMG`, `EXT`, `ARM`, `NV`) and 3D ASTC block variants.
- Behavior is guarded by `VULKAN_HPP_ASSERT` for invalid component/plane indices; fallback returns (`""`, `0`, `false`, `Format::eUndefined`) remain in non-assert paths.

**Dependencies**
- `Format` enum from Vulkan-Hpp headers.
- Vulkan-Hpp macros (`VULKAN_HPP_INLINE`, `VULKAN_HPP_CONSTEXPR_14`, `VULKAN_HPP_ASSERT`, namespace macro).
- `std::vector` for static cached format lists.

**Integration role**
- Central reference used by higher-level Vulkan-Hpp consumers to reason about format capabilities and layout without querying runtime driver properties.
- Especially important for image upload/validation logic involving compressed formats and multi-planar YCbCr sampling.

**Risks**
- High maintenance risk: many duplicated, manually synchronized tables across related predicates.
- Drift risk when new `Format` values are added: one function can be updated while another is missed.
- Silent fallback values in release builds may hide unsupported/invalid format usage.
- Consistency risk between overlapping functions (`compressionScheme` vs `componentsAreCompressed`, `getColorFormats` vs `has*Component`, `plane*` helpers vs `planeCompatibleFormat`).

**Study notes**
- Treat this file as generated-style canonical metadata, not algorithmic logic.
- For multi-planar formats, cross-check `planeCount` + `planeCompatibleFormat` + `planeWidthDivisor/planeHeightDivisor` together.
- ASTC/BC/ETC/EAC/PVRTC handling is normalized via scheme strings and `texelsPerBlock`; that is key for storage and footprint calculations.
