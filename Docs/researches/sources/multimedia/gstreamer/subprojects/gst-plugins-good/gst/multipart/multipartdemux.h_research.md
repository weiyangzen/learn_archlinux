# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multipart/multipartdemux.h

Source group: `group-025005-434890634aca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multipart/meson.build`
- **Purpose**: Build wiring for the `multipart` GStreamer plugin library (`gstmultipart`) and plugin source metadata registration.
- **Important symbols/config**: `multipart_sources`, `multipart_headers`, `plugin_sources['multipart']`, `get_option('multipart').disabled()`, `library('gstmultipart', ...)`, `plugins += [gstmultipart]`.
- **Dependencies**: Build-time dependency on `gstbase_dep`; uses shared compile args `gst_plugins_good_args` and `configinc`.
- **Integration role**: Controls whether multipart elements are built/installed into `plugins_install_dir`; contributes source list for plugin/docs tooling via `plugin_sources`.
- **Risks**: If Meson option `multipart` is disabled, subdir exits early with no plugin artifacts; downstream pipelines depending on `multipartdemux`/`multipartmux` will be missing.
- **Study notes**: Confirm where `plugin_sources` is consumed (docs/introspection/registry generation) to understand impact of path aggregation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multipart/multipart.c`
- **Purpose**: Plugin entrypoint that registers multipart elements with GStreamer.
- **Important symbols/config**: `plugin_init`, `GST_ELEMENT_REGISTER(multipartdemux, plugin)`, `GST_ELEMENT_REGISTER(multipartmux, plugin)`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies**: GStreamer core (`<gst/gst.h>`) plus local element headers.
- **Integration role**: Bridges the shared library load to element factory availability (`multipartdemux`, `multipartmux`).
- **Risks**: `ret |= ...` means init succeeds if *either* registration succeeds; partial registration could still report plugin init success.
- **Study notes**: Verify intended success policy against other plugins (often both registrations are expected).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multipart/multipartdemux.c`
- **Purpose**: Demultiplex `multipart/x-mixed-replace` streams into dynamic source pads by detected MIME type.
- **Important symbols/config**:  
  - Properties: `boundary` (autodetect if `NULL`), `single-stream` (emit `no-more-pads` after first stream).  
  - Pad templates: sink `multipart/x-mixed-replace`, dynamic src `src_%u` with `ANY` caps.  
  - Core parsing/data path: `multipart_parse_header`, `multipart_find_boundary`, `gst_multipart_demux_chain`.  
  - MIME->caps mapping table (`gstnames`) for `audio/basic` and G.726 variants.
- **Dependencies**: `GstAdapter` for streaming parse state, GObject properties/lifecycle, dynamic pads/events/tags/segments.
- **Integration role**: Typical bridge from HTTP/camera multipart streams into decoder branches; creates per-MIME pads and pushes parsed payload buffers.
- **Risks**:  
  - Header parsing is manual and fragile; offset assumptions around `Content-Type:` formatting can misparse uncommon formatting.  
  - `content_length` parsed via `g_ascii_strtoull` but stored in `gint` (`content_length`) may truncate large values.  
  - Dynamic pad creation keyed by MIME string can proliferate pads for varying/malformed MIME values.  
  - Timestamp handling drops repeated timestamps (`GST_CLOCK_TIME_NONE`), which can affect downstream timing behavior.
- **Study notes**: Trace reset behavior in `PAUSED->READY` (boundary/mime/adapter/pads/group-id cleared) and `DISCONT` propagation for robustness under network interruptions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multipart/multipartdemux.h`
- **Purpose**: Type/state declarations for `GstMultipartDemux`.
- **Important symbols/config**: Type macros, parse status codes (`MULTIPART_NEED_MORE_DATA`, `MULTIPART_DATA_ERROR`, `MULTIPART_DATA_EOS`), `GstMultipartPad`, demux runtime fields (adapter, boundary, mime, scan state, group-id state).
- **Dependencies**: GStreamer core + `gst/base/gstadapter.h`.
- **Integration role**: Shared contract for demux implementation and registration; captures all parser/runtime mutable state.
- **Risks**: Internal state is tightly coupled to parser control flow; future parser changes must keep struct invariants aligned.
- **Study notes**: Keep a field-to-function map (e.g., `scanpos` in boundary search, `last_ts`/`discont` in buffer stamping).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multipart/multipartmux.c`
- **Purpose**: Multiplex buffers from one or more request sink pads into a multipart stream with per-part headers and boundary framing.
- **Important symbols/config**:  
  - Property: `boundary` (`DEFAULT_BOUNDARY` = `"ThisRandomString"`).  
  - Pads: request sinks `sink_%u`, always src with `multipart/x-mixed-replace`.  
  - Scheduling: `GstCollectPads`, `gst_multipart_mux_queue_pads`, timestamp-based selection in `gst_multipart_mux_compare_pads`.  
  - Output assembly: `gst_multipart_mux_collected` writes `--boundary`, `Content-Type`, `Content-Length`, payload, trailing CRLF.
- **Dependencies**: `gstcollectpads` for multi-input coordination, caps/structure inspection for MIME derivation.
- **Integration role**: Produces multipart streams (commonly MJPEG-like outputs) suitable for file/network sinks; counterpart of `multipartdemux`.
- **Risks**:  
  - Boundary default is static/predictable; collision risk exists if payload contains the same marker.  
  - EOS path pushes EOS event but does not emit closing `--boundary--` trailer.  
  - MIME mapping is sparse; fallback to caps structure name may not be standards-compliant MIME.  
  - `FIXME` notes tag-event handling is incomplete.
- **Study notes**: Review offset/timestamp rewriting and segment handling (`need_segment`, `need_stream_start`) for downstream mux timing correctness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/multipart/multipartmux.h`
- **Purpose**: Type/state declarations for `GstMultipartMux`.
- **Important symbols/config**: `GstMultipartPadData` (extends `GstCollectData` with queued buffer and running-time PTS/DTS), mux state (`collect`, `offset`, `boundary`, `negotiated`, `need_segment`, `need_stream_start`).
- **Dependencies**: GStreamer core + `gst/base/gstcollectpads.h`.
- **Integration role**: Defines muxer runtime model used by collectpads-driven assembly logic.
- **Risks**: Correctness depends on strict lifecycle/reset of queued per-pad buffers and timing fields across state transitions.
- **Study notes**: Focus on how running-time conversion in pad data enables cross-pad chronological ordering.

