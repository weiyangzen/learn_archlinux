# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/gstcodectimestamper.h

Source group: `group-024444-441c65375738`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/gstcodectimestamper.c`
- **Purpose**: Abstract base `GstElement` that normalizes/derives DTS from PTS for reorder-capable codecs by buffering frames in a configurable window and emitting ordered output.
- **Important symbols/configuration**:  
  `GstCodecTimestamperPrivate` (queue/event/timestamp state), `gst_codec_timestamper_chain()`, `gst_codec_timestamper_set_window_size()`, `gst_codec_timestamper_output_frame()`, `time_adjustment` hack (`min_pts` at 1000h) to avoid negative DTS behavior, latency reporting via `GST_QUERY_LATENCY`.
- **Dependencies**: GStreamer core/base APIs, `GstVecDeque`, `GArray`, `GRecMutex`, segment/event/query infrastructure.
- **Integration role**: Parent class for codec-specific timestamper subclasses (H.264/H.265) that provide `set_caps` and `handle_buffer` parsing logic; base class handles pad setup, buffering, DTS/PTS assignment, event serialization, state transitions, latency updates.
- **Risks/limitations**:  
  TODOs explicitly note missing reverse playback and POC-based PTS correction; possible O(n log n) cost from sorting `timestamp_queue` per frame; assumes non-negative segment rate; timestamp workaround may mask upstream timing issues.
- **Study notes**: Focus on the contract between `handle_buffer()` (subclass) and queue/window logic (base). `window_size` controls both reorder buffering and latency signaling.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/gstcodectimestamper.h`
- **Purpose**: Public abstract type/interface for codec timestamper elements.
- **Important symbols/configuration**:  
  `GstCodecTimestamper` instance struct (sink/src pads + private ptr), class vfuncs: `start`, `stop`, `set_caps`, `get_sink_caps`, `handle_buffer`; exported `gst_codec_timestamper_set_window_size()`.
- **Dependencies**: `gst/gst.h` object/type macros.
- **Integration role**: Defines subclass extension points used by H.264/H.265 implementations.
- **Risks/limitations**: API is extensible but subclass correctness is critical; wrong `handle_buffer`/window updates can destabilize DTS logic.
- **Study notes**: Treat this as the base ABI boundary; subclass work should only touch vfunc hooks and codec-specific parsing state.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/gsth264timestamper.c`
- **Purpose**: Concrete H.264 timestamper that parses SPS/codec_data to infer reorder depth and configure base window size.
- **Important symbols/configuration**:  
  `GstH264Timestamper` (`parser`, `packetized`, `nal_length_size`), `gst_h264_timestamper_set_caps()`, `gst_h264_timestamper_handle_buffer()`, `gst_h264_timestamper_process_sps()`, H.264 level table (`level_limits_map`) and `h264_level_to_max_dpb_mbs()`.
- **Dependencies**: `gst/codecparsers/gsth264parser.h`, AU-aligned `video/x-h264` caps, codec_data parsing (`avc`/`avc3` and byte-stream handling).
- **Integration role**: Supplies codec intelligence to base timestamper: extracts max reorder frames (via VUI/DPB logic) then calls `gst_codec_timestamper_set_window_size()`.
- **Risks/limitations**:  
  Partial parsing scope (TODO for PPS/slice/POC); parser errors are largely non-fatal during buffer handling; inferred DPB/reorder values may be conservative or profile-dependent fallback.
- **Study notes**: Key behavior is SPS-driven window sizing, not per-frame decode-order reconstruction.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/gsth264timestamper.h`
- **Purpose**: Final type declaration/registration surface for `h264timestamper`.
- **Important symbols/configuration**: `G_DECLARE_FINAL_TYPE(...)`, `GST_ELEMENT_REGISTER_DECLARE(h264timestamper)`.
- **Dependencies**: `gstcodectimestamper.h`, GObject type system.
- **Integration role**: Enables plugin registration and downstream type usage.
- **Risks/limitations**: Minimal; mostly declaration glue.
- **Study notes**: Useful for mapping element name/type to implementation file quickly.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/gsth265timestamper.c`
- **Purpose**: Concrete H.265 timestamper; parses SPS (and hvcC) to derive reorder depth and configure base DTS buffering.
- **Important symbols/configuration**:  
  `GstH265Timestamper` state, `gst_h265_timestamper_set_caps()`, `gst_h265_timestamper_handle_buffer()`, `gst_h265_timestamper_process_sps()` using `sps->max_num_reorder_pics[max_sub_layers_minus1]`.
- **Dependencies**: `gst/codecparsers/gsth265parser.h`, AU-aligned `video/x-h265` caps, `hvc1`/`hev1`/byte-stream format handling.
- **Integration role**: H.265-specific provider for base class window sizing and NAL parsing lifecycle.
- **Risks/limitations**:  
  Same TODO gap for POC/PTS correction; parse failures during live buffer scan are tolerated; warning string in VPS path says “Failed to parse SPS” (minor logging inconsistency).
- **Study notes**: Simpler than H.264 path because reorder-frame info is directly available from SPS arrays.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/gsth265timestamper.h`
- **Purpose**: Final type declaration/registration surface for `h265timestamper`.
- **Important symbols/configuration**: `G_DECLARE_FINAL_TYPE(...)`, `GST_ELEMENT_REGISTER_DECLARE(h265timestamper)`.
- **Dependencies**: `gstcodectimestamper.h`.
- **Integration role**: Header-level bridge for plugin/type system exposure.
- **Risks/limitations**: Declaration-only.
- **Study notes**: Mirrors H.264 header structure for consistency.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/meson.build`
- **Purpose**: Build and install definition for the `codectimestamper` plugin library.
- **Important symbols/configuration**:  
  `codectimestamper_sources/headers`, option gate `get_option('codectimestamper').disabled()`, library target `gstcodectimestamper`, compile flag `-DGST_USE_UNSTABLE_API`, deps `gstcodecparsers_dep`, `gstbase_dep`, `gstvideo_dep`.
- **Dependencies**: Meson build graph and gst-plugins-bad shared variables (`plugin_sources`, `plugins_install_dir`, etc.).
- **Integration role**: Registers docs sources and produces loadable plugin shared library.
- **Risks/limitations**: Build disabled by feature option; unstable API define indicates potential churn sensitivity.
- **Study notes**: Dependency list confirms parser-heavy runtime design.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codectimestamper/plugin.c`
- **Purpose**: Plugin entrypoint registering both elements with GStreamer.
- **Important symbols/configuration**: `plugin_init()`, `GST_ELEMENT_REGISTER(h264timestamper, ...)`, `GST_ELEMENT_REGISTER(h265timestamper, ...)`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies**: H.264/H.265 timestamper headers and GStreamer plugin macros.
- **Integration role**: Runtime discovery hook; without this file elements are not exposed to `gst-inspect`/pipelines.
- **Risks/limitations**: If either registration path breaks, plugin load succeeds only if init still returns true, so runtime element availability should be validated.
- **Study notes**: Keep aligned with element type names/macros when refactoring class names.

