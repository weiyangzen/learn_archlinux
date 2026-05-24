### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-format.c` (chunk `0b5709a14cd7-00001-of-00002`)

**Purpose**
- Core format-conversion implementation for GStreamer raw video formats.
- Defines per-format `unpack_*`/`pack_*` routines used to map between storage layout and canonical internal pixel layouts (`AYUV`/`ARGB` for 8-bit, `AYUV64`/`ARGB64` for high bit depth).
- Declares the large static `formats[]` registry (`VideoFormat`) that maps `GstVideoFormat` to metadata (`GstVideoFormatInfo`), FOURCC, flags, subsampling, packing callbacks, and tiling metadata.

**Important symbols/configuration**
- Access/layout macros: `GET_PLANE_LINE`, `GET_COMP_LINE`, `GET_UV_420`, `GET_UV_410`, `IS_CHROMA_LINE_*`, `IS_ALIGNED`.
- Bit-depth/metadata macro families:
  - `DPTH*` (component depth/shift model)
  - `PSTR*` (pixel strides)
  - `PLANE*`, `OFFS*`, `SUB*` (plane mapping, offsets, chroma subsampling)
  - `TILE_*` (tile geometry/mode metadata)
  - `MAKE_*_FORMAT` macros (populate `formats[]` entries)
- Conversion flags used throughout:
  - `GST_VIDEO_PACK_FLAG_TRUNCATE_RANGE` (controls bit expansion behavior)
  - `GST_VIDEO_PACK_FLAG_INTERLACED` (affects chroma row mapping in subsampled formats)
- Public lookup helpers in this chunk:
  - `gst_video_format_from_masks()`
  - `gst_video_format_from_fourcc()`
  - `gst_video_format_from_string()`
  - `gst_video_format_to_fourcc()`, `gst_video_format_to_string()`
  - `gst_video_format_get_info()`, `gst_video_format_get_palette()`
  - `gst_video_format_info_component()`
  - `gst_video_format_info_extrapolate_stride()`

**Dependencies**
- Internal headers: `video-format.h`, `video-orc.h`.
- ORC-optimized kernels (`video_orc_*`) with scalar fallbacks for unaligned or special cases.
- GLib/GStreamer primitives/macros (`GST_READ/WRITE_*`, `GST_MAKE_FOURCC`, `G_BYTE_ORDER`, `g_return_*`, tile helpers).
- Tile addressing via `gst_video_tile_get_index()` and `GstVideoFormatInfo` tile fields.

**Integration role**
- This file is the authoritative bridge between caps/format IDs and byte-level memory operations.
- Used by higher-level frame APIs and conversion paths to interpret planes/strides correctly across:
  - packed YUV/RGB
  - planar/subsampled YUV
  - high bit depth (10/12/16)
  - palette formats
  - tiled vendor/complex layouts (e.g., `NV12_*_TILED`, `MT2110*`).

**Risks / fragile areas**
- Many odd-width and odd-`x` branches; easy off-by-one or chroma misalignment regressions.
- Several explicit limitations/TODOs:
  - `v210`: horizontal offsets unsupported (`GST_FIXME`).
  - `IYU1` and related paths contain `/* FIXME */`.
  - `MT2110T/R` unpack has `g_assert (x == 0)` (no horizontal offset support).
- Complex 10-bit packed formats (`*_10LE32`, `*_10LE40`, tiled 10-bit) rely on multi-state bit extraction; high bug surface.
- Palette encode path (`pack_RGB8P`) is explicitly approximate (“poor man’s palette”).
- Endianness split logic and mask-based detection (`gst_video_format_from_masks`) can be subtle for 24/32/64bpp edge cases.

**Study notes**
- Mentally model converters as: `storage bytes <-> canonical 4-component stream`, with chroma sharing controlled by subsampling macros.
- For debugging color issues, inspect:
  1. `formats[]` entry (planes/offsets/subsampling/flags),
  2. chosen `pack/unpack` function,
  3. `TRUNCATE_RANGE` behavior,
  4. endian read/write macros.
- For performance, check whether hot paths hit ORC functions or scalar fallback (alignment-sensitive).
