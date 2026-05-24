# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/nicetransport.h

Source group: `group-024424-239555df3690`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/meson.build`
- **Purpose**: Builds and exports `gstwebrtcnice` (libnice-backed WebRTC ICE helper library) when libnice is available.
- **Key build symbols/config**: `libnice_dep` requires `nice >= 0.1.23`; tied to `get_option('webrtc')`; sets compile defs `GST_USE_UNSTABLE_API`, `BUILDING_GST_WEBRTCNICE`, and log domain.
- **Dependencies**: `gstwebrtc_dep` + `libnice_dep`; `allow_fallback: true` with `default_options: ['tests=disabled']`.
- **Integration role**: Registers pkg-config package `gstreamer-webrtc-nice-1.0`, installs headers under `gstreamer-1.0/gst/webrtc/nice`, and `meson.override_dependency(...)` for subproject consumers.
- **Risks**: If libnice is not found, library and override dependency are skipped silently; downstream expecting `gstreamer-webrtc-nice-1.0` may fail later. Minor typo in pkg-config description (`implementaion`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/nice.c`
- **Purpose**: Core `GstWebRTCNice` implementation (`GstWebRTCICE` subclass) bridging GStreamer WebRTC ICE API to libnice agent behavior.
- **Important symbols/configuration**:  
  `GstWebRTCNicePrivate` stores `NiceAgent`, stream map, dedicated GLib main loop thread, STUN/TURN/proxy URIs, remote creds, and async resolve tracking (`OutstandingResolves`).  
  Class vfunc overrides include add stream/candidate, credentials, STUN/TURN/proxy setters/getters, gathering, candidate stats, close.
- **Dependencies**: GLib/GObject threading + async resolver APIs, GStreamer WebRTC base classes/promise APIs, libnice agent/candidate APIs.
- **Integration role**:  
  Creates libnice agent with options (`ICE_TRICKLE`, `REGULAR_NOMINATION`, `CLOSE_FORCED`, `CONSENT_FRESHNESS`).  
  Maps WebRTC session IDs to libnice stream IDs; creates `GstWebRTCNiceStream`; wires local candidate callback (`new-candidate-full`) into WebRTC callback hook.  
  Handles `.local` remote candidate resolution before parsing/injection into libnice.
- **Risks**:  
  Shutdown races are managed but complex: async DNS tasks + thread teardown + cancellable; correctness relies on `OutstandingResolves` refcount/cond discipline.  
  Candidate parsing path is strict (`a=candidate:` and token count), with error replies via `GstPromise`; malformed inputs are common integration edge cases.  
  TURN URL validation allows only limited query keys (`transport`) and expects user/password in userinfo; bad URI formatting will hard-fail.
- **Study notes**: Start from `gst_webrtc_nice_class_init()` (API surface), then `gst_webrtc_nice_constructed()` (agent/thread lifecycle), then candidate flow: `add_candidate` -> parse/resolve -> `nice_agent_set_remote_candidates`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/nice.h`
- **Purpose**: Public type declaration for `GstWebRTCNice`.
- **Important symbols**: GType macros, structs for instance/class, constructor `gst_webrtc_nice_new(const gchar *name)`.
- **Dependencies**: `gst/webrtc/ice.h`, plus local `nicestream.h`, `nicetransport.h`, `nice_fwd.h`.
- **Integration role**: Exposes the concrete ICE backend object to internal/external users linking this unstable library.
- **Risks**: API is thin and relies on unstable ABI policy (enforced in `nice_fwd.h`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/nice_fwd.h`
- **Purpose**: Export/import macro and unstable API warning gate.
- **Important symbols/configuration**: `GST_WEBRTCNICE_API` resolves to `GST_API_EXPORT` when building, `GST_API_IMPORT` when consuming; warns unless `GST_USE_UNSTABLE_API` is defined.
- **Dependencies**: Build-system-provided `BUILDING_GST_WEBRTCNICE` and GStreamer visibility macros.
- **Integration role**: Centralizes symbol visibility and explicitly marks this library as unstable to consumers.
- **Risks**: Consumers ignoring instability warning may bind to APIs that change across releases.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/nicestream.c`
- **Purpose**: Implements `GstWebRTCNiceStream` (`GstWebRTCICEStream` subclass) per ICE stream state and transport collection.
- **Important symbols/configuration**:  
  Private state tracks `gathered`, `gathering_started`, transport weak refs, and candidate-gathering signal handler ID.  
  `find_transport()` lazy-creates `GstWebRTCNiceTransport`.  
  `gather_candidates()` sets transport gathering state, enforces/minimally validates RTP port range once, triggers libnice gather.
- **Dependencies**: `GstWebRTCNice` via weak ref, libnice agent signals (`candidate-gathering-done`), GStreamer ICE stream/transport base APIs.
- **Integration role**: Mediates stream-level candidate gathering and propagates gathering-state transitions to transport objects.
- **Risks**: Port range misconfiguration (`min_rtp_port > max_rtp_port`) leads to hard error path; weak-ref transport list requires periodic cleanup to avoid stale entries.
- **Study notes**: Read lifecycle in order: `constructed` (signal hook), `gather_candidates`, `_on_candidate_gathering_done`, `finalize`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/nicestream.h`
- **Purpose**: Public declaration of `GstWebRTCNiceStream`.
- **Important symbols**: GType macros and constructor `gst_webrtc_nice_stream_new(GstWebRTCICE *ice, guint stream_id)`.
- **Dependencies**: `gst/webrtc/icestream.h`, `nice_fwd.h`.
- **Integration role**: Type boundary between `GstWebRTCNice` and transport-level components.
- **Risks**: Minimal API; behavior mostly defined in `.c` and parent class contracts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/nicetransport.c`
- **Purpose**: Implements `GstWebRTCNiceTransport` (`GstWebRTCICETransport` subclass) for per-component transport, state mapping, selected pair reporting, and nicesrc/nicesink setup.
- **Important symbols/configuration**:  
  Component/state conversion helpers between GStreamer enums and libnice enums.  
  Properties: `stream` (construct-only), `send-buffer-size`, `receive-buffer-size`.  
  Signal hooks: `component-state-changed`, `new-selected-pair-full`.  
  `gst_webrtc_nice_transport_update_buffer_size()` applies `SO_SNDBUF`/`SO_RCVBUF` on libnice sockets.
- **Dependencies**: libnice agent/socket/candidate APIs, GStreamer ICE transport APIs, and `nicesrc`/`nicesink` elements.
- **Integration role**: Converts low-level libnice activity into WebRTC transport state and candidate-pair objects expected by higher GStreamer WebRTC logic.
- **Risks**:  
  Element factory dependency on `nicesrc`/`nicesink`; if unavailable, src/sink remain null.  
  Buffer-size tuning is best-effort (warnings on socket option failures).  
  Candidate-pair export includes TODO/FIXME gaps (e.g., relay protocol exactness from libnice).
- **Study notes**: Main runtime path is `constructed` -> signal callbacks -> `get_selected_candidate_pair`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/nicetransport.h`
- **Purpose**: Public declaration for `GstWebRTCNiceTransport`.
- **Important symbols**: GType macros, `gst_webrtc_nice_transport_new(...)`, and `gst_webrtc_nice_transport_update_buffer_size(...)`.
- **Dependencies**: local `nice.h`, `gst/webrtc/icetransport.h`, libnice `<agent.h>`, `nice_fwd.h`.
- **Integration role**: Exposes transport object construction and post-creation socket buffer tuning hook.
- **Risks**: Public function `update_buffer_size` assumes valid linked stream/agent at runtime.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/webrtc/nice/niceutils.h`
- **Purpose**: Shared utility declarations for candidate metadata/credentials logic used across nice modules.
- **Important symbols**:  
  `gst_webrtc_nice_get_candidate_server_url`,  
  `gst_webrtc_nice_get_candidate_relay_protocol`,  
  local/remote credential fill helpers,  
  `GstWebRTCNiceCandidateOrigin` enum.
- **Dependencies**: GLib, local `nice.h`, libnice candidate/agent types.
- **Integration role**: Keeps candidate-stat and credential helpers reusable between `nice.c` and `nicetransport.c`.
- **Risks**: Header-only declarations; behavioral guarantees depend on implementations in `nice.c` and caller ownership expectations for returned strings.

