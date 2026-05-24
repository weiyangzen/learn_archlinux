# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-stream-transport.c

Source group: `group-025151-83db91f38e1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-sdp.c`
- **Purpose:** Builds SDP (`GstSDPMessage`) from RTSP media/stream state, including transport profile, connection addressing, clock signaling, retransmission/FEC, SSRC attrs, and optional SRTP MIKEY data.
- **Important symbols/config:** `gst_rtsp_sdp_make_media()`, `gst_rtsp_sdp_from_stream()`, `gst_rtsp_sdp_from_media()`, tag-driven bitrate via `get_info_from_tags()`, SRTP ROC extraction via `get_roc_from_stats()` + `mikey_add_crypto_sessions()`, RFC7273 attrs (`ts-refclk`, `mediaclk`), AVPF/SAVPF RTX + ULPFEC SDP lines.
- **Dependencies:** GStreamer SDP/net/MIKEY APIs, `GstRTSPStream`/`GstRTSPMedia`, RTP session/encoder stats, clock types (`GstNtpClock`, `GstPtpClock`), caps metadata (`payload`, `clock-rate`).
- **Integration role:** Core SDP emission path for DESCRIBE/SETUP negotiation; bridges runtime stream/session details into standards-compliant SDP attributes.
- **Risks:** ROC sentinel handling is fragile (`-1` in unsigned type, and early `0` return path in `get_roc_from_stats()` can be treated as valid ROC); relies heavily on optional runtime metadata/caps fields; multiple `goto` error exits make partial-feature behavior easy to regress.
- **Study notes:** Trace with profiles `AVP/AVPF/SAVP/SAVPF`, multicast vs unicast, sender vs receiver streams, and SRTP enabled vs disabled to verify emitted SDP deltas.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-sdp.h`
- **Purpose:** Public API contract for SDP generation helpers.
- **Important symbols/config:** `GstSDPInfo` (`is_ipv6`, `server_ip`), `gst_rtsp_sdp_from_media()`, `gst_rtsp_sdp_from_stream()`, `gst_rtsp_sdp_make_media()`.
- **Dependencies:** `gst/sdp` message types plus `rtsp-media.h`.
- **Integration role:** Header boundary used by client/server components that need SDP construction without knowing internals.
- **Risks:** `GstSDPInfo` is small but semantically critical; wrong `is_ipv6`/`server_ip` values directly alter connection lines and time-provider attrs.
- **Study notes:** Pair this with `rtsp-sdp.c` for behavior; this header is stable surface, implementation carries complexity.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-server-internal.h`
- **Purpose:** Internal-only declarations for stream transport backlog/back-pressure helpers and some media/stream control hooks.
- **Important symbols/config:** backlog push/pop/peek/lock APIs, `GstRTSPBackPressureFunc`, RTCP enable toggles, drop-delta-unit controls, stream creation helper.
- **Dependencies:** `rtsp-stream-transport.h` and internal `GstRTSPMedia`/`GstRTSPStream` usage.
- **Integration role:** Shared private interface between server components (not external ABI).
- **Risks:** Internal API misuse can break thread-safety or flow-control semantics; backlog functions assume explicit lock discipline.
- **Study notes:** Treat as coordination layer; concrete behavior lives mostly in `rtsp-stream-transport.c` and media/stream modules.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-server-object.h`
- **Purpose:** Defines `GstRTSPServer` object/class and full public server API surface.
- **Important symbols/config:** server properties (address/service/backlog/bound-port/session-pool/mount-points/content-length-limit/auth/thread-pool), attach/socket/source functions, connection transfer, client filter callback type, `client-connected` signal.
- **Dependencies:** Includes nearly all major RTSP server subsystem headers.
- **Integration role:** Primary public object contract for embedding an RTSP server in applications.
- **Risks:** Very broad include surface increases coupling/compile cost; legacy GObject cast macros remain widely exposed.
- **Study notes:** Use this as top-level API map; implementation details are in `rtsp-server.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-server-prelude.h`
- **Purpose:** Central export/import and deprecation macro definitions for library symbols.
- **Important symbols/config:** `GST_RTSP_SERVER_API`, `GST_RTSP_SERVER_DEPRECATED`, `GST_RTSP_SERVER_DEPRECATED_FOR`.
- **Dependencies:** `gst/gst.h`, build define `BUILDING_GST_RTSP_SERVER`, optional `GST_DISABLE_DEPRECATED`.
- **Integration role:** Controls symbol visibility and deprecation annotations across all public headers.
- **Risks:** Mis-set build macros can break ABI visibility on shared library builds.
- **Study notes:** Pure build/ABI scaffolding; no runtime logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-server.c`
- **Purpose:** Implements `GstRTSPServer`: config/state management, listening socket lifecycle, accepting/transferring connections, client creation/attachment, and client filtering.
- **Important symbols/config:** private struct fields (`address`, `service`, `backlog`, pools/auth/thread pool, client list), property install/get/set, `gst_rtsp_server_create_socket()`, `gst_rtsp_server_create_source()`, `gst_rtsp_server_attach()`, `manage_client()`/`unmanage_client()`.
- **Dependencies:** GLib sockets/mainloop/threading, RTSP context/auth/client/thread pool/session/mount subsystems.
- **Integration role:** Runtime entry point that wires network accept loop to `GstRTSPClient` instances and shared server resources.
- **Risks:** Lock/callback interplay in client management is delicate; `create_source()` ignores its `cancellable` when creating socket; error propagation paths in socket creation are easy to mishandle.
- **Study notes:** Follow lifecycle sequence: `new` -> configure props -> `create_source/attach` -> `io_func` accept -> `create_client` -> manage/unmanage.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-server.h`
- **Purpose:** Umbrella include header for the rtsp-server library.
- **Important symbols/config:** Re-exports server object, sessions, media, auth, mount, SDP, ONVIF extensions, etc.
- **Dependencies:** Entire module header graph.
- **Integration role:** Convenience single-include for applications.
- **Risks:** Includes itself (`#include "rtsp-server.h"`), harmless due to guards but odd and worth cleaning; heavy transitive includes.
- **Study notes:** Prefer narrower headers in internal code for compile-time hygiene; keep umbrella for app-facing convenience.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-session-media.c`
- **Purpose:** Implements per-session-per-path media wrapper managing stream transport bindings and RTSP/media state.
- **Important symbols/config:** `GstRTSPSessionMediaPrivate` (`path`, `media`, `state`, `transports`, `counter`), `gst_rtsp_session_media_set_transport()`, `get_rtpinfo()`, `alloc_channels()`, `set_state()`/`set_rtsp_state()`.
- **Dependencies:** `GstRTSPMedia`, `GstRTSPStreamTransport`, RTSP stream RTP-info helpers.
- **Integration role:** Bridge object between session bookkeeping and stream-level transport configuration.
- **Risks:** Matching logic is path-prefix based and subtle; channel allocator increments without explicit range enforcement; assumes media prepared/suspended state preconditions.
- **Study notes:** Important for SETUP/PLAY correctness: transport list population drives RTP-Info generation and state transitions.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-session-media.h`
- **Purpose:** Public API/type definitions for `GstRTSPSessionMedia`.
- **Important symbols/config:** constructor, path match/query, media access, RTSP/media state controls, transport set/get/list APIs, interleaved channel allocation, RTP-Info string builder.
- **Dependencies:** `rtsp-server-prelude.h`, RTSP transport/range types, `GstRTSPMedia`/`GstRTSPStream`.
- **Integration role:** Exposes per-session media control plane to session/client logic.
- **Risks:** Return ownership contracts vary (`transfer none/full`), easy to misuse without strict ref discipline.
- **Study notes:** Read together with `rtsp-session.c` and `rtsp-stream-transport.*` for end-to-end transport lifecycle.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-session-pool.c`
- **Purpose:** Implements session pool: creation, lookup, limits, cleanup, filtering, and timeout watch source.
- **Important symbols/config:** hash-table-backed pool, `max_sessions`, random 16-char session IDs, `session-removed` signal, `gst_rtsp_session_pool_create()/find()/remove()/cleanup()/filter()`, custom `GSource` (`gst_pool_source_*`).
- **Dependencies:** `GstRTSPSession`, GLib hash tables/signals/mainloop source API.
- **Integration role:** Central registry for active RTSP sessions used by `GstRTSPServer`/clients.
- **Risks:** Session IDs use non-crypto RNG; filter/remove logic is concurrency-aware but complex (cookie/restart pattern); cleanup relies on periodic invocation or watch integration.
- **Study notes:** Timeout semantics ultimately depend on `GstRTSPSession` timers; watch source only schedules callbacks, caller still performs cleanup actions.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-session-pool.h`
- **Purpose:** Public API/type declarations for session pool management.
- **Important symbols/config:** pool class vfuncs (`create_session_id`, `create_session`), `session_removed` signal, filter/watch callback typedefs, max/count/create/find/remove/filter/cleanup/watch APIs.
- **Dependencies:** `rtsp-session.h`, prelude export macros.
- **Integration role:** Stable contract for session lifecycle management and extension via subclassing.
- **Risks:** Subclass vfunc misuse can break uniqueness/ownership assumptions.
- **Study notes:** API is small; behavior nuances (restarts, signal timing) are in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-session.c`
- **Purpose:** Implements `GstRTSPSession`: timeout bookkeeping, media association by path, media filtering/removal, session header formatting.
- **Important symbols/config:** private fields (`sessionid`, `timeout`, `extra_time_timeout`, `expire_count`, media list/cookie), `manage_media()/release_media()/get_media()/dup_media()`, timeout APIs (`touch`, `next_timeout_usec`, `is_expired_usec`), deprecated wrappers.
- **Dependencies:** `GstRTSPSessionMedia`, `GstRTSPMedia`, GLib locks/atomics/time.
- **Integration role:** Per-client RTSP session state container used by pool/client request handling.
- **Risks:** Mixed lock domains (`lock` vs `last_access_lock`) require care; deprecated `gst_rtsp_session_is_expired()` appears semantically inconsistent (returns raw timeout value cast to boolean); path matching behavior can select longest prefix, which callers must understand.
- **Study notes:** `extra-timeout` extends actual expiry but not advertised timeout header; important for buffering/keepalive tuning.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-session.h`
- **Purpose:** Public API/types for RTSP sessions and media-in-session handling.
- **Important symbols/config:** `GstRTSPFilterResult`, session timeout APIs, expiry control (`prevent_expire`/`allow_expire`), media management/filter APIs, deprecated timeout APIs.
- **Dependencies:** `rtsp-media.h`, `rtsp-session-media.h`, RTSP transport types.
- **Integration role:** Core session contract consumed by session pool, server, client logic.
- **Risks:** Expiry-prevention API is reference-count-like; unbalanced calls can keep sessions alive indefinitely.
- **Study notes:** Ownership annotations are critical, especially for media getters (`get` vs `dup`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-stream-transport.c`
- **Purpose:** Implements per-stream transport object: client transport/url metadata, send/recv callbacks, keepalive and message-sent hooks, timed-out state, and internal TCP backlog buffering.
- **Important symbols/config:** callbacks (`send_rtp/rtcp`, list variants, keepalive, message_sent, back_pressure`), `gst_rtsp_stream_transport_set_active()`, `get_rtpinfo()`, `recv_data()`, backlog deque with `MAX_BACKLOG_DURATION`/`MAX_BACKLOG_SIZE`, recursive backlog lock APIs.
- **Dependencies:** `GstRTSPStream`, RTSP URL/transport types, `GstVecDeque`, internal header for back-pressure typedef.
- **Integration role:** Data-plane adapter between `GstRTSPStream` packet production/consumption and client transport mechanism (UDP/TCP interleaved).
- **Risks:** Many operations are intentionally not MT-safe unless caller uses backlog lock; callback replacement can trigger notify callbacks immediately and must be lifecycle-safe; backlog eviction threshold couples timestamp validity and queue length.
- **Study notes:** For TCP interleaving behavior, inspect both direct send path and backlog push/pop usage in caller modules.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-stream-transport.h`
- **Purpose:** Public API/type definitions for `GstRTSPStreamTransport`.
- **Important symbols/config:** callback typedefs, constructor/accessors (`stream`, `transport`, `url`), RTP-Info helper, activation/timed-out/send/recv APIs.
- **Dependencies:** GStreamer base/RTSP headers plus `rtsp-stream.h`.
- **Integration role:** Exposes transport configuration and packet I/O hooks used by session-media/client/server internals and advanced integrations.
- **Risks:** API permits both buffer and buffer-list callback modes; incomplete callback setup can silently degrade behavior.
- **Study notes:** Internal backlog/back-pressure helpers are deliberately absent from public header; those come from `rtsp-server-internal.h` for private consumers only.

