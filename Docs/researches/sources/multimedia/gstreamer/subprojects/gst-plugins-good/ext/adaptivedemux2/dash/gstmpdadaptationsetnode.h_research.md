# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdadaptationsetnode.h

Source group: `group-024932-21996b0439fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstdash_debug.h`
- **Purpose:** Declares the shared debug category symbol for DASH demux2 logging.
- **Important symbols/configuration:** `GST_DEBUG_CATEGORY_EXTERN (gst_dash_demux2_debug)`; include guard `__GST_DASH_DEBUG_H__`.
- **Dependencies:** `gst/gst.h` for GStreamer debug macros and `G_BEGIN_DECLS/G_END_DECLS`.
- **Integration role:** Lets multiple DASH source files log under one category without redefining it.
- **Risks:** Very low; mismatch risk only if definition name differs in implementation.
- **Study notes:** Locate actual category initialization in `gstdashdemux.c` (`GST_DEBUG_CATEGORY_INIT`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstdashdemux.c`
- **Purpose:** Main `dashdemux2` element implementation for DASH MPD parsing, stream setup, adaptive representation switching, fragment scheduling, seeking, live handling, and ISOBMFF/SIDX/keyframe trick-mode logic.
- **Important symbols/configuration:**  
  - Element/class registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_CUSTOM (dashdemux2, ...)`.  
  - Sink caps: `application/dash+xml`.  
  - Properties: `max-video-width`, `max-video-height`, `max-video-framerate`, `presentation-delay`, `start-bitrate`.  
  - Live clock constants: `SLOW_CLOCK_UPDATE_INTERVAL`, `FAST_CLOCK_UPDATE_INTERVAL`, `SUPPORTED_CLOCK_FORMATS`.  
  - Core state types: `GstDashDemux2Stream`, `GstDashDemux2ClockDrift`.
- **Dependencies:**  
  - GStreamer core/base/net/tag/typefind, `GstAdaptiveDemux`/`GstAdaptiveDemux2Stream`.  
  - DASH MPD client (`gst_mpd_client2_*`).  
  - ISOBMFF parsing (`gstisoff`, SIDX/MOOF parsing).  
  - Download helper/request callbacks for UTCTiming and manifest refresh.
- **Integration role:**  
  - Overrides adaptive demux virtuals (`process_manifest`, `seek`, `update_manifest_data`, period advance, live seek range, duration/is_live).  
  - Creates adaptive streams/tracks from active adaptation sets and carries tags/language/content-protection events downstream.  
  - Bridges MPD timeline/segment model to actual fragment URI/range requests and downstream buffers.
- **Risks:**  
  - High state complexity across `adapter`, `current_offset`, index/header/data mode switching, SIDX parsing state, and trick-mode state.  
  - Multiple edge-paths marked by `FIXME`/fallback behavior (`SIDX ref_type 1` unsupported, rounding hacks on manifest update seek).  
  - Live clock drift path includes asynchronous HTTP/NTP plus locking; potential timing/refresh sensitivity.  
  - Manifest update assumes stream ordering alignment when transferring old/new active stream state.
- **Study notes:**  
  - Read in this order: class init/property wiring -> manifest setup/update -> per-stream fragment lifecycle -> ISOBMFF parser path -> key-unit target-time algorithm -> UTCTiming clock-drift logic.  
  - Track invariants for `sidx_position`, `pending_seek_ts`, `current_sync_sample`, and `allow_trickmode_key_units`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstdashdemux.h`
- **Purpose:** Public/internal type declarations and struct layouts for `dashdemux2` and per-stream state.
- **Important symbols/configuration:**  
  - Type macros for `GstDashDemux2` and `GstDashDemux2Stream`.  
  - `GstDashDemux2Stream` fields: active MPD stream pointer, SIDX parser state, adapter offsets, ISOBMFF parser state, sync-sample/trickmode statistics, representation tracking.  
  - `GstDashDemux2` fields: MPD client, client lock, clock drift handle, period/manifest state flags, selection properties, trickmode toggle.
- **Dependencies:** `gstisoff.h`, `gstadaptivedemux.h`, `gstmpdclient.h`, adapter/dataqueue/base GStreamer headers.
- **Integration role:** Defines the data contract used throughout `gstdashdemux.c` for lifecycle, seek/adaptation, and parser state transitions.
- **Risks:**  
  - Many mutable fields with tight coupling; incorrect reset/update ordering can desynchronize stream state.  
  - Mixed units (timestamps/running time/offsets) demand careful interpretation.
- **Study notes:** Build a field map grouped by concern: manifest/period, segment index, byte-range parsing, trickmode heuristics, live clock compensation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpd-prelude.h`
- **Purpose:** Macro prelude remapping legacy MPD symbol names to `*2` implementations.
- **Important symbols/configuration:** Large set of `#define old_name old_name2` aliases across node constructors/free/type funcs, parser helpers, XML helpers.
- **Dependencies:** Depends on corresponding `*2` APIs existing in the build.
- **Integration role:** Compatibility shim so call sites can use historical names while linking to the newer v2 MPD object model/parser.
- **Risks:**  
  - Macro aliasing can obscure which concrete function is called during debugging.  
  - Name collisions/ordering issues if included with conflicting declarations.
- **Study notes:** Useful when tracing stack symbols: mentally translate non-`2` names to actual `...2...` functions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdadaptationsetnode.c`
- **Purpose:** GObject implementation of MPD `AdaptationSet` node (v2 type) with property handling, XML serialization, and cleanup.
- **Important symbols/configuration:**  
  - Type: `G_DEFINE_TYPE (GstMPDAdaptationSetNode2, ..., GST_TYPE_MPD_REPRESENTATION_BASE_NODE)`.  
  - Properties: `id`, `content-type`.  
  - XML emitter: `gst_mpd_adaptation_set_get_xml_node()` writes AdaptationSet attrs/children (roles, accessibility, segment nodes, representations, content components).
- **Dependencies:** MPD parser/helper/node infrastructure (`gstmpdparser.h`, XML helper APIs), GLib/GObject, libxml2 allocation/free conventions.
- **Integration role:** Core AST node used when parsing/building MPD documents and re-serializing manifest structures.
- **Risks:**  
  - Ownership discipline is critical: mixed `xmlFree` and `g_free`, plus many list-owned child objects.  
  - Optional fields can silently omit attributes in XML output if unset/default.
- **Study notes:** Compare finalize cleanup list with struct members in header to verify ownership completeness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdadaptationsetnode.h`
- **Purpose:** Declares `GstMPDAdaptationSetNode2` structure and API.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE`, full field list for adaptation metadata, lists for descriptors/representations/components, segment node pointers, xlink info.
- **Dependencies:** `gstmpdhelper.h`, representation-base and segment node headers.
- **Integration role:** Shared schema contract for MPD adaptation sets used by parser, serializer, and stream selection logic.
- **Risks:**  
  - Wide mutable struct surface increases coupling; callers must respect ownership and type expectations for list contents.
- **Study notes:** Field naming closely mirrors DASH MPD attributes/elements, useful for spec-to-code mapping.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdbaseurlnode.c`
- **Purpose:** GObject implementation of MPD `BaseURL` node with simple attribute/content storage, XML output, and cleanup.
- **Important symbols/configuration:**  
  - Type: `G_DEFINE_TYPE (..., GST_TYPE_MPD_NODE)`.  
  - Properties: `url`, `service-location`, `byte-range`.  
  - XML emitter writes `<BaseURL>` attributes + text content.
- **Dependencies:** MPD parser/XML helper APIs and GLib object system.
- **Integration role:** Represents URL resolution entries in MPD hierarchy (root/period/adaptation/representation contexts).
- **Risks:**  
  - Only partial BaseURL attribute coverage (comment notes missing fields like weight), so advanced DASH BaseURL semantics may be unsupported.
- **Study notes:** Minimal node; good reference for MPD node pattern (property setter/getter + `get_xml_node` + finalize).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/dash/gstmpdbaseurlnode.h`
- **Purpose:** Declares `GstMPDBaseURLNode2` type and API.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE`, fields `baseURL`, `serviceLocation`, `byteRange`.
- **Dependencies:** `gstmpdhelper.h`, GStreamer object base types.
- **Integration role:** Header-side contract for BaseURL node creation/free and direct field use in parser/serializer code.
- **Risks:**  
  - Struct is intentionally sparse; missing spec fields may require future ABI-compatible extension.
- **Study notes:** Keep in sync with serializer and parser behavior to avoid losing MPD BaseURL metadata during round-trip.

