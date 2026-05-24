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
