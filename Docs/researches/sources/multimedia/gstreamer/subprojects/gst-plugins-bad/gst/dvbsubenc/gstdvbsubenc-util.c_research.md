# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/gstdvbsubenc-util.c

Source group: `group-024447-62bc979a4260`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/gstdvbsubenc-util.c`

- **Purpose**: Core DVB subtitle payload builder. Converts AYUV frames to 8-bit paletted data, RLE-encodes pixel rows (2/4/8-bit modes), and emits DVB subtitle segments (page/region/CLUT/object/display/end).
- **Important symbols/configuration**:
  - Segment/pixel enums: `DVBSegmentType`, `DVBPixelDataType`, `DVB_SEGMENT_SYNC_BYTE`.
  - Palette path: `gst_dvbsubenc_ayuv_to_ayuv8p()`.
  - RLE encoders: `encode_rle2()`, `encode_rle4()`, `encode_rle8()`.
  - Segment writers: `dvbenc_write_object_data()`, `dvbenc_write_clut()`, `dvbenc_write_region_segment()`, `dvbenc_write_display_definition_segment()`.
  - Top-level packet builder: `gst_dvbenc_encode()`.
  - Compile-time hacks: `HACK_2BIT`, `HACK_4BIT` (disabled by default).
- **Dependencies**:
  - GStreamer base helpers: `GstByteWriter`, `GstBitWriter`, `GstVideoFrame`.
  - GLib containers/sort: `GArray`.
  - Embedded `libimagequant` for palette reduction when color count exceeds `max_colours`.
- **Integration role**:
  - Called by element logic (`gstdvbsubenc.c`) after cropping region and preparing paletted frame.
  - Produces `subpicture/x-dvb` private PES-style payload (prefixed `0x2000`) ready for muxing.
- **Risks / caveats**:
  - Documented FIXME: AYUV is fed into RGBA-oriented quantization callback; palette quality may be suboptimal.
  - Large object-data overflow is only detected (`> 65535`) and fails; splitting is not implemented.
  - Limited error checking around quantizer allocation/results (`liq_*` calls assumed successful).
  - 8-bit EOL writes two `0x00` bytes per spec; comment notes historical ffmpeg incompatibility.
- **Study notes**:
  - Color depth is chosen strictly by `nb_colours` thresholds (`<=4`, `<=16`, else 8-bit).
  - Object data is interlaced-field encoded (top and bottom fields separately), then length fields backpatched.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/gstdvbsubenc.c`

- **Purpose**: GStreamer element implementation (`dvbsubenc`) that accepts AYUV frames and outputs DVB subtitle packets.
- **Important symbols/configuration**:
  - GObject properties:
    - `max-colours` (1..256, default 16) controls palette reduction target.
    - `ts-offset` applies src pad timestamp offset.
  - Pad caps:
    - Sink: `video/x-raw, format=AYUV`.
    - Src: `subpicture/x-dvb` (+ width/height/framerate at runtime).
  - Processing path:
    - `find_largest_subregion()` detects non-transparent bounds (alpha != 0).
    - `create_cropped_frame()` copies that rectangle into a new frame.
    - `process_largest_subregion()` quantizes + encodes via util functions.
    - `gst_dvb_sub_enc_generate_end_packet()` emits explicit subtitle end packets.
- **Dependencies**:
  - GStreamer core/video APIs (pads, events, frame map/unmap, caps negotiation).
  - Internal util APIs from `gstdvbsubenc-util.c`: `gst_dvbsubenc_ayuv_to_ayuv8p()`, `gst_dvbenc_encode()`.
- **Integration role**:
  - Runtime encoder in pipeline (e.g., with `textrender` upstream and `mpegtsmux` downstream).
  - Maintains `object_version`, `display_version`, and `current_end_time` state across buffers/events.
- **Risks / caveats**:
  - Only largest visible region is encoded; multi-region subtitles are explicitly TODO.
  - If input duration/PTS is invalid, end-of-subtitle scheduling may not occur.
  - `SEGMENT` event is copied but not used meaningfully (currently pass-through behavior).
  - Memory/copy overhead from full crop buffer + paletted buffer allocation per input frame.
- **Study notes**:
  - Subtitle end packet is emitted when next timestamp (or GAP progression) passes `current_end_time`.
  - Caps changes bump `display_version`, forcing downstream display-definition updates in encoded packets.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/gstdvbsubenc.h`

- **Purpose**: Public/internal interface for the `dvbsubenc` element and shared structs/functions.
- **Important symbols/configuration**:
  - Type macros and registration declarations for `GstDvbSubEnc`.
  - `SubpictureRect` struct: paletted frame pointer, color count, and placement (`x`,`y`).
  - `GstDvbSubEnc` state fields: pad handles, input video info, version counters, `max_colours`, timestamp offset, scheduled end time.
  - Exposed helpers:
    - `gst_dvbsubenc_ayuv_to_ayuv8p()`
    - `gst_dvbenc_encode()`
- **Dependencies**:
  - `gst/gst.h`, `gst/video/video.h`.
- **Integration role**:
  - Shared contract between element implementation and encoding utility module.
- **Risks / caveats**:
  - API assumes caller-managed frame mapping/lifetime (easy misuse if map/unmap discipline breaks).
- **Study notes**:
  - `SubpictureRect` is the key handoff unit from element-level region detection to bitstream encoder.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/dvbsubenc/meson.build`

- **Purpose**: Build definition for the `dvbsubenc` plugin and bundled libimagequant sources.
- **Important symbols/configuration**:
  - `subenc_sources`: `gstdvbsubenc.c`, `gstdvbsubenc-util.c`.
  - `libimagequant_sources`: vendored quantization implementation files.
  - Feature gate: `if get_option('dvbsubenc').disabled() subdir_done()`.
  - Local flags: `-DLIQ_PRIVATE=` plus warning suppressions for pragmas/aggregate-return.
  - Library target: `library('gstdvbsubenc', ...)`, installed to plugin dir.
- **Dependencies**:
  - `gstbase_dep`, `gstvideo_dep`, `libm`.
  - Include dirs: `configinc`, `libsinc`.
- **Integration role**:
  - Registers source/header docs into `plugin_sources` map and builds installable GStreamer plugin module.
- **Risks / caveats**:
  - Bundling libimagequant source increases maintenance/security update burden versus external dependency.
  - Warning suppressions may hide portability/compiler-signal issues.
- **Study notes**:
  - `LIQ_PRIVATE` redefinition suggests symbol visibility is coordinated with GStreamer’s existing hidden-visibility setup.

