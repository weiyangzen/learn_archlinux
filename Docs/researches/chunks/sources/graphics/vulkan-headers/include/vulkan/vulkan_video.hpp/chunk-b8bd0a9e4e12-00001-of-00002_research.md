## `sources/graphics/vulkan-headers/include/vulkan/vulkan_video.hpp` (chunk `00001/00002`, bytes `0-262144`)

### Purpose
This generated header provides Vulkan-Hpp C++ wrappers for Vulkan Video “StdVideo” codec types. It bridges C structs/enums/constants from `vk_video/*` headers into typed C++ symbols under `vk::video` (or configured namespace), covering H.264/H.265/VP9/AV1 plus decode/encode variants.

### Important symbols and configuration
- Include/config gates:
  - `VULKAN_VIDEO_HPP` include guard.
  - `__has_include` fallback shim for compilers lacking it.
  - Optional include of `vulkan/vulkan.hpp` unless `VULKAN_HPP_CXX_MODULE` is set.
  - Conditional inclusion of codec C headers (`vulkan_video_codec_*`).
- Namespace control:
  - `VULKAN_HPP_VIDEO_NAMESPACE` defaults to `video`.
  - Exported in `VULKAN_HPP_NAMESPACE::VULKAN_HPP_VIDEO_NAMESPACE`.
- Feature gates by macro:
  - Large sections are compiled only if codec macros are defined (for example `VULKAN_VIDEO_CODEC_H264STD_H_`, `_DECODE_H_`, `_ENCODE_H_`).
- API surface pattern:
  - Constants mirrored as `VULKAN_HPP_CONSTEXPR_INLINE`.
  - `enum class` wrappers mapping to `STD_VIDEO_*` values.
  - Struct wrappers with:
    - `using NativeType = StdVideo...`
    - implicit conversion operators via `reinterpret_cast`
    - `operator==`/`operator!=`
    - `ArrayWrapper1D/2D` for fixed-size fields
    - pointer members to sub-structures (`p...`) for hierarchical bitstream metadata.
- Notable deprecation marker:
  - AV1 enum value alias `eBtUnspecified` marked deprecated in favor of `eUnspecified`.

### Dependencies
- Hard dependency on Vulkan-Hpp core types/macros from `vulkan/vulkan.hpp`.
- Soft/conditional dependency on codec-specific Khronos C headers in `vk_video/`.
- Relies on `StdVideo*` C ABI layouts and `VULKAN_HPP_*` utility macros/types (`ArrayWrapper*`, `VULKAN_HPP_NOEXCEPT`, etc.).

### Integration role
- Serves as the typed data model used by Vulkan video decode/encode extension structs in C++ code.
- Central interop layer between raw codec syntax elements (SPS/PPS, ref lists, loop filters, segmentation, film grain, etc.) and Vulkan command setup.
- Allows mixed C/C++ usage through implicit conversions to native `StdVideo*` forms.

### Risks and caveats
- ABI/layout sensitivity: heavy `reinterpret_cast` and bitfield usage assumes binary-compatible layout with C `StdVideo` structs.
- Pointer lifetime hazards: many members are raw pointers to sub-structures; caller must ensure storage validity.
- Build variability: symbol availability depends on which codec headers are present and which feature macros are defined.
- Compile-time weight: very large generated header can increase parse/build time.
- This chunk is partial and ends mid-definition (`EncodeAV1PictureInfoFlags`), so later helper code/traits may exist in chunk 2.

### Study notes
- Read by codec family: H264 → H265 → VP9 → AV1, and within each: common → decode → encode.
- Track naming convention: `StdVideoX` (C) ↔ `vk::video::X` (C++).
- Pay extra attention to:
  - Flag bitfields controlling optional syntax branches.
  - Array dimensions keyed by `STD_VIDEO_*` constants.
  - Pointer-linked sub-objects required to fully describe picture/sequence state.
