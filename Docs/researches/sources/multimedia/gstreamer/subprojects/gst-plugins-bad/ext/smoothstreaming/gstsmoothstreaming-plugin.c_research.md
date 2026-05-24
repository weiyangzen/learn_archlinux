# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/smoothstreaming/gstsmoothstreaming-plugin.c

Source group: `group-024331-93a582b85fa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstmssdemux.c`
- **Purpose:** Implements `mssdemux`, a `GstAdaptiveDemux` subclass that turns a Smooth Streaming manifest into dynamic audio/video source pads and drives fragment download/ABR/seek/live updates.
- **Important symbols/config:**
  - Type/registration: `G_DEFINE_TYPE (GstMssDemux, ..., GST_TYPE_ADAPTIVE_DEMUX)`, `GST_ELEMENT_REGISTER_DEFINE (mssdemux, ...)`.
  - Pad templates: sink `application/vnd.ms-sstr+xml`, dynamic `video_%02u` / `audio_%02u`.
  - Property: deprecated `max-queue-size-buffers` (`data_queue_max_size`).
  - Core vfuncs: `process_manifest`, `stream_update_fragment_info`, `stream_select_bitrate`, `seek`, `update_manifest_data`, `data_received`, live range/update interval hooks.
  - Protection handling: `gst_mss_demux_apply_protection_system()` rewrites caps to `application/x-cenc` and sets protection fields.
- **Dependencies:** GStreamer core, `adaptivedemux`, URI helpers, protection API, and local manifest API (`gstmssmanifest.*`).
- **Integration role:** Main runtime orchestrator between `GstAdaptiveDemux` scheduling/networking and MSS-specific manifest/fragment logic; sets caps/tags/events per stream and updates fragment URLs/timestamps.
- **Risks/edge cases:**
  - Base URL resolution relies on manifest URI/base URI correctness.
  - Live fragment parsing gate uses fixed `4096` byte threshold (`FIXME` indicates heuristic).
  - ABR quality switch for protected content fails hard if no decryptor is selectable.
  - Comment notes task-state locking requirements; concurrency mistakes here can destabilize stream tasks.
- **Study notes:** Start from `gst_mss_demux_setup_streams()` and `gst_mss_demux_stream_select_bitrate()` for pad/caps/DRM behavior; inspect `data_received()` path for live-fragment metadata update behavior.

### `gstmssdemux.h`
- **Purpose:** Public/internal declarations for MSS demux element and per-stream extension struct.
- **Important symbols/config:**
  - `GstMssDemuxStream` extends `GstAdaptiveDemuxStream` with `manifest_stream`.
  - `GstMssDemux` extends `GstAdaptiveDemux` with manifest/base URL, stream counters, queue-size property.
  - Type/check macros and `GST_ELEMENT_REGISTER_DECLARE (mssdemux)`.
- **Dependencies:** `gst/adaptivedemux`, `gstprotection`, `gstadapter`, `gstdataqueue`, and `gstmssmanifest.h`.
- **Integration role:** Contract surface linking demux implementation with plugin registration and manifest subsystem.
- **Risks/edge cases:** Header still carries deprecated queue-size property state; field-level ABI changes would affect plugin binary compatibility.
- **Study notes:** Treat this as the data model map when reading `gstmssdemux.c`.

### `gstmssfragmentparser.c`
- **Purpose:** Parses MSS ISOBMFF fragment headers (`moof`/`mdat`) to extract live timing extension boxes needed for look-ahead fragment discovery.
- **Important symbols/config:**
  - Parser lifecycle: `gst_mss_fragment_parser_init/clear/add_buffer`.
  - `add_buffer` validates structure: must see `moof`, then `mdat`, with first `traf` containing both `tfxd` and `tfrf`.
  - Uses `gst_isoff_parse_box_header` and `gst_isoff_moof_box_parse`.
- **Dependencies:** `gst/base/gstbytereader`, `gst/isoff` parser types via header.
- **Integration role:** Called by manifest stream live path to augment fragment timeline beyond static manifest entries.
- **Risks/edge cases:**
  - Assumes first `traf` carries required boxes.
  - Early parse failure leaves live expansion disabled for that fragment.
  - No incremental partial-box state machine; expects enough contiguous data in provided buffer.
- **Study notes:** Pair with `gst_mss_stream_parse_fragment()` in manifest code to see how parsed `tfrf` entries become appended fragments.

### `gstmssfragmentparser.h`
- **Purpose:** Declares lightweight parser state struct and API for MSS fragment header parsing.
- **Important symbols/config:**
  - `GstFragmentHeaderParserStatus` (`INIT`/`FINISHED`).
  - `GstMssFragmentParser` fields: `status`, parsed `GstMoofBox*`, `current_fourcc`.
- **Dependencies:** `gst/gst.h`, `gst/isoff/gstisoff.h`.
- **Integration role:** Shared contract used by `GstMssStream` to track whether current fragment header was parsed and to hold parsed box data.
- **Risks/edge cases:** Status model is minimal (binary); failure reasons are only via boolean return/logging.
- **Study notes:** Small but critical for live-only timeline extension logic.

### `gstmssmanifest.c`
- **Purpose:** Core MSS manifest/stream model: XML parsing, stream/quality/fragment indexing, caps derivation, URL templating, seek math, bitrate selection, live window handling, and live fragment list growth.
- **Important symbols/config:**
  - Manifest/stream internals: `GstMssManifest`, `GstMssStream`, `GstMssStreamFragment`, `GstMssStreamQuality`.
  - XML constants: `StreamIndex`, `QualityLevel`, `Bitrate`, `TimeScale`, `Duration`, `LookAheadFragmentCount`, etc.
  - Default timescale: `DEFAULT_TIMESCALE = 10000000`.
  - Live startup offset: `GST_MSSMANIFEST_LIVE_MIN_FRAGMENT_DISTANCE = 3`.
  - Caps builders:
    - Video: FourCC mapping (`H264/AVC1`, `WVC1`), optional `codec_data` from `CodecPrivateData`, H.264 SPS/PPS parsing for framerate.
    - Audio: FourCC/AudioTag mapping (`AACL`, `WmaPro/WMAP`, MP3/AAC), fallback to `WaveFormatEx`, AAC codec data synthesis.
  - URL template replacement via regex for `{bitrate}` and `{start time}` markers.
  - Live fragment expansion from `tfrf` entries using `gstmssfragmentparser`.
- **Dependencies:** `libxml2`, GStreamer core/base, codecparsers (`gsth264parser`), local fragment parser.
- **Integration role:** MSS-specific domain engine used by demux: provides stream list, caps, fragment URLs/time, ABR switching primitive, seek/range math, and manifest refresh updates.
- **Risks/edge cases:**
  - Several TODO/FIXME notes: bitrate-allocation algorithm is simplistic (per-stream same target), multi-stream live range bounding is approximate, reverse-playback reposition on fragment reload may be wrong.
  - Assumes stream order consistency across manifest reloads.
  - Hex parsing returns `NULL` on malformed data; codec-data robustness depends on upstream metadata quality.
  - Live fragment append avoids duplicates only by monotonic time comparison with last fragment.
- **Study notes:** Most important file for behavior correctness. Review `gst_mss_stream_seek`, `gst_mss_manifest_change_bitrate`, and `gst_mss_stream_parse_fragment` first.

### `gstmssmanifest.h`
- **Purpose:** Public interface for manifest/stream operations consumed by demux.
- **Important symbols/config:**
  - Opaque types: `GstMssManifest`, `GstMssStream`.
  - Stream type enum.
  - APIs for lifecycle, stream enumeration, timescale/duration, seek, bitrate selection, caps/fragment access, live adapter and live-fragment parsing hooks.
- **Dependencies:** GLib/GIO/GStreamer base adapter.
- **Integration role:** Boundary between demux control plane (`gstmssdemux.c`) and MSS data model/parser implementation (`gstmssmanifest.c`).
- **Risks/edge cases:** API exposes many mutable operations; caller ordering/state assumptions (active stream, current fragment) must be respected to avoid `GST_FLOW_ERROR`/invalid times.
- **Study notes:** Use as a function map when tracing call flow from adaptive-demux vfuncs.

### `gstsmoothstreaming-plugin.c`
- **Purpose:** Plugin entrypoint that registers the `mssdemux` element with GStreamer.
- **Important symbols/config:**
  - `plugin_init()` calls `GST_ELEMENT_REGISTER (mssdemux, plugin)`.
  - `GST_PLUGIN_DEFINE(..., smoothstreaming, "Microsoft's Smooth Streaming format support", ...)`.
- **Dependencies:** GStreamer plugin macros, `gstmssdemux.h`.
- **Integration role:** Thin glue enabling discovery/loading of the MSS demuxer in the plugin registry.
- **Risks/edge cases:** Minimal logic; failure mainly if element registration fails.
- **Study notes:** Low priority; useful only for plugin metadata/registration debugging.

### `meson.build`
- **Purpose:** Build wiring for smoothstreaming plugin sources, docs source list exposure, and conditional compilation on libxml2 availability.
- **Important symbols/config:**
  - Source/header lists include demux/manifest/fragment parser/plugin entry.
  - `xml28_dep = dependency('libxml-2.0', version: '>= 2.8', required: get_option('smoothstreaming'))`.
  - Library target `gstsmoothstreaming` built with `-DGST_USE_UNSTABLE_API`.
  - Links against `gst`, `gstadaptivedemux`, `gstcodecparsers`, `gsturidownloader`, `gstisoff`, `gio`, `libxml2`.
- **Dependencies:** Meson build options and multiple GStreamer sub-libs.
- **Integration role:** Ensures plugin is only built when required deps are present; registers sources for plugin/docs aggregation.
- **Risks/edge cases:** Missing `libxml2>=2.8` disables build path; reliance on unstable adaptive demux API can increase maintenance churn across GStreamer versions.
- **Study notes:** Check this first when plugin is absent from build artifacts or CI matrix differences occur.

