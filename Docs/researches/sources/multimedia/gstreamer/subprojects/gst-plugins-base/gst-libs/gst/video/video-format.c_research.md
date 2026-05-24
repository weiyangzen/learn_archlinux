# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-format.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-format.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-format.c/chunk-0b5709a14cd7-00001-of-00002_research.md` |
| 2 | 262144-267120 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-format.c/chunk-0b5709a14cd7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0b5709a14cd7-00001-of-00002`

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

### Chunk 2: `chunk-0b5709a14cd7-00002-of-00002`

## `video-format.c` (chunk `262144-267120`) — Raw format list generation and caps helpers

**Purpose**
- Builds and caches canonical `GstVideoFormat` arrays from string macros (`GST_VIDEO_FORMATS_ALL`, `GST_VIDEO_FORMATS_ANY`).
- Exposes public APIs to retrieve those arrays and construct `video/x-raw` `GstCaps` (optionally with `GstCapsFeatures`).

**Important symbols and behavior**
- `generate_video_formats(const gchar *formats)`: deserializes a list string into `GST_TYPE_LIST`, maps entries via `gst_video_format_from_string()`, asserts no `UNKNOWN`/`ENCODED`.
- Parser workaround: duplicates input string before `gst_value_deserialize()` due to known parser/static-string bug (issue link in comment).
- `gst_video_formats_raw(guint *len)`: one-time init via `GOnce`, returns cached raw formats.
- `gst_video_formats_any(guint *len)`: similar, but includes opaque/passthrough formats (e.g., `DMA_DRM`) via `GST_VIDEO_FORMATS_ANY`.
- `gst_video_make_raw_caps(...)`: thin wrapper to `_with_features`.
- `gst_video_make_raw_caps_with_features(...)`:
  - Validates `(formats && len>0) || (!formats && len==0)`.
  - Defaults to `gst_video_formats_raw()` when `formats == NULL`.
  - Encodes `format` field as `GST_TYPE_LIST` for multiple formats, string for single format.
  - Builds `video/x-raw` structure with broad ranges:
    - `width`: `1..G_MAXINT`
    - `height`: `1..G_MAXINT`
    - `framerate`: `0/1 .. G_MAXINT/1`
  - Applies optional caps features on index 0.

**Dependencies**
- GLib/GObject: `GValue`, `GOnce`, `g_once`, `g_return_val_if_fail`, `g_assert`, allocation helpers.
- GStreamer core/value/caps APIs: `gst_value_deserialize`, list helpers, `GstStructure`, `GstCaps`, `GstCapsFeatures`.
- Video format conversion helpers: `gst_video_format_from_string`, `gst_video_format_to_string`.

**Integration role**
- Central utility path for plugins/elements that need:
  - authoritative raw format enumerations,
  - generic `video/x-raw` template caps generation,
  - passthrough-compatible format lists via `*_any()`.

**Risks and edge cases**
- Heavy reliance on `g_assert` in generation path; malformed macro contents can abort in assert-enabled builds.
- Returned arrays are static cached pointers (`transfer none`); callers must not free/mutate.
- Broad caps ranges may require downstream narrowing to avoid over-advertising capabilities.
- Contract check forbids inconsistent `(formats,len)` combinations; misuse returns `NULL`.
- Single-format branch assumes valid index `formats[0]` after precondition.

**Study notes**
- Distinction between `raw` and `any` is important for negotiation vs passthrough template caps.
- `GOnce` pattern here is a standard thread-safe lazy singleton for immutable lookup data.
- The deserialize workaround indicates historical fragility in container-type parsing; keep in mind when refactoring string-backed value parsing paths.
