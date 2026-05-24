# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-converter.h

Source group: `group-024783-0d2d610d5ae3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-chroma.c`
- **Purpose:** Implements chroma-site string conversion and a `GstVideoChromaResample` engine for horizontal/vertical chroma up/downsampling (2x/4x, cosited/non-cosited, interlaced variants).
- **Important symbols/config:**
  - `gst_video_chroma_site_from_string()`, `gst_video_chroma_site_to_string()`, deprecated wrappers.
  - `_GstVideoChromaResample` with `h_resample`/`v_resample` function pointers.
  - Large macro-generated filter kernels (`FILT_*`, `MAKE_*`) and ORC-assisted functions (`video_orc_*`).
  - Lookup tables `h_resamplers[]` and `v_resamplers[]` map computed indices to concrete kernels.
- **Dependencies:** GLib/GObject flags reflection (`GFlagsClass`), GStreamer debug/type system, `video-orc.h` SIMD helpers, `video-format.h` format enums.
- **Integration role:** Core low-level chroma stage used by higher video conversion paths when converting subsampled chroma layouts.
- **Risks/limitations:**
  - Many vertical/cosited/interlaced paths are `/* FIXME */` placeholders in tables.
  - `method` is stored but not used to choose kernels here.
  - `gst_video_chroma_resample_new()` only accepts `AYUV`/`AYUV64`.
  - Index arithmetic for table dispatch is compact but brittle if enum/table layout changes.
- **Study notes:** Start from `gst_video_chroma_resample_new()` index math, then inspect `v_resamplers` entries marked “IMPLEMENT ME” to understand current behavioral gaps.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-chroma.h`
- **Purpose:** Public API/types for chroma siting and chroma resampling.
- **Important symbols/config:** `GstVideoChromaSite`, `GstVideoChromaMethod`, `GstVideoChromaFlags`, `gst_video_chroma_resample_*` lifecycle/API.
- **Dependencies:** `gst/video/video-format.h` (for `GstVideoFormat`), GStreamer visibility macros (`GST_VIDEO_API`).
- **Integration role:** Contract used by converters/packers to request chroma-site-aware scaling.
- **Risks/limitations:** API exposes method/flags richness, but implementation coverage in `.c` is partial for several combinations.
- **Study notes:** Enum values are bitflags; aliases (`JPEG`, `MPEG2`, `DV`) are semantic presets over base bits.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-color.c`
- **Purpose:** Colorimetry parsing/formatting, range scaling, transfer encode/decode, primaries info/equivalence, and ISO/H.273 mapping helpers.
- **Important symbols/config:**
  - Colorimetry table (`colorimetry[]`) with named presets (`bt709`, `bt2100-pq`, etc.).
  - `gst_video_color_range_offsets()` computes per-component offset/scale from bit depth/range.
  - `gst_video_transfer_function_encode()/decode()` includes SDR + PQ (`SMPTE2084`) + HLG (`ARIB_STD_B67`).
  - `*_to_iso()` / `*_from_iso()` conversion functions.
  - Equivalence helpers: `gst_video_colorimetry_is_equivalent()`, `gst_video_transfer_function_is_equivalent()`.
- **Dependencies:** math (`pow/log/exp`), video enums/types from `video-color.h`.
- **Integration role:** Canonical color math/metadata bridge for negotiation, conversion decisions, and standards mapping.
- **Risks/limitations:**
  - Functions generally assume sensible input ranges; little clamping/validation for out-of-range floating values.
  - ISO mapping collapses unknown/unrepresented enums to fallback values (often `2`).
- **Study notes:** The equivalence logic intentionally treats BT.601/709/2020-10 as interchangeable in many pipelines.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-color.h`
- **Purpose:** Public definitions for color range/matrix/transfer/primaries/colorimetry and related APIs.
- **Important symbols/config:** enums, predefined colorimetry string macros, ISO conversion APIs, equivalence APIs.
- **Dependencies:** `video-format.h` for format info in range-offset calculation.
- **Integration role:** Shared ABI surface for color metadata and conversion behavior across video elements.
- **Risks/limitations:** Enum ordinal values are internal API; comments in `.c` note long-term desire for explicit numbering alignment with standards.
- **Study notes:** Use this header as the type map; behavior details live in `video-color.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-converter.h`
- **Purpose:** Public configuration surface for `GstVideoConverter`.
- **Important symbols/config:**
  - String option keys (`GST_VIDEO_CONVERTER_OPT_*`) for resampling, chroma mode, matrix/gamma/primaries mode, dithering, crop/placement, border fill, alpha, threading, async tasks.
  - Mode enums: `GstVideoAlphaMode`, `GstVideoChromaMode`, `GstVideoMatrixMode`, `GstVideoGammaMode`, `GstVideoPrimariesMode`.
  - Converter API: create/free/config/frame transform/meta transform.
- **Dependencies:** `gst/video/video.h` umbrella types (`GstVideoInfo`, `GstVideoFrame`, `GstTaskPool`).
- **Integration role:** Main high-level conversion control plane used by elements like colorspace/scaler converters.
- **Risks/limitations:** Option keys are stringly-typed; mis-typed keys silently degrade to defaults in many consumers.
- **Study notes:** This header defines policy knobs, not algorithms.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-dither.c`
- **Purpose:** Implements line-based dithering/quantization helper (`GstVideoDither`) with multiple algorithms.
- **Important symbols/config:**
  - Methods: none, vertical error, Floyd–Steinberg, Sierra Lite, Bayer ordered.
  - Internal state: `func` callback, per-component `mask/shift`, ORC masks, `errors` buffers.
  - Constructor `gst_video_dither_new()` selects algorithm and allocates state.
- **Dependencies:** ORC kernels (`video-orc.h`), GLib memory/utilities.
- **Integration role:** Used during bit-depth reduction and controlled quantization in conversion pipelines.
- **Risks/limitations:**
  - Format support is limited to `AYUV/ARGB` and `AYUV64/ARGB64`.
  - Quantizer handling assumes powers of two (`count_power`), called out by FIXME.
  - `GST_VIDEO_DITHER_FLAG_INTERLACED` exists but is not meaningfully handled here.
- **Study notes:** `setup_bayer()` precomputes tiled threshold planes for speed; error-diffusion paths keep rolling per-line error buffers.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-dither.h`
- **Purpose:** Public API/types for dithering utility.
- **Important symbols/config:** `GstVideoDitherMethod`, `GstVideoDitherFlags`, `gst_video_dither_new/free/line`.
- **Dependencies:** `video-format.h` for format enum, prelude/API macros.
- **Integration role:** Exposes dithering stage as reusable utility for converter internals/clients.
- **Risks/limitations:** Header docs mention interlaced flag, but implementation support is limited.
- **Study notes:** API is line-oriented (`x`, `y`, `width`) so caller owns frame traversal order.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-event.c`
- **Purpose:** Defines custom video events and parsers for still-frame signaling and force-key-unit control.
- **Important symbols/config:**
  - Still-frame event: `"GstEventStillFrame"` + `"still-state"`.
  - Force-key-unit event: `"GstForceKeyUnit"` for upstream/downstream variants.
  - Parse helpers adjust `running-time` with `gst_event_get_running_time_offset()`.
- **Dependencies:** Core `GstEvent`/`GstStructure`.
- **Integration role:** Control-plane signaling between muxers/encoders/parsers/sinks for keyframe requests and freeze-state handling.
- **Risks/limitations:** Parsers are tolerant (defaults for missing fields), which improves robustness but can mask malformed event producers.
- **Study notes:** `gst_video_event_is_force_key_unit()` only checks type/name; direction-specific data validation is in dedicated parse functions.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-event.h`
- **Purpose:** Public declarations for video custom event creation/parsing.
- **Important symbols/config:** constructors/parsers for still-frame and force-key-unit events; `gst_video_event_is_force_key_unit()`.
- **Dependencies:** GStreamer core + prelude API visibility.
- **Integration role:** Stable interface for event interoperability among elements.
- **Risks/limitations:** Caller must pick correct parser by event direction (`CUSTOM_UPSTREAM` vs `CUSTOM_DOWNSTREAM`).
- **Study notes:** Use parse return value strictly before reading out-params.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-format.h`
- **Purpose:** Central registry of raw video formats, per-format metadata model, and format/caps utility APIs.
- **Important symbols/config:**
  - Huge `GstVideoFormat` enum and `GST_VIDEO_FORMAT_LAST`.
  - `GstVideoFormatInfo` descriptor (components, planes, strides, subsampling, tiling, pack/unpack hooks).
  - Macro suite for querying format traits and geometry.
  - Caps helper macros (`GST_VIDEO_CAPS_MAKE*`) and `GST_VIDEO_FORMATS_ALL/ANY`.
- **Dependencies:** `video-enumtypes.h`, `video-tile.h`, `video-chroma.h`.
- **Integration role:** Foundational typing/geometry layer for all video memory access, negotiation, conversion.
- **Risks/limitations:** Enum append-only discipline is critical; comments explicitly require updating `GST_VIDEO_FORMAT_LAST` on additions.
- **Study notes:** The “ALL formats” ordering encodes a quality-preference heuristic used in negotiation.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-frame.c`
- **Purpose:** Maps `GstBuffer` data into `GstVideoFrame` views and provides plane/frame copy helpers.
- **Important symbols/config:**
  - `gst_video_frame_map_id()` handles meta-aware and fallback contiguous mapping paths.
  - Interlace/frame flags synthesized from `GstVideoInfo` + buffer flags.
  - `gst_video_frame_unmap()` safely handles mapped/unmapped states.
  - `gst_video_frame_copy_plane()` handles normal and tiled formats; palette special-case.
- **Dependencies:** `video.h`, `video-tile.h`, `gstvideometa.h`, core map APIs.
- **Integration role:** Core data-access abstraction used by most software video processing elements.
- **Risks/limitations:**
  - `GST_VIDEO_FRAME_MAP_FLAG_NO_REF` shifts lifetime responsibility to caller.
  - Copy logic assumes matching format and `dest` <= `src` dimensions.
  - Complex packed formats rely on stride fallback heuristics when component pstride is zero.
- **Study notes:** Read map/unmap pairing carefully; it is designed to support both single-memory and per-plane-meta-backed buffers.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-frame.h`
- **Purpose:** Public `GstVideoFrame` struct, frame/buffer flags, mapping APIs, and convenience macros.
- **Important symbols/config:** `GstVideoFrameFlags`, `GstVideoBufferFlags`, `GstVideoFrameMapFlags`, `GST_VIDEO_FRAME_*` access macros, auto-cleanup support.
- **Dependencies:** `video-format.h`, `video-info.h`, `video-enumtypes.h`.
- **Integration role:** Primary ergonomic interface for safe pixel access in plugins.
- **Risks/limitations:** Some flags are bit-subsets (`TOP_FIELD`/`BOTTOM_FIELD`), requiring dedicated macros for correct checks.
- **Study notes:** `GST_VIDEO_FRAME_INIT` + auto cleanup helps avoid unmap leaks.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-hdr.c`
- **Purpose:** HDR utilities covering format string conversion, static HDR metadata parse/serialize/caps IO, dynamic HDR meta (`GstVideoHDRMeta`), and HDR10+ payload parsing.
- **Important symbols/config:**
  - `gst_video_hdr_format_to_string()/from_string()`.
  - Mastering display and content light level helpers (`*_from_string`, `*_to_string`, caps add/read, equality).
  - Custom `GstMeta` registration/copy/free for dynamic HDR payload.
  - `gst_video_hdr_parse_hdr10_plus()` bit-level parser with many structural validations.
- **Dependencies:** `gst/base/gstbitreader.h`, caps/meta APIs, `video-hdr.h`.
- **Integration role:** Bridges HDR signaling between container/codec metadata and GStreamer caps/buffers.
- **Risks/limitations:**
  - HDR10+ parser is strict; unexpected but possibly forward-compatible payload shapes will fail.
  - Dynamic HDR meta copies payload buffers, increasing per-buffer memory overhead.
- **Study notes:** Parser enforces CTA/SMPTE constraints (fixed distribution indices/counts, window limits), good for conformance checking.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-hdr.h`
- **Purpose:** Public HDR API/types for static and dynamic metadata.
- **Important symbols/config:**
  - `GstVideoHDRFormat`, HDR10+ limits/constants.
  - `GstVideoHDRMeta` API/type macros and add/get APIs.
  - Static metadata structs: `GstVideoMasteringDisplayInfo`, `GstVideoContentLightLevel`.
  - Dynamic metadata structs: `GstVideoColorVolumeTransformation`, `GstVideoHDR10Plus`.
- **Dependencies:** GStreamer core/meta and video prelude macros.
- **Integration role:** ABI for passing HDR metadata through caps and buffers.
- **Risks/limitations:** HDR10+ structs expose many fixed-size arrays; callers must trust parser bounds and not fill manually without validation.
- **Study notes:** Use parser helpers instead of direct struct population for external bitstream data.

