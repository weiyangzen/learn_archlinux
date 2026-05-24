# Research: sources/desktop/qtbase/src/network/access/qnetworkrequestfactory.cpp

Source group: `group-014449-5c7736ac5c62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/network/access/qnetworkreplyhttpimpl.cpp`
- **Purpose:** Full HTTP(S) `QNetworkReply` implementation using an HTTP worker thread (`QHttpThreadDelegate`), including upload, download, redirect, cache, SSL, decompression, and timeout handling.
- **Important symbols/config:** `parseHttpOptionHeader`, `remapCustom`, `postRequest`, `loadFromCacheIfAllowed`, `replyDownloadMetaData`, `replyDownloadData`, `onRedirected/followRedirect`, `setupTransferTimeout`, `QNetworkRequest` attributes (`Http2*`, redirect policy, buffering flags, transfer timeout, etc.).
- **Dependencies:** `QNetworkAccessManagerPrivate`, `QHttpThreadDelegate`, `QAbstractNetworkCache`, `QHttpHeaders/QNetworkHeadersPrivate`, `QDecompressHelper`, cookie jar, optional SSL/HSTS/proxy subsystems.
- **Integration role:** Concrete HTTP backend path used by `QNetworkAccessManager`; bridges user thread and HTTP thread with queued/blocking queued signals; updates reply attributes/signals and cache/cookie state.
- **Risks:** Complex cross-thread lifecycle (abort/finish/race windows), cache coherency on redirects/errors/partial data, decompression failure/error propagation, resume/range correctness, synchronous path buffering memory cost, SSL-ignore guarded by HSTS (intentional restriction).
- **Study notes:** Compare behavior with generic `QNetworkReplyImpl` for shared patterns; pay special attention to signal compression atomics and redirect method rewriting (301/302/303 vs 307/308).

### `sources/desktop/qtbase/src/network/access/qnetworkreplyhttpimpl_p.h`
- **Purpose:** Private declarations for `QNetworkReplyHttpImpl` and its stateful private class.
- **Important symbols/config:** Extensive `Q_PRIVATE_SLOT` API for thread callbacks; private state fields for upload/cache/decompression/redirect/SSL/timeouts.
- **Dependencies:** Private Qt Network internals (`qnetworkreply_p.h`, `qhttpnetworkrequest_p.h`, `qdecompresshelper_p.h`) and optional SSL/proxy types.
- **Integration role:** Contract layer between public reply object and internal HTTP machinery.
- **Risks:** Typo-level API fragility (`maxRedirectsRemainig` naming), large mutable state surface increases maintenance risk.
- **Study notes:** Use this header as the map for callback flow before reading `.cpp`.

### `sources/desktop/qtbase/src/network/access/qnetworkreplyimpl.cpp`
- **Purpose:** Generic backend-driven reply implementation (`QNetworkAccessBackend`-based), protocol-agnostic vs HTTP-specialized path.
- **Important symbols/config:** `_q_startOperation`, notification queue (`QEvent::NetworkReplyUpdated`), buffering for sequential uploads, cache save path, zero-copy read path, `finished/error/metaDataChanged`.
- **Dependencies:** `QNetworkAccessBackend`, `QNetworkAccessManagerPrivate`, cache/cookie helpers, SSL passthrough to backend.
- **Integration role:** Default reply engine for backends; centralizes signal pacing and buffering semantics used by non-HTTP-specialized backends too.
- **Risks:** State machine correctness under abort/close, notification reentrancy, zero-copy + cache write interactions, backend ownership/lifetime.
- **Study notes:** Many patterns are mirrored in HTTP impl; useful baseline for behavior expectations.

### `sources/desktop/qtbase/src/network/access/qnetworkreplyimpl_p.h`
- **Purpose:** Private declarations for generic reply implementation.
- **Important symbols/config:** `InternalNotifications`, backend/caching/download-buffer fields, setup and callback APIs.
- **Dependencies:** private network reply/base classes, `QNetworkAccessBackend`.
- **Integration role:** Defines the backend-to-reply bridge contract for manager/backend internals.
- **Risks:** Large private API exposed across internal components can couple backend behavior tightly.
- **Study notes:** Read together with `.cpp` to understand notification scheduling and downstream flow control.

### `sources/desktop/qtbase/src/network/access/qnetworkreplywasmimpl.cpp`
- **Purpose:** WebAssembly-specific `QNetworkReply` built on `emscripten_fetch`.
- **Important symbols/config:** forbidden request header filtering (`isUnsafeHeader` + `BannedHeaders`), `FetchContext` state machine, `doSendRequest`, callbacks (`downloadSucceeded/Failed/Progress/stateChange`), `UseCredentialsAttribute`, transfer timeout.
- **Dependencies:** Emscripten fetch API, wasm main-thread dispatch (`qwasmglobal::runOnMainThread`), Qt network request/reply internals.
- **Integration role:** Platform backend translating Qt request/reply semantics to browser fetch constraints.
- **Risks:** Cross-thread/context lifetime races (mitigated by `FetchContext` mutex/state), header parsing from raw fetch string, buffering entire upload/download in memory, browser-forbidden header mismatch surprises.
- **Study notes:** Inspect how abort/cancel maps to fetch status (`65535`) and how progress/read buffering semantics differ from desktop HTTP path.

### `sources/desktop/qtbase/src/network/access/qnetworkreplywasmimpl_p.h`
- **Purpose:** Private declarations for WASM reply implementation and fetch lifecycle context.
- **Important symbols/config:** `FetchContext::State` (`SCHEDULED/SENT/FINISHED/CANCELED/TO_BE_DESTROYED`), callback/static helper declarations, local buffer fields.
- **Dependencies:** Emscripten headers, Qt private reply base.
- **Integration role:** Encodes synchronization contract required by browser-main-thread fetch execution.
- **Risks:** Raw pointer ownership (`m_fetchContext`, `m_fetch`) requires strict state transitions.
- **Study notes:** The struct comment documents the central concurrency hazard and intended mitigation.

### `sources/desktop/qtbase/src/network/access/qnetworkrequest.cpp`
- **Purpose:** Public `QNetworkRequest` implementation plus shared HTTP header parsing/serialization utilities (`QNetworkHeadersPrivate`).
- **Important symbols/config:** request attributes/priorities/redirect policy/timeout API, header cooked/raw mapping (`parseHeaderName`, `parseHeaderValue`, `setCookedFromHttp`), date/cookie parsing helpers, HTTP1/HTTP2/decompression safety/tcp keepalive config.
- **Dependencies:** `QHttpHeaders`, `QNetworkCookie`, `QSslConfiguration`, private helpers (`qhttpheadershelper_p.h`, `qtools_p.h`), optional HTTP2 protocol config.
- **Integration role:** Canonical request metadata model used by all network backends; centralizes header normalization and typed header interpretation.
- **Risks:** Header/date parsing strictness may reject non-conformant server values; multi-value header handling edge cases; conversion between raw/cooked forms must remain loss-aware (notably `Set-Cookie` handling).
- **Study notes:** This file is foundational for behavior seen in reply/cache code; track how attributes are request-only vs reply-only.

### `sources/desktop/qtbase/src/network/access/qnetworkrequest.h`
- **Purpose:** Public API declaration for `QNetworkRequest`.
- **Important symbols/config:** enums (`KnownHeaders`, `Attribute`, `CacheLoadControl`, `RedirectPolicy`, etc.), timeout constants, HTTP/SSL/configuration setters.
- **Dependencies:** QtCore/QtNetwork public types (`QUrl`, `QVariant`, `QHttpHeaders`, chrono types).
- **Integration role:** External contract consumed by app code and interpreted by manager/backends.
- **Risks:** Backward-compat constraints make enum/attribute semantics hard to change; internal-only attributes remain publicly visible.
- **Study notes:** Pair with implementation docs in `.cpp` for authoritative semantics/defaults.

### `sources/desktop/qtbase/src/network/access/qnetworkrequest_p.h`
- **Purpose:** Private shared header container used by request/reply/http-part internals.
- **Important symbols/config:** `QNetworkHeadersPrivate` with `httpHeaders`, cooked headers, attributes, origin object, conversion/parsing helpers.
- **Dependencies:** `QHttpHeaders`, `QNetworkRequest`, `QNetworkCookie`, Qt containers.
- **Integration role:** Shared low-level header/attribute engine across multiple network classes.
- **Risks:** Central utility class: regressions here propagate broadly (request formation, response parsing, cookies, caching metadata paths).
- **Study notes:** Good focal point for auditing header canonicalization and raw/cooked consistency bugs.

### `sources/desktop/qtbase/src/network/access/qnetworkrequestfactory.cpp`
- **Purpose:** Convenience builder for creating multiple `QNetworkRequest` objects with shared base URL, headers, auth, attributes, timeout, and query params.
- **Important symbols/config:** `createRequest` overloads, `setCommonHeaders`, bearer token injection into `Authorization`, `setAttribute` guard against reply-only attributes, URL/path/query merge logic in `requestUrl`.
- **Dependencies:** `QNetworkRequest`, `QUrlQuery`, optional SSL config, logging category for warnings.
- **Integration role:** Higher-level ergonomics for REST-style clients on top of core request API.
- **Risks:** URL join/query merge correctness (especially encoded path/query combinations), bearer token/header override interactions, credentials in URL implications.
- **Study notes:** Check `requestUrl` handling for path/query composition and warning behavior when path includes host/scheme.

### `sources/desktop/qtbase/src/network/access/qnetworkrequestfactory.h`
- **Purpose:** Public API declaration for `QNetworkRequestFactory`.
- **Important symbols/config:** shared-data value type, request creation overloads, common headers/auth/query/timeout/priority/attribute setters.
- **Dependencies:** `QNetworkRequest`, `QHttpHeaders`, `QUrlQuery`, optional SSL.
- **Integration role:** Stable public facade over `QNetworkRequestFactoryPrivate` logic.
- **Risks:** API encourages central credential/header reuse; misuse can unintentionally propagate sensitive headers across endpoints.
- **Study notes:** Understand as an immutable-style config object with detach-on-write semantics (shared-data pattern).

