# Research: sources/desktop/qtbase/src/network/access/qnetworkaccessauthenticationmanager_p.h

Source group: `group-014447-277427c028a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/network/access/qhttpnetworkconnectionchannel.cpp`
- **Purpose:** Per-channel transport/state machine for HTTP/1.1 and HTTP/2 over TCP/SSL/local sockets; owns socket lifecycle, request send/receive sequencing, retries, and protocol upgrades.
- **Important symbols/config:** `ChannelState`, `reconnectAttemptsDefault=3`, keepalive env overrides (`QT_QNAM_TCP_KEEPIDLE`, `...KEEPINTVL`, `...KEEPCNT`), `pendingEncrypt`, `waitingForPotentialAbort`, `h2RequestsToSend`, `alreadyPipelinedRequests`.
- **Dependencies:** `QHttpNetworkConnection`, `QHttpProtocolHandler`, `QHttp2ProtocolHandler`, `QSocketAbstraction`, `QSslSocket`, `QAuthenticator`, proxy APIs.
- **Integration role:** Bridge between connection queueing and protocol handlers; reacts to socket signals (`connected`, `readyRead`, `error`, `encrypted`) and schedules `_q_startNextRequest` via queued invocations.
- **Risks/study notes:** High race complexity (direct socket signal connections + queued work), subtle resend rules (idempotent checks, auth/redirect resets), HTTP/2 upgrade fallback paths, and state split (`IdleState` dual meaning + `pendingEncrypt`) explicitly marked as refactor debt.

### `sources/desktop/qtbase/src/network/access/qhttpnetworkconnectionchannel_p.h`
- **Purpose:** Private declaration of channel object and its mutable protocol/network state.
- **Important symbols/config:** `ChannelState` bitmask, pipelining enums, HTTP/2 queue map, SSL ignore/config controls, retry/auth/proxy flags.
- **Dependencies:** Private connection/reply/request/protocol types, `QAbstractSocket`, optional `QLocalSocket`/SSL.
- **Integration role:** Contract surface used by protocol handlers and connection private implementation.
- **Risks/study notes:** Many public data members increase coupling; TODO notes confirm state-model ambiguity (`pendingEncrypt`, missing explicit unconnected/encrypting states).

### `sources/desktop/qtbase/src/network/access/qhttpnetworkheader.cpp`
- **Purpose:** Shared header utility implementation for request/reply header storage and lookup.
- **Important symbols/config:** `contentLength()` reads first `content-length` only (duplicate-header handling); `headerField()` joins multi-values with `", "`.
- **Dependencies:** `QHttpHeaderParser`, `QHttpHeaders`.
- **Integration role:** Base behavior reused by request and reply private data classes.
- **Risks/study notes:** Multi-value join semantics can differ from caller expectations; parser behavior is central to correctness.

### `sources/desktop/qtbase/src/network/access/qhttpnetworkheader_p.h`
- **Purpose:** Abstract HTTP header interface plus shared private storage (`QSharedData`).
- **Important symbols/config:** Virtual API for URL/version/headers/content-length; `QHttpNetworkHeaderPrivate::parser`.
- **Dependencies:** `QHttpHeaderParser`, `QHttpHeaders`, `QUrl`.
- **Integration role:** Common superclass for `QHttpNetworkRequest` and `QHttpNetworkReply`.
- **Risks/study notes:** Private header, binary-unstable by design; parser is single source of truth for normalized header state.

### `sources/desktop/qtbase/src/network/access/qhttpnetworkreply.cpp`
- **Purpose:** Reply object API + core parsing/read implementation in `QHttpNetworkReplyPrivate` (status/header/body/chunked/compressed handling).
- **Important symbols/config:** Reply state machine (`NothingDoneState`…`AllDoneState`), `autoDecompress`, `removedContentLength`, downstream limiting, zero-copy user buffer path.
- **Dependencies:** `QHttpNetworkConnection`, `QDecompressHelper`, SSL APIs, `QByteDataBuffer`.
- **Integration role:** Consumed by protocol handlers and thread delegate; emits all high-level reply signals and exposes buffered body reads.
- **Risks/study notes:** Multiple `FIXME` notes in chunk parsing and read loops; frequent 1-byte reads in status/header parsing can be hot-path costly; strict EOF/error handling affects retry behavior.

### `sources/desktop/qtbase/src/network/access/qhttpnetworkreply_p.h`
- **Purpose:** Private/public declarations for reply and reply-private parser/buffer state.
- **Important symbols/config:** Signals (`finishedWithError`, auth/proxy/SSL), parser/read helpers (`readStatus`, `readHeader`, `readReplyBodyChunked`), fields for chunk/connection/body tracking.
- **Dependencies:** request/header privates, auth/private ring buffer/decompress helpers.
- **Integration role:** Shared contract across connection/channel/protocol handlers.
- **Risks/study notes:** Many friend classes and mutable internal fields imply tightly coupled internals; correctness depends on state transitions being respected externally.

### `sources/desktop/qtbase/src/network/access/qhttpnetworkrequest.cpp`
- **Purpose:** Request model and HTTP/1.1 wire-header serialization.
- **Important symbols/config:** `Operation`, `Priority`, redirect policy/count, HTTP/2 flags (`http2Allowed`, `http2Direct`, `h2cAllowed`), `methodIsIdempotent()`.
- **Dependencies:** `QHttpNetworkHeaderPrivate`, `QNonContiguousByteDevice`.
- **Integration role:** Supplies canonical method/URI/header bytes for protocol handler send logic.
- **Risks/study notes:** `header()` auto-inserts POST content-type in some cases (with warning); URI formatting differs for proxy vs direct requests; idempotency set includes `PUT` and drives resend policy elsewhere.

### `sources/desktop/qtbase/src/network/access/qhttpnetworkrequest_p.h`
- **Purpose:** Private declaration for request flags/metadata and serialization helper.
- **Important symbols/config:** `QHttpNetworkRequestPrivate::header(...)`, upload device pointer, redirect/auth/SSL/HTTP2 toggles.
- **Dependencies:** header private base and network request enums.
- **Integration role:** Shared mutable payload for channel/connection/protocol layers.
- **Risks/study notes:** Raw pointer upload device ownership is external; resend/redirect/auth flags are subtle and cross-cutting.

### `sources/desktop/qtbase/src/network/access/qhttpprotocolhandler.cpp`
- **Purpose:** HTTP/1 protocol engine for request transmission and incremental response parsing.
- **Important symbols/config:** `_q_receiveReply()` read loop over reply state machine; `sendRequest()` state recursion (`Idle/Writing/Waiting`), socket buffer thresholds (`32KB` fill, `16KB` chunk writes).
- **Dependencies:** channel, reply private parser, `QNonContiguousByteDevice`, socket abstraction.
- **Integration role:** Active protocol implementation used by channel for HTTP/1.x traffic.
- **Risks/study notes:** Re-entrant recursive state transitions plus signal-driven callbacks are fragile; upload path has strict positional sanity checks; downstream limiting can stall reads intentionally.

### `sources/desktop/qtbase/src/network/access/qhttpprotocolhandler_p.h`
- **Purpose:** Declaration of HTTP protocol handler subclass.
- **Important symbols/config:** Overrides `_q_receiveReply`, `_q_readyRead`, `sendRequest`; internal `m_header` buffer coalesces header+body writes.
- **Dependencies:** `QAbstractProtocolHandler`.
- **Integration role:** Minimal class shell; behavior lives in `.cpp`.
- **Risks/study notes:** None beyond parent handler contract correctness.

### `sources/desktop/qtbase/src/network/access/qhttpthreaddelegate.cpp`
- **Purpose:** Thread-bound delegate bridging `QNetworkAccessHttpBackend` and `QHttpNetworkConnection` for async and synchronous request modes.
- **Important symbols/config:** Per-thread connection cache (`QThreadStorage<QNetworkAccessCache*>`), cache key generation (`makeCacheKey`), 30s sync timeout, status-to-`QNetworkReply::NetworkError` mapping.
- **Dependencies:** `QHttpNetworkConnection`, `QHttpNetworkReply`, auth manager, proxy/SSL config, HTTP1/HTTP2 config.
- **Integration role:** Creates/reuses cached connections, forwards signals/data/metadata/errors to higher backend layer, handles redirect/auth/SSL callbacks.
- **Risks/study notes:** Sync mode uses nested event loop and timeout abort; cache key composition includes proxy+peer verify name and is correctness-critical; lifetime handling (`deleteLater`/manual delete) is delicate.

### `sources/desktop/qtbase/src/network/access/qhttpthreaddelegate_p.h`
- **Purpose:** Delegate declaration plus upload-device thread-forward helper.
- **Important symbols/config:** Incoming/outgoing fields for metadata and buffers; signals for auth/SSL/progress/data; `QNonContiguousByteDeviceThreadForwardImpl` with `wantData`/`processedData`/`resetData`.
- **Dependencies:** request/connection/auth manager/private byte device/http2 protocol headers.
- **Integration role:** Defines cross-thread API contract between backend and HTTP stack.
- **Risks/study notes:** Forwarder intentionally drops out-of-position data chunks on resend races; one in-flight `wantData` policy avoids over-requesting but can stall if signal ordering breaks.

### `sources/desktop/qtbase/src/network/access/qnetworkaccessauthenticationmanager.cpp`
- **Purpose:** Credential cache manager for server and proxy authentication.
- **Important symbols/config:** `QNetworkAuthenticationCache` (shareable cache object), key builders (`authenticationKey`, `proxyAuthenticationKey`), mutex-guarded cache access.
- **Dependencies:** `QNetworkAccessCache`, `QAuthenticator`, `QNetworkProxy`, `QUrl`.
- **Integration role:** Used by thread delegate/manager flows to pre-fill authenticators and store successful credentials.
- **Risks/study notes:** Realm/domain matching is heuristic (`domain "/"` for HTTP); proxy password in cache keys is SHA-1 obfuscated (not encryption); cache behavior under concurrent requests depends on mutex correctness.

### `sources/desktop/qtbase/src/network/access/qnetworkaccessauthenticationmanager_p.h`
- **Purpose:** Private declarations for auth credential record and manager API.
- **Important symbols/config:** `QNetworkAuthenticationCredential` sortable by `domain`; methods to cache/fetch server and proxy credentials.
- **Dependencies:** `QNetworkAccessCache`, `QMutex`.
- **Integration role:** Shared utility for authentication persistence in network stack.
- **Risks/study notes:** Internal-only API; callers must pass valid authenticator lifetimes.

### `sources/desktop/qtbase/src/network/access/qnetworkaccessbackend.cpp`
- **Purpose:** Pluggable backend framework for `QNetworkAccessManager` (factory registry + base backend lifecycle/IO/security behavior).
- **Important symbols/config:** backend capability enums (`TargetType`, `SecurityFeature`, `IOFeature`), global factory list guarded by mutex, upload device wrapping via `QNonContiguousByteDeviceFactory`.
- **Dependencies:** manager/reply privates, proxy query, TLS types, network cache.
- **Integration role:** Core abstraction all scheme backends implement (`open/close/read/...`), plus signal bridge methods (`readyRead`, `finished`, `error`, auth hooks).
- **Risks/study notes:** Global factory lifetime/registration ordering is sensitive; default TLS/zero-copy methods only warn, so misdeclared features fail late.

### `sources/desktop/qtbase/src/network/access/qnetworkaccessbackend_p.h`
- **Purpose:** Private API contract for backend plugins and built-in backends.
- **Important symbols/config:** flags enums, virtual methods for TLS and IO modes, helper methods for metadata/attributes/upload.
- **Dependencies:** core network request/reply/manager types.
- **Integration role:** ABI-light internal extension point.
- **Risks/study notes:** Semi-private stability warning applies; implementers must align declared IO/security features with overrides.

### `sources/desktop/qtbase/src/network/access/qnetworkaccesscache.cpp`
- **Purpose:** Generic object cache (not content cache) with shareable entries, usage counts, and expiration timing.
- **Important symbols/config:** `Node` doubly-linked expiry list sorted by deadline; default `ExpiryTime=120` seconds; `useCount` gating shareability.
- **Dependencies:** `QDeadlineTimer`, `QBasicTimer`, `QHash`.
- **Integration role:** Reused for connection reuse and authentication cache objects.
- **Risks/study notes:** Mispaired `requestEntryNow/releaseEntry` triggers warnings and stale nodes; expiry ordering logic is custom and worth focused tests around boundary timings.

### `sources/desktop/qtbase/src/network/access/qnetworkaccesscache_p.h`
- **Purpose:** Private declaration of cache container and `CacheableObject` protocol.
- **Important symbols/config:** `Option::Expires`, `Option::Shareable`, CRUD methods and timer callback.
- **Dependencies:** QObject/timer/hash infrastructure.
- **Integration role:** Underpins connection and auth caches.
- **Risks/study notes:** Caller discipline required for lifecycle; cache does not enforce ownership safety beyond warnings/asserts.

### `sources/desktop/qtbase/src/network/access/qnetworkaccesscachebackend.cpp`
- **Purpose:** Backend serving responses from `QAbstractNetworkCache`.
- **Important symbols/config:** only handles `GetOperation`; rejects cached entries with `Cache-Control: must-revalidate` or `no-cache`.
- **Dependencies:** `QNetworkAccessBackend`, `QAbstractNetworkCache`, `QNetworkCacheMetaData`, `QHttpHeaders`.
- **Integration role:** Local backend path for cache hits in access manager flow.
- **Risks/study notes:** Conservative cache-control handling can bypass potentially usable entries; metadata/header propagation must match live backend semantics.

### `sources/desktop/qtbase/src/network/access/qnetworkaccesscachebackend_p.h`
- **Purpose:** Declaration of cache backend class.
- **Important symbols/config:** `sendCacheContents()` helper, local `QIODevice *device`.
- **Dependencies:** backend base class.
- **Integration role:** Thin wrapper around cache retrieval/read forwarding.
- **Risks/study notes:** Device lifetime tied to backend object; no write/update path here.

### `sources/desktop/qtbase/src/network/access/qnetworkaccessdebugpipebackend.cpp`
- **Purpose:** Internal (`QT_BUILD_INTERNAL`) debug backend for `debugpipe://` using raw TCP for GET/PUT diagnostics.
- **Important symbols/config:** fixed read/write buffers (16KB), optional `bare=1` query flag parsing, upload/download finish tracking flags.
- **Dependencies:** `QNetworkAccessBackend`, `QTcpSocket`, upload byte device wrapper.
- **Integration role:** Test/debug transport backend, not production API.
- **Risks/study notes:** Marked with `FIXME` paths; limited error handling and unusual close semantics; useful for instrumentation, not robustness.

### `sources/desktop/qtbase/src/network/access/qnetworkaccessdebugpipebackend_p.h`
- **Purpose:** Declaration of debugpipe backend and factory (internal builds only).
- **Important symbols/config:** factory supports `debugpipe` scheme for GET/PUT.
- **Dependencies:** backend base + `QTcpSocket`.
- **Integration role:** Registers test backend in backend factory system when enabled.
- **Risks/study notes:** Compiled out for non-internal builds, so behavior coverage differs by build config.

### `sources/desktop/qtbase/src/network/access/qnetworkaccessfilebackend.cpp`
- **Purpose:** Built-in backend for local resources (`file`, `qrc`, Android `assets`) with GET/PUT via `QFile`.
- **Important symbols/config:** URL normalization (`localhost`, local-only checks), unbuffered file IO, PUT upload pump using `createUploadByteDevice`.
- **Dependencies:** backend base, `QFile/QFileInfo/QDir`, byte-device wrapper.
- **Integration role:** Handles local scheme requests in manager backend selection.
- **Risks/study notes:** Non-local host handling differs by platform (UNC rejected on Unix); PUT writes are flush-heavy; directory access yields operation-not-permitted error path.

### `sources/desktop/qtbase/src/network/access/qnetworkaccessfilebackend_p.h`
- **Purpose:** Declaration of file backend and factory.
- **Important symbols/config:** `loadFileInfo()`, `uploadReadyReadSlot()`, per-request counters/flags.
- **Dependencies:** backend base + `QFile`.
- **Integration role:** Factory exposes local scheme support list and backend creation.
- **Risks/study notes:** Minimal class shell; behavior/risk concentrated in `.cpp`.

