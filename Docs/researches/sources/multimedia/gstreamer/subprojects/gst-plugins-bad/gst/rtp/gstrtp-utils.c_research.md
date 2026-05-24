# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/gstrtp-utils.c

Source group: `group-024492-b7c552104b8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/gstrtp-utils.c`
- **Purpose**: Shared helper to map URI query parameters (`?k=v`) into GObject properties for RTP elements.
- **Important symbols/config**
  - `gst_rtp_utils_set_properties_from_uri_query()`: fetches `GHashTable` from `GstUri` query and applies each pair.
  - `gst_rtp_utils_uri_query_foreach()`: validates non-NULL key/value, then calls `gst_util_set_object_arg()`.
- **Dependencies**: GStreamer core (`GstUri`, logging macros, `gst_util_set_object_arg`), GLib hash table iteration.
- **Integration role**: Called by both `rtpsrc` and `rtpsink` URI property handlers, enabling URI-driven property configuration.
- **Risks**
  - Query keys are applied directly as property names; unknown or malformed names rely on downstream property parsing behavior.
  - Type conversion is string-based (`gst_util_set_object_arg`), so invalid values surface at runtime.
- **Study notes**: This utility is central to URI ergonomics; check caller lock context because it may trigger property setters recursively.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/gstrtp-utils.h`
- **Purpose**: Public internal header exposing URI-query-to-property helper.
- **Important symbols**
  - `gst_rtp_utils_set_properties_from_uri_query (GObject *obj, const GstUri *uri)`.
- **Dependencies**: `<gst/gst.h>`.
- **Integration role**: Included by both RTP source/sink implementations.
- **Risks**: Minimal; API surface is small and single-purpose.
- **Study notes**: Keep this header synchronized with any query parsing policy changes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/gstrtpsink.c`
- **Purpose**: Implements `rtpsink`, a `GstBin` + `GstURIHandler` that sends RTP/RTCP over UDP.
- **Important symbols/config**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE (rtpsink, ...)`.
  - URI/property handling: `PROP_URI`, `PROP_ADDRESS`, `PROP_PORT`, `PROP_TTL`, `PROP_TTL_MC`, `PROP_MULTICAST_IFACE`.
  - State flow: `gst_rtp_sink_change_state()`, with startup in `NULL->READY`.
  - Network setup: `gst_rtp_sink_start()`, `gst_rtp_sink_reuse_socket()`.
  - Dynamic pad management: `gst_rtp_sink_request_new_pad()`, `gst_rtp_sink_release_pad()`.
- **Dependencies**
  - Internal elements: `rtpbin`, `funnel` (RTP/RTCP), `udpsink` (RTP/RTCP), `udpsrc` (RTCP receive).
  - GIO networking (`GInetAddress`, `GResolver`, `GSocket`).
- **Integration role**: Outbound RTP endpoint; wraps correct RTP/RTCP wiring and socket sharing so pipeline users can set one URI.
- **Risks**
  - `PROP_URI` path can `break` while lock is held when URI parsing fails (`gst_uri_from_string` returns `NULL`), risking deadlock.
  - `gst_rtp_sink_rtpbin_pad_added_cb()` appears to unref `caps` and then unref it again on `upad == NULL` path (possible double-unref).
  - Several link calls ignore return values (`gst_element_link*`, `gst_pad_link`), reducing diagnosability on wiring failures.
  - Port-evenness is warning-only; misconfigured odd RTP port proceeds.
- **Study notes**: Review lock discipline and refcount handling first; these are higher-priority correctness hotspots than feature behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/gstrtpsink.h`
- **Purpose**: Declares `GstRtpSink` type and instance layout.
- **Important symbols/config**
  - Type macros (`GST_TYPE_RTP_SINK`, casts/checks).
  - `GstRtpSink` fields: URI, TTLs, multicast iface, child elements, mutex.
  - `GST_ELEMENT_REGISTER_DECLARE (rtpsink)`.
- **Dependencies**: `<gst/gst.h>`.
- **Integration role**: Shared ABI contract for plugin registration and C type system.
- **Risks**: Struct includes many mutable runtime pointers; ordering/lifetime assumptions must match `.c` finalize and state transitions.
- **Study notes**: Good map of runtime composition for debugging element startup failures.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/gstrtpsrc.c`
- **Purpose**: Implements `rtpsrc`, a `GstBin` + `GstURIHandler` that receives RTP and handles RTCP return path.
- **Important symbols/config**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE (rtpsrc, ...)`.
  - PT/caps mapping: `gst_rtp_src_rtpbin_request_pt_map_cb()` using encoding-name or static PT table.
  - URI/property handling includes `encoding-name`, `latency`, `caps`, multicast iface.
  - Dynamic pad exposure: `gst_rtp_src_rtpbin_pad_added_cb()` creates/reuses `src_<pt>` ghost pads.
  - RTCP address learning/attachment: probes `gst_rtp_src_on_recv_rtcp()` and `gst_rtp_src_on_send_rtcp()`.
  - Lifecycle: `gst_rtp_src_start()/stop()` wired from state changes.
- **Dependencies**
  - GStreamer RTP/net libs (`gst/rtp/gstrtppayloads.h`, `gst/net/net.h`), GIO DNS/socket APIs.
  - Internal elements: `rtpbin`, `udpsrc` (RTP/RTCP), `dynudpsink` (RTCP send).
- **Integration role**: Inbound RTP endpoint with jitter/RTCP machinery abstracted behind one URI and source pads per payload type.
- **Risks**
  - In `pad-added` callback, `caps == NULL` error path calls `gst_caps_unref(caps)` (NULL unref risk/assert depending on build checks).
  - `PROP_ENCODING_NAME` path sets `caps` on `rtp_src` then unrefs unconditionally; if PT-map callback returns `NULL`, that unref path is unsafe.
  - Many link/probe operations assume success; limited fallback if internals fail late.
- **Study notes**: RTCP probe logic is key behavior difference vs sink; follow `rtcp_send_addr` lifecycle when debugging control-channel issues.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/gstrtpsrc.h`
- **Purpose**: Declares `GstRtpSrc` type/state.
- **Important symbols/config**
  - Type macros and `GST_ELEMENT_REGISTER_DECLARE (rtpsrc)`.
  - `GstRtpSrc` fields: URI, TTLs, encoding name, explicit caps, child elements, probe IDs, `rtcp_send_addr`, mutex.
- **Dependencies**: `<gio/gio.h>`, `<gst/gst.h>`.
- **Integration role**: Defines shared instance memory contract used by callbacks/state handlers in `.c`.
- **Risks**: Probe IDs and socket address ownership require strict stop/finalize sequencing to avoid leaks/stale pointers.
- **Study notes**: Useful checklist for what must be reset/cleaned across state transitions.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/meson.build`
- **Purpose**: Build definition for RTP plugin module (`rtpmanagerbad`) in `gst-plugins-bad`.
- **Important symbols/config**
  - Source/header lists include `plugin.c`, `gstrtpsink.c`, `gstrtpsrc.c`, `gstrtp-utils.c`.
  - Conditional gate: `if get_option('rtp').disabled() subdir_done()`.
  - Library target: `library('gstrtpmanagerbad', ...)` with install to plugin dir.
- **Dependencies**: `gst_dep`, `gstbase_dep`, `gstrtp_dep`, `gstnet_dep`, `gstcontroller_dep`, `gio_dep`.
- **Integration role**: Produces loadable plugin binary and doc source aggregation metadata.
- **Risks**: Feature entirely omitted when `rtp` option disabled; runtime plugin discovery then fails unless callers handle absence.
- **Study notes**: Dependency list explains why both RTP payload mapping and network metadata APIs are available in the code.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtp/plugin.c`
- **Purpose**: Plugin entrypoint registering `rtpsrc` and `rtpsink`.
- **Important symbols/config**
  - `plugin_init()` calls `GST_ELEMENT_REGISTER (rtpsrc, plugin)` and `(rtpsink, plugin)`.
  - `GST_PLUGIN_DEFINE(..., rtpmanagerbad, ...)`.
- **Dependencies**: Element headers and GStreamer plugin registration macros.
- **Integration role**: Connects compiled elements to GStreamer plugin loader.
- **Risks**
  - `ret |= ...` with initial `FALSE` means init succeeds if **either** registration succeeds, not necessarily both; may mask partial registration failure.
- **Study notes**: Validate expected boolean semantics against other plugins; this line is a likely correctness check item in broader audit.

