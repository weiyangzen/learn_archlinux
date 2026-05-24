# Research: sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir/chunk-95d28144e128-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir/chunk-95d28144e128-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir/chunk-95d28144e128-00003-of-00004_research.md` |
| 4 | 786432-817343 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir/chunk-95d28144e128-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-95d28144e128-00001-of-00004`

## CHUNK: `sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir` (bytes 0–262144, part 1/4)

### Purpose
This is a generated GObject-Introspection (GIR) API description for `gstreamer-rtsp-server-1.0` (`GstRtspServer` namespace).  
It defines the language-binding surface (types, methods, signals, ownership, version gates), not implementation logic.

### Important symbols/configuration surfaced in this chunk
- Namespace/package linkage:
  - Includes `Gst-1.0`, `GstNet-1.0`, `GstRtsp-1.0`
  - Shared library: `libgstrtspserver-1.0.so.0`
- Non-introspectable C type-check macros (`GST_IS_RTSP_*`) for many core RTSP server objects.
- Address management:
  - `RTSPAddress`, `RTSPAddressPool`, `RTSPAddressFlags`, `RTSPAddressPoolResult`
  - Key ops: `add_range`, `acquire_address`, `reserve_address`, `clear`
- Auth/TLS:
  - `RTSPAuth` with basic/digest user management, default token, realm, TLS cert/db/mode
  - Virtuals/signals for auth flow and certificate acceptance (`accept-certificate`)
- Client lifecycle and request hooks:
  - `RTSPClient` with extensive virtuals/signals for RTSP methods (`OPTIONS`, `DESCRIBE`, `SETUP`, `PLAY`, etc.)
  - Pre-request hooks return `RTSPStatusCode` for early policy decisions
  - Transport customization callbacks: `set_send_func` / `set_send_messages_func` (mutually exclusive)
- Request context carrier:
  - `RTSPContext` record aggregates server/connection/client/request/uri/auth/session/media/response state
  - Thread-local style stack ops: `push_current` / `pop_current`
- Media pipeline abstraction:
  - `RTSPMedia` methods for prepare/unprepare/suspend, stream collection, SDP handling, seek/rate control, multicast/QoS/retransmission, shared/reusable behavior, locking (`gst_rtsp_media_lock`)

### Dependencies
- Heavy GLib/GObject dependency model (`GObject`, signals, virtual methods, `GMainContext`)
- GStreamer core + RTSP + SDP + Net subsystems (`Gst`, `GstRtsp`, `GstSdp`, `GstNet`)
- Gio TLS stack (`GTlsConnection`, `GTlsCertificate`, `GTlsDatabase`, `GTlsAuthenticationMode`)
- ABI/version-conditioned API availability via `version="..."` annotations (e.g., 1.6, 1.12, 1.16, 1.18, 1.22, 1.24, 1.28)

### Integration role
This GIR is the contract consumed by bindings (Python/JS/etc.) and tooling to expose RTSP server capabilities.  
It maps C APIs into introspection metadata with transfer ownership, nullable, callback scope, properties, and signals, which directly affects runtime behavior in non-C consumers.

### Risks / pitfalls
- Ownership/refcount errors are easy in bindings due to mixed `transfer-ownership` semantics (`full` vs `none`) across getters and callbacks.
- Concurrency hazards around shared media:
  - Docs explicitly require locking for shared media paths.
  - Context stack misuse (`push_current`/`pop_current`) can break thread-local request state.
- Security defaults require care:
  - Default token behavior for unauthenticated users.
  - TLS DB unset can produce unknown-CA failures unless intentionally handled.
- Transport callback misuse:
  - `send_func` and `send_messages_func` are exclusive.
  - RTSP-over-TCP send path requires stream-transport progress signaling.
- Network/resource allocation constraints:
  - Address pool TTL/unicast/multicast invariants.
  - Session/media cleanup ordering around disconnect/TEARDOWN.

### Study notes for next chunks
- Continue mapping remaining `RTSPMedia` API surface (properties/signals not fully visible yet in this chunk end).
- Expect additional major classes (`RTSPMediaFactory`, `RTSPMountPoints`, `RTSPServer`, `RTSPSession*`, `RTSPStream*`, ONVIF variants) in later chunks.
- For implementation-level understanding, cross-read the referenced headers/c files in `subprojects/gst-rtsp-server/gst/rtsp-server/` listed in `source-position`.

### Chunk 2: `chunk-95d28144e128-00002-of-00004`

## `sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir` (chunk 2/4)

### Purpose
This chunk defines the introspection surface for core RTSP server orchestration in GStreamer: media lifecycle (`RTSPMedia`), media construction (`RTSPMediaFactory*`), path routing (`RTSPMountPoints`), ONVIF specializations, permissions, server socket/client management, and beginning of session management.

### Important symbols and configuration
- `RTSPMedia` methods/properties emphasize runtime media control: retransmission, DSCP QoS, latency, multicast iface/TTL, shared/reusable behavior, suspend/unprepare lifecycle, pipeline/state control, RFC7273 clock publishing, and keyunit-on-start (`1.24`).
- `RTSPMedia` signals: `handle-message`, `new-stream`, `removed-stream`, `prepared`, `unprepared`, `target-state`, `new-state`.
- `RTSPMediaClass` vfuncs show extension points: `prepare`, `unprepare`, `suspend`, `unsuspend`, `setup_sdp`, `create_rtpbin`, timing/range queries.
- `RTSPMediaFactory` is the primary construction policy object: `construct`, `create_element`, `gen_key`, launch-string based default behavior (`pay%d` payloaders required), transport/profile/protocol/RTCP/retransmission settings, permissions and address pool binding.
- `RTSPMediaFactoryURI` adds URI-backed source configuration (`uri`, `use-gstpay`).
- `RTSPMountPoints` maps URL paths to factories (`add_factory`, `match`, `remove_factory`), longest-prefix match semantics.
- ONVIF-specific classes: `RTSPOnvifClient`, `RTSPOnvifServer`, `RTSPOnvifMedia`, `RTSPOnvifMediaFactory` with backchannel/replay support and backchannel launch constraints.
- `RTSPPermissions` provides role/permission structures and queries (`is_allowed`, role add/remove variants).
- `RTSPServer` exposes listener and client-management controls: address/service/backlog/content-length limit, attach/create source/socket, mount/auth/session/thread pool wiring, `client_filter`, `transfer_connection`.
- `RTSPSession` start appears: session ID, timeout/expiry APIs, media management/filtering.

### Dependencies
- Heavy use of `GObject` type system and vfunc/signals.
- GStreamer core types: `GstElement`, `GstPipeline`, `GstClock`, `GstMessage`, `GstBuffer`, `GstBufferList`, `GstStructure`.
- RTSP/SDP types: `GstRTSPUrl`, `GstRTSPProfile`, `GstRTSPLowerTrans`, `GstRTSPTimeRange`, `GstSDPMessage`.
- GLib/GIO runtime: `GMainContext`, `GSource`, `GSocket`, `GCancellable`, `GList`, callback closures.
- Ownership conventions are explicit via GIR transfer annotations (`full` vs `none`) and are critical for bindings.

### Integration role
- Typical flow implied by APIs: `RTSPServer` accepts client -> resolves URL via `RTSPMountPoints` -> uses `RTSPMediaFactory` to construct/configure `RTSPMedia` -> media pipeline is prepared/suspended/unprepared while session state is tracked by `RTSPSession`.
- ONVIF classes overlay this flow for backchannel and replay semantics.
- `RTSPPermissions` plugs into factory/media authorization policy.

### Risks and pitfalls
- Lifecycle ordering is strict: several APIs require media to be prepared/unprepared at specific times (`set_state`, `set_suspend_mode`, `unsuspend`).
- `shared` vs `ensure-keyunit-on-start`: docs explicitly say keyunit enforcement currently affects non-shared media only.
- Launch string correctness is fragile: factory default requires payloaders named `pay0`, `pay1`, etc.; ONVIF backchannel requires `depay_backchannel` and non-blocking sink preroll behavior.
- Memory management risk in bindings: many getters return transferred objects/strings that must be unref/free’d.
- Network behavior tuning can regress compatibility/latency: `protocols`, `profiles`, RTCP enablement, retransmission time, multicast bind/TTL.
- Notable API naming oddity in GIR: `is_stop_on_disonnect` appears misspelled, which may affect generated binding method names.

### Study notes
- Treat this GIR as binding contract metadata, not implementation logic; behavior details come from referenced C headers/sources.
- Version tags (`1.6`, `1.8`, `1.14`, `1.16`, `1.18`, `1.20`, `1.22`, `1.24`, `1.26`) are important for compatibility matrices.
- This chunk ends mid-`RTSPSession` docs, so full session timeout/media APIs continue in the next chunk.

### Chunk 3: `chunk-95d28144e128-00003-of-00004`

## CHUNK Notes — `sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir` (chunk `95d28144e128-00003-of-00004`)

### Purpose
This chunk describes RTSP server introspection metadata (GObject API surface, ownership, callbacks, properties, signals) for session lifecycle, per-media/per-stream transport, thread-pool orchestration, and auth/token constants. It is API contract data, not implementation logic.

### Important symbols and configuration
- **Session lifecycle**
  - `RTSPSession`: timeout control (`set_timeout`, `touch`, `prevent_expire`, `next_timeout_usec`), media release.
  - `RTSPSessionMedia`: binds path + `RTSPMedia`; tracks RTSP/GStreamer state; configures transports; emits RTP-Info.
  - `RTSPSessionPool`: session creation/lookup/removal, cleanup of inactive sessions, max-session cap (`max-sessions`), `session-removed` signal, filter callbacks.
- **Stream/transport plane**
  - `RTSPStream`: large control surface for RTP/RTCP sockets, multicast allocation, DSCP QoS, MTU, protocol/profile constraints, retransmission/FEC, ONVIF rate-control behavior, join/leave bin, receive/send path hooks.
  - `RTSPStreamTransport`: per-client transport object; callbacks for RTP/RTCP send, keepalive, message-sent notifications; timed-out state (`timed-out` property, v1.28).
- **Threading**
  - `RTSPThread` + `RTSPThreadPool`: thread/mainloop lifecycle and policy (`max-threads`; `0` means pool mainloop, `-1` unlimited), virtual hooks (`get_thread`, `configure_thread`, `thread_enter/leave`).
- **Auth/token/constants**
  - `RTSPToken`: mutable auth token structure with typed field helpers.
  - Permission/auth constants like `RTSP_AUTH_CHECK_*`, `RTSP_PERM_*`.
  - Numerous `RTSP_*` cast/class/get-class macros exported as non-introspectable C helpers.
- **Version-gated API additions**
  - Many methods marked `1.6/1.8/1.14/1.16/1.18/1.20/1.28`; bindings must gate usage by runtime/library version.

### Dependencies
- Strong coupling to **GLib/GObject/GIO** types (`GObject`, `GSource`, `GMainLoop`, `GSocketFamily`, callbacks/lists).
- Uses **GStreamer core** (`GstElement`, `GstPad`, `GstCaps`, `GstBuffer`, `GstClockTime`, states/flow returns).
- Uses **GstRtsp** protocol types (`RTSPTransport`, `RTSPRange`, `RTSPProfile`, `RTSPLowerTrans`, `RTSPUrl`, `RTSPState`).

### Integration role
This GIR chunk is the binding-facing contract for `gst-rtsp-server` runtime behavior:
- maps C APIs into introspectable objects/methods/properties/signals;
- defines ownership/refcount expectations critical for language bindings;
- exposes extension points (virtual methods and callbacks) for server/session/thread customization.

### Risks / sharp edges
- **Ownership complexity** (`transfer-ownership` full/none, nullable pointers, caller-allocates out params) can cause leaks/UAF in bindings.
- **Lock-sensitive filters** (`session_pool_filter`, `transport_filter`) run under object locks; callback re-entry can deadlock.
- **Precondition-heavy stream APIs** (many require stream joined/completed) can fail silently or return `NULL`/`FALSE` if called too early.
- **Protocol/security misconfiguration** risks from transport/profile/protocol/DSCP/multicast/TTL settings.
- **Version drift**: consuming newer symbols on older runtime breaks compatibility.

### Study notes
- Treat this as a schema: validate behavior in corresponding C sources (`rtsp-session*.c`, `rtsp-stream*.c`, `rtsp-thread-pool.c`) before inferring runtime semantics.
- For wrappers/bindings, prioritize tests around:
  - ownership transfer and out-params,
  - callback lifetime (`notify` destructors),
  - session timeout cleanup path,
  - transport add/remove and timed-out transitions,
  - thread-pool `max-threads` edge values (`0`, `-1`).

### Chunk 4: `chunk-95d28144e128-00004-of-00004`

## `sources/multimedia/gstreamer/girs/GstRtspServer-1.0.gir` (chunk `...00004-of-00004`)

### Purpose
This tail chunk captures RTSP server GIR metadata focused on:
- non-introspectable C type/cast macros,
- auth/token constants,
- `GstSDPInfo` record,
- long-form module docsections (address pool, auth, client/server, media/session/stream, ONVIF, thread pool, token),
- free functions for context/params/SDP helpers.

It acts as binding-facing API/schema documentation rather than implementation logic.

### Important symbols and configuration
- Macros marked `introspectable="0"` (e.g., `GST_RTSP_THREAD_POOL_*`, `GST_RTSP_TOKEN*`) are C-layer helpers not exposed directly to GI consumers.
- Auth token keys:
  - `RTSP_TOKEN_MEDIA_FACTORY_ROLE` (`"media.factory.role"`, string-typed role lookup key).
  - `RTSP_TOKEN_TRANSPORT_CLIENT_SETTINGS` (`"transport.client-settings"`, boolean privilege for multicast client transport settings).
- `record SDPInfo`:
  - `is_ipv6: gboolean`
  - `server_ip: const gchar*`
- Function metadata of note:
  - `rtsp_context_get_current` is marked `moved-to="RTSPContext.get_current"` and non-introspectable as a free function.
  - `rtsp_params_get` / `rtsp_params_set` explicitly documented as “not implemented yet”.
  - SDP builders: `rtsp_sdp_from_media`, `rtsp_sdp_from_stream`, `rtsp_sdp_make_media` (since 1.14).

### Dependencies visible in this chunk
- Core GLib/GObject/GI conventions (`gboolean`, `gchar*`, ownership annotations).
- GStreamer RTSP server types (`RTSPClient`, `RTSPContext`, `RTSPMedia`, `RTSPStream`, `RTSPThreadPool`, etc.).
- `GstSdp.SDPMessage`, `Gst.Caps`, and `GstRtsp` enums/results (`RTSPProfile`, `RTSPResult`).

### Integration role
- Provides the introspection contract used by language bindings (Python, JS, etc.) and generated docs.
- Encodes cross-object wiring for RTSP server architecture: server → client/session/thread pool/media/stream/auth/token/permissions.
- Documents threading + backpressure behavior at API level (notably in `rtsp-stream` and `rtsp-thread-pool` docsections), guiding integrators on runtime expectations.

### Risks / caveats
- Many docsections show “Last reviewed” dates from 2013: conceptual drift risk vs modern implementation.
- Non-introspectable macros/functions can cause confusion when mapping C examples to GI languages.
- `rtsp_params_get/set` are present in API surface but not implemented; callers must handle unsupported behavior.
- Ownership/transfer annotations must be respected in bindings to avoid leaks or misuse.
- Stream/backpressure semantics are complex; incorrect assumptions can cause latency growth or transport drops.

### Study notes
- Treat this GIR chunk as interface metadata; validate behavior in referenced C sources under `subprojects/gst-rtsp-server/gst/rtsp-server/*.c`.
- For binding work, prioritize methods/properties over C macros and watch for `moved-to` redirections.
- If researching auth/ACL flow, follow token constants + `rtsp-auth`/`rtsp-permissions` docsections together.
- If researching SDP generation, trace `rtsp_sdp_*` helpers with `SDPInfo` field usage and profile/caps inputs.
