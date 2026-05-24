# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-address-pool.h

Source group: `group-025148-a7b9414b9450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/meson.build`
- **Purpose:** Build/install the `gstrtspserver-<api_version>` shared library, public headers, pkg-config metadata, and optional GIR introspection artifacts for the RTSP server module.
- **Important symbols/config:**
  - `rtsp_server_sources` / `rtsp_server_headers`: authoritative source/header manifest.
  - `gst_rtsp_server_deps`: links against RTSP/RTP/SDP/Net/App/Core/Video GStreamer deps.
  - `c_args` adds `BUILDING_GST_RTSP_SERVER` and fixed log domain.
  - `pkg_name = gstreamer-rtsp-server-<api_version>` and `meson.override_dependency(...)` for subproject dependency resolution.
  - `build_gir` + `not static_build` gate for `gnome.generate_gir`.
- **Dependencies:** Meson + GStreamer subproject dependency objects (`gstrtsp_dep`, `gstrtp_dep`, `gstsdp_dep`, etc.), GNOME GIR tooling when enabled.
- **Integration role:** Central packaging boundary for this submodule; exports headers/API and dependency handle used by parent builds.
- **Risks:** GIR path explicitly notes unresolved symbols for some configurations (`FIXME`), so introspection coverage may be build-mode dependent.

---

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-address-pool.c`
- **Purpose:** Implements `GstRTSPAddressPool`, managing alloc/reserve/release of unicast/multicast IP+port ranges for stream transports.
- **Important symbols/config:**
  - Boxed type: `GstRTSPAddress` (`gst_rtsp_address_copy/free`).
  - Object private state: `addresses` (free ranges), `allocated` (in-use ranges), `has_unicast_addresses`, protected by `GMutex`.
  - Core APIs: `add_range`, `acquire_address`, `reserve_address`, `clear`, `dump`, `has_unicast_addresses`.
  - Helpers: `fill_address`, `split_range`, `diff_address`, `inc_address`.
- **Dependencies:** GLib/GObject/GIO (`GInetAddress`, lists, hash/memory helpers), GStreamer debug macros.
- **Integration role:** Feeds transport setup (notably multicast/UDP allocation) used by stream/client setup logic.
- **Risks:**
  - Released ranges are prepended without coalescing (`FIXME merge`), so fragmentation can grow over time.
  - `gst_rtsp_address_pool_clear` asserts no outstanding allocations.
  - `GstRTSPAddress` copy nulls `pool` intentionally; freeing copies does not return capacity to pool (lifetime subtlety by design).
  - `diff_address` has a guard tied to 24-bit growth; very large ranges are constrained.

---

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-address-pool.h`
- **Purpose:** Public API/types for address pool and address allocation flags/results.
- **Important symbols/config:**
  - `GstRTSPAddressPoolResult`: `OK`, `EINVAL`, `ERESERVED`, `ERANGE`.
  - `GstRTSPAddressFlags`: IPv4/IPv6/even-port/multicast/unicast selectors.
  - Wildcard macros: `GST_RTSP_ADDRESS_POOL_ANY_IPV4` / `...ANY_IPV6`.
  - Public constructors/operations: `new`, `add_range`, `acquire_address`, `reserve_address`, `clear`, `dump`, `has_unicast_addresses`.
- **Dependencies:** GObject/GStreamer base types; prelude for export visibility.
- **Integration role:** Contract used by stream/client/server code for transport address decisions.
- **Risks/study notes:** API includes manual free semantics (`gst_rtsp_address_free`) that directly affect pool reclamation behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-auth.c`
- **Purpose:** Default RTSP authentication/authorization engine with Basic, Digest, TLS certificate policy hooks, and permission checks.
- **Important symbols/config:**
  - Private fields: cert/database/mode, token maps (`basic`, `digest`), digest nonce table, `default_token`, `methods`, `auth_methods`, `realm`.
  - Main flow: `gst_rtsp_auth_check()` → class `check` → `check_connect`/`check_url`/`check_factory`/transport client-settings.
  - Authentication parsing: `default_authenticate`, `default_digest_auth`, nonce issuance in `default_generate_authenticate_header`.
  - Management APIs: add/remove basic & digest users, parse `.htdigest`, set/get realm, TLS setters/getters.
  - Signal: `accept-certificate` for TLS peer cert acceptance.
- **Dependencies:** GLib/GObject/GIO TLS (`GTls*`), RTSP connection/message helpers, token/permissions/context types.
- **Integration role:** Invoked from client request handling and media-factory access control paths.
- **Risks:**
  - Nonce aging is periodic and tied to response generation cadence.
  - Digest replay control binds nonce to IP and optionally client pointer; behavior depends on client lifecycle.
  - `set_realm/get_realm` access realm without lock while most fields are lock-protected (consistency/threading nuance).
  - `.htdigest` parser updates atomically only if entire file is valid (good safety, but strict format can reject partial updates).

---

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-auth.h`
- **Purpose:** Public auth API and extension points (virtual methods + auth check/token/permission constants).
- **Important symbols/config:**
  - `GstRTSPAuthClass` vfuncs: `authenticate`, `check`, `generate_authenticate_header`, `accept_certificate`.
  - API for TLS setup, default token, supported auth methods, credential registration, realm access.
  - Auth check key macros: `GST_RTSP_AUTH_CHECK_*`.
  - Token/permission key macros used by default implementation (`media.factory.role`, `media.factory.access`, etc.).
- **Dependencies:** `rtsp-client.h`, `rtsp-token.h`, GLib/GStreamer RTSP auth enums.
- **Integration role:** Surface for applications to plug custom auth policy while keeping server/client machinery unchanged.
- **Risks/study notes:** Macro constants are protocol-facing policy keys; mismatches with token/permission population silently deny access.

---

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-client.c`
- **Purpose:** Core per-connection RTSP state machine handling request/response/data I/O, sessions, media setup/playback/recording, and RTSP-over-HTTP tunneling.
- **Important symbols/config:**
  - Private state includes connection/watch, session pool, mount points, auth, thread pool, transport maps, cached DESCRIBE media, tunnel state, control-channel timeout, content-length limit.
  - Locking order explicitly documented: `send_lock` → `lock` → `tunnels_lock`.
  - Dispatch path: `gst_rtsp_client_handle_message()` → `handle_request/handle_response/handle_data`.
  - Major handlers: OPTIONS/DESCRIBE/SETUP/PLAY/PAUSE/TEARDOWN/SET_PARAMETER/GET_PARAMETER/ANNOUNCE/RECORD.
  - Signal-rich extensibility: pre-* guards with accumulator short-circuit on non-2xx; post signals for lifecycle hooks.
  - Transport control: UDP/UDP-mcast/TCP interleaving, channel allocation, backpressure callbacks, stream transport map cleanup.
  - Tunnel support: global `tunnels` table and merge logic for GET/POST pairs.
- **Dependencies:** Heavy integration across RTSP server types (`session`, `media`, `stream`, `auth`, `mount points`, `thread pool`), GStreamer SDP/MIKEY, GLib main-loop, sockets.
- **Integration role:** Operational hub connecting protocol parsing, auth checks, media lifecycle, session bookkeeping, and network I/O.
- **Risks:**
  - Concurrency complexity is high (multiple mutexes, global tunnel table, async callbacks).
  - Cached media reuse across DESCRIBE→SETUP requires careful path matching and lifecycle cleanup.
  - Several explicit `FIXME` comments indicate known design debt (e.g., transport/address verification, seek-status prioritization).
  - Timeout semantics depend on `post-session-timeout` and session removal timing.
  - In shown code, RTSP 2.0 SETUP block adds `Accept-Ranges` header to `ctx->request` (not `ctx->response`), worth validating as intentional.

---

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-client.h`
- **Purpose:** Public/class API for `GstRTSPClient`, including callbacks, subclass hooks, and lifecycle/configuration functions.
- **Important symbols/config:**
  - Send callbacks: `GstRTSPClientSendFunc`, `GstRTSPClientSendMessagesFunc`.
  - `GstRTSPClientClass` extensibility: SDP creation, client media/transport configuration, params get/set, play-mode/response adjustment, tunnel response customization, broad signal handlers.
  - Public config APIs: set/get session pool, mount points, auth, thread pool, connection, attach/close, content-length limit.
  - Session iteration API: `gst_rtsp_client_session_filter`.
- **Dependencies:** RTSP connection/context/mount/auth/sdp headers and GStreamer core.
- **Integration role:** Application-facing customization surface over the concrete behavior in `rtsp-client.c`.
- **Risks/study notes:** Header defines many policy hooks; subclass implementations must preserve threading and response-init expectations documented in comments.

---

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-context.c`
- **Purpose:** Thread-local request context stack utility (`GPrivate` + `GSList`) for current RTSP handling scope.
- **Important symbols/config:**
  - `gst_rtsp_context_get_current`, `push_current`, `pop_current`.
  - `gst_rtsp_context_set_token` (since 1.22) enforces current-context ownership and token ref management.
- **Dependencies:** GLib thread-local/private storage; RTSP token refs.
- **Integration role:** Shared implicit context used by auth and request handling paths to avoid passing long parameter chains.
- **Risks:** Stack discipline is mandatory; push/pop imbalance or cross-thread misuse would corrupt contextual auth/session behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-context.h`
- **Purpose:** Defines `GstRTSPContext` struct and context stack API.
- **Important symbols/config:**
  - `GstRTSPContext` fields aggregate full request-processing state: server/conn/client/request/uri/method/auth/token/session/media/factory/stream/response/transport.
  - Public API: type getter + get/push/pop current + set token.
- **Dependencies:** Broad internal RTSP server headers (`media`, `factory`, `session-media`, `auth`, `thread-pool`, etc.).
- **Integration role:** Canonical cross-module state carrier; many components read/write this during one request transaction.
- **Risks/study notes:** Mutable shared struct requires strict ownership conventions; token field lifetime is actively managed by setters/callers.

