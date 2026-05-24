# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/sdp/gstsdpdemux.c

Source group: `group-024493-b37199ff7e20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/sdp/gstsdpdemux.c`
- **Purpose:** Implements `sdpdemux`, a `GstBin` that consumes `application/sdp`, parses SDP on sink EOS, and exposes per-stream RTP src pads (`stream_%u`) with `application/x-rtp` caps.
- **Key symbols/config:**
  - Pad templates: always sink (`application/sdp`), sometimes src (`application/x-rtp`).
  - Properties: `debug`, `timeout`, `latency`, `redirect`, `rtcp-mode`, `media`, `timeout-inactive-rtp-sources`.
  - RTCP mode enum (`GstSDPDemuxRTCPMode`) registered as plugin API type.
  - Core flow: buffer SDP via `GstAdapter` in chain, parse/start in `gst_sdp_demux_start()` on EOS event.
- **Dependencies:** GStreamer core/bin/pads/events, `gstrtp` (rtpbin + payload caps mapping), `gstsdp` (SDP parse/caps conversion), GIO resolver/network address helpers, UDP URI elements (`udpsrc`/`udpsink`), optional `rtspsrc`.
- **Integration role:**
  - For pure SDP/UDP: creates `rtpbin`, per-media `GstSDPStream`, links `udpsrc` RTP/RTCP into `rtpbin`, links RTCP sender path to `udpsink`.
  - For RTSP-control SDP: can emit redirect message or instantiate `rtspsrc`.
  - Handles session messages (timeouts/errors), BYE/timeout-to-EOS mapping, and no-more-pads propagation.
- **Risks / caveats:**
  - Startup depends on receiving sink EOS; no EOS means no parse/start.
  - Synchronous hostname resolution (`g_resolver_lookup_by_name`) may block.
  - RTCP port handling has FIXME (RFC3605 not fully parsed; defaults to `rtp+1`).
  - `redirect=true` path posts redirect then emits an error (`"Sent RTSP redirect."`), which may surprise pipelines if not handled.
  - Dynamic PT “container” heuristic (same PT => same container) may be fragile for unusual SDP layouts.
- **Study notes:** Good reference for bridging declarative SDP into runtime RTP graph (`rtpbin` request pads, ghost pads, stream bookkeeping, flow-combine behavior under partial link failures).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/sdp/gstsdpdemux.h`
- **Purpose:** Public/internal type declarations for `sdpdemux` and per-stream state.
- **Key symbols/config:**
  - Type macros and `GstSDPDemux`/`GstSDPDemuxClass`.
  - `GST_SDP_STREAM_LOCK/UNLOCK` macros around `GRecMutex`.
  - `GstSDPStream` struct: RTP/RTCP pads/elements, ports, destination, multicast/source-filter strings, caps, PT, EOS/flow state.
  - `GstSDPDemuxRTCPMode` enum and `GstSDPDemux` properties/state fields.
- **Dependencies:** `gst/gst.h`, `gst/base/gstadapter.h`, `gio/gio.h`.
- **Integration role:** Defines ABI/API surface shared by implementation and plugin registration; encodes runtime topology/state ownership.
- **Risks / caveats:** Header exposes many mutable internals (not opaque), which increases coupling and makes refactors riskier.
- **Study notes:** Read alongside `.c` to map each struct field to lifecycle points (creation, active streaming, cleanup).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/sdp/gstsdpelem.c`
- **Purpose:** Plugin entrypoint registering SDP-related elements.
- **Key symbols/config:** `plugin_init()` registers `sdpdemux` and `sdpsrc`; `GST_PLUGIN_DEFINE` metadata names plugin `sdpelem`.
- **Dependencies:** Includes both element headers; relies on GStreamer plugin macros.
- **Integration role:** Binds both elements into one loadable plugin module.
- **Risks / caveats:** `ret |= GST_ELEMENT_REGISTER(...)` means init can still return true if only one registration succeeds (OR semantics), potentially masking partial registration failure.
- **Study notes:** Small but critical module for discoverability (`gst-inspect` visibility depends on this path).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/sdp/gstsdpsrc.c`
- **Purpose:** Implements `sdpsrc`, a convenience `GstBin` + URI handler (`sdp://`) that feeds SDP into `sdpdemux` and re-exports demux pads.
- **Key symbols/config:**
  - Properties: `location` (`sdp:///path`), `sdp` (inline SDP string override).
  - State machine:
    - `NULL->READY`: choose input source (`appsrc` for inline SDP, `filesrc` otherwise), create/link `sdpdemux`.
    - `READY->PAUSED`: NO_PREROLL; push SDP buffer + EOS to `appsrc` path.
    - `READY->NULL`: remove ghost pads and child elements.
  - Pad forwarding callbacks: `pad-added`, `pad-removed`, `no-more-pads`.
  - URI handler methods: protocol list, get/set URI validation.
- **Dependencies:** GStreamer bin/URI APIs, `gstapp` (`gst_app_src_push_buffer/end_of_stream`), `sdpdemux`.
- **Integration role:** Higher-level source abstraction so users can do `sdpsrc` instead of manually wiring file/app source to `sdpdemux`.
- **Risks / caveats:**
  - URI validation only checks `sdp://` prefix; malformed-but-prefixed URIs can reach `filesrc`.
  - File path extraction via `self->location + 6` assumes exact scheme prefix semantics.
  - Dynamic child/pad management is state-transition sensitive; unusual external pad interactions can be brittle.
- **Study notes:** Useful pattern for wrapper bins that instantiate internal graph at runtime and ghost child pads outward.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/sdp/gstsdpsrc.h`
- **Purpose:** Type/struct declarations for `sdpsrc`.
- **Key symbols/config:** `GstSdpSrc` fields (`location`, `sdp`, `sdp_buffer`, child `src`, child `demux`), type macros, register declaration.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Declares state required for the runtime child graph and URI/property plumbing used by `gstsdpsrc.c`.
- **Risks / caveats:** Struct is non-opaque; internal field changes can ripple to users if accessed directly in-tree.
- **Study notes:** Minimal header; behavior is almost entirely in state-change logic in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/sdp/meson.build`
- **Purpose:** Build configuration for SDP plugin (`gstsdpelem`).
- **Key symbols/config:**
  - Source/header lists and `doc_sources` aggregation.
  - `plugin_sources += { 'sdpelem': ... }` for docs/introspection mapping.
  - Feature gate: `if get_option('sdp').disabled() subdir_done()`.
  - Library target `gstsdpelem` with install to plugin dir.
- **Dependencies:** `gstbase_dep`, `gstrtp_dep`, `gstsdp_dep`, `gio_dep`, `gstapp_dep`.
- **Integration role:** Controls whether SDP elements are compiled/installed and ensures required module linkages.
- **Risks / caveats:** Missing/disabled `sdp` option fully removes plugin; runtime availability depends on build-time feature toggles.
- **Study notes:** Dependency list mirrors code usage well (RTP/SDP/GIO/appsrc).

