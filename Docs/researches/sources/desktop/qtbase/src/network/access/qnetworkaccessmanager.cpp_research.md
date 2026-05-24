# Research: sources/desktop/qtbase/src/network/access/qnetworkaccessmanager.cpp

Source group: `group-014448-040a31ecbd4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkaccessmanager.cpp`
- **Purpose:** Core `QNetworkAccessManager` implementation: request dispatch, backend selection, common policy enforcement, and reply signal wiring.
- **Important symbols/config:** `createRequest()`, `postProcess()`, `setRedirectPolicy()`, HSTS toggles/store (`stsCache`, `stsStore`), `autoDeleteReplies`, `transferTimeout`, `connectToHost*()` preconnect schemes (`preconnect-http/https`), backend plugin loader (`qnabfLoader`).
- **Dependencies:** HTTP backend (`QNetworkReplyHttpImpl`), file/data replies (`QNetworkReplyFileImpl`, `QNetworkReplyDataImpl`), cache backend, cookie jar, proxy/auth manager, optional SSL/WASM/macOS keychain.
- **Integration role:** Central router between high-level API (`get/post/put/...`) and protocol/file backends; injects cookies/content-length/default timeout/redirect policy before backend creation.
- **Risks:** Heavy conditional behavior across feature flags/platforms; auth/proxy signal behavior differs in synchronous mode; lifetime/thread shutdown paths are subtle (`destroyThread()` wait + deferred delete).
- **Study notes:** Read `createRequest()` first (most behavior lives there), then `QNetworkAccessManagerPrivate::authenticationRequired/proxyAuthenticationRequired`, then `postProcess()` for signal and auto-delete semantics.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkaccessmanager.h`
- **Purpose:** Public API surface for network operations and manager-level policies.
- **Important symbols/config:** `Operation` enum, overload set for `get/post/put/sendCustomRequest`, redirect/HSTS/cache/cookie/proxy controls, `autoDeleteReplies`, chrono + int transfer timeout APIs.
- **Dependencies:** `QNetworkRequest`, `QNetworkReply`, optional SSL types, optional multipart APIs.
- **Integration role:** Defines extension point `virtual createRequest(...)` for subclasses and exposes signals (`finished`, auth, SSL events).
- **Risks:** API behavior depends on per-request attributes overriding manager defaults.
- **Study notes:** Check overloads with `std::nullptr_t` and `QT_NETWORK_INLINE_SINCE` timeout wrappers for ABI/API compatibility details.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkaccessmanager_p.h`
- **Purpose:** Private state and internal helpers for manager implementation.
- **Important symbols/config:** `networkCache`, `cookieJar`, optional proxy fields, `authenticationManager`, HSTS cache/store, `autoDeleteReplies`, `transferTimeout`.
- **Dependencies:** private backend/auth/cache/HSTS internals, `QObjectPrivate`.
- **Integration role:** Owns internal worker thread lifecycle, auth/proxy cache operations, backend discovery, multipart request preparation.
- **Risks:** Private header stability warning applies; thread and auth cache behavior is implementation-critical.
- **Study notes:** Map each private field to corresponding public API in `qnetworkaccessmanager.cpp`.

---

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkcookie.cpp`
- **Purpose:** Cookie value object logic plus Set-Cookie parsing and serialization.
- **Important symbols/config:** `parseCookies(QByteArrayView)`, `QNetworkCookiePrivate::parseSetCookieHeaderLine`, `parseDateString`, `toRawForm()`, `normalize()`, `SameSite` conversions.
- **Dependencies:** URL/domain utilities (`QUrl`, ACE conversion), `QDateTime/QTimeZone`, regex for time parsing, `QHostAddress`.
- **Integration role:** Converts wire cookie headers into structured cookies used by `QNetworkCookieJar` and request header generation.
- **Risks:** Parser complexity (date/token heuristics) is security-sensitive; malformed domain/date handling must remain strict enough to avoid unsafe acceptance.
- **Study notes:** Follow parsing flow: `parseCookies` -> per-line parser -> `nextField` + attribute handlers.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkcookie.h`
- **Purpose:** Public cookie API and metadata model.
- **Important symbols/config:** `RawForm`, `SameSite`, identity comparison (`hasSameIdentifier`), parse entrypoint (`parseCookies`), normalization.
- **Dependencies:** shared-data (`QSharedDataPointer`) and Qt metatype system.
- **Integration role:** Stable transport object exchanged among reply, cookie jar, and request-building logic.
- **Risks:** Semantics of equality vs identifier equality can be misused by callers.
- **Study notes:** Distinguish `operator==` (all fields) from `hasSameIdentifier` (name/domain/path tuple).

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkcookie_p.h`
- **Purpose:** Private storage + shared parser utilities for cookie handling.
- **Important symbols/config:** `QNetworkCookiePrivate` fields, `parseSetCookieHeaderLine`, `nextNonWhitespace`.
- **Dependencies:** `QSharedData`, private network globals.
- **Integration role:** Internal representation backing public `QNetworkCookie`; helper used in multiple TUs.
- **Risks:** Private API may change; parser helper semantics affect multiple components.
- **Study notes:** `nextNonWhitespace` encodes RFC2616 LWS handling assumptions.

---

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkcookiejar.cpp`
- **Purpose:** Default in-memory cookie jar with baseline domain/path/security checks.
- **Important symbols/config:** `setCookiesFromUrl`, `cookiesForUrl`, `insertCookie/updateCookie/deleteCookie`, `validateCookie`, `allCookies`.
- **Dependencies:** `QNetworkCookie`, URL/path/domain helpers, optional effective-TLD checker.
- **Integration role:** Manager asks jar for outgoing cookies; replies feed new cookies into jar.
- **Risks:** Minimal policy by design (no persistence/eviction policy, partial RFC strictness); app must subclass for stronger policy.
- **Study notes:** Observe sorting by descending path length and secure-cookie filtering on non-HTTPS URLs.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkcookiejar.h`
- **Purpose:** Public/virtual cookie jar interface.
- **Important symbols/config:** virtual `cookiesForUrl`, `setCookiesFromUrl`, and mutable ops (`insert/update/delete`).
- **Dependencies:** `QObject`, `QUrl`, `QNetworkCookie`.
- **Integration role:** Main customization hook for app-specific cookie persistence and policy.
- **Risks:** Derived implementations must preserve thread/lifetime assumptions with `QNetworkAccessManager`.
- **Study notes:** `allCookies/setAllCookies` are protected utility for subclass storage strategies.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkcookiejar_p.h`
- **Purpose:** Private storage for cookie jar internals.
- **Important symbols/config:** single `QList<QNetworkCookie> allCookies`.
- **Dependencies:** `QObjectPrivate`.
- **Integration role:** Backing store used by default jar implementation.
- **Risks:** None beyond private API instability.
- **Study notes:** Very thin private layer; most logic is in `.cpp`.

---

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkdiskcache.cpp`
- **Purpose:** Disk-backed `QAbstractNetworkCache` implementation (file-per-URL with metadata header).
- **Important symbols/config:** `setCacheDirectory`, `prepare/insert/data/metaData/remove/updateMetaData`, `expire`, cache format magic/version, per-URL hashed filename, 50MB default max.
- **Dependencies:** filesystem (`QDir`, `QSaveFile`, `QDirListing`), serialization (`QDataStream`), URL hashing (`QCryptographicHash`), metadata headers.
- **Integration role:** Optional manager cache backend for HTTP responses and metadata persistence.
- **Risks:** Not share-safe across processes (documented); file format/version mismatch deletes entries; compression decision code appears suspicious (`canCompress()` checks `if (!type.empty()) return false`, making later type checks unreachable).
- **Study notes:** Read `QCacheItem::read/write*` and `expire()` together to understand on-disk layout + eviction policy.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkdiskcache.h`
- **Purpose:** Public disk cache class declaration.
- **Important symbols/config:** directory and size controls, cache CRUD overrides, `expire()`/`clear()` lifecycle APIs.
- **Dependencies:** `QAbstractNetworkCache`.
- **Integration role:** Plug into `QNetworkAccessManager::setCache`.
- **Risks:** Caller must set cache directory before use.
- **Study notes:** `expire()` is protected virtual for custom eviction policies.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkdiskcache_p.h`
- **Purpose:** Private types for disk cache item/state management.
- **Important symbols/config:** `QCacheItem` (metadata + `QBuffer`/`QSaveFile`), `QNetworkDiskCachePrivate` (`lastItem`, `inserting`, size/accounting fields).
- **Dependencies:** `qsavefile`, `qbuffer`, `QHash`.
- **Integration role:** Tracks pending insertions and fast-path last-read item.
- **Risks:** Raw pointer ownership in `inserting` requires careful cleanup paths.
- **Study notes:** `reset()` semantics in `QCacheItem` are critical for avoiding stale file handles.

---

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkfile.cpp`
- **Purpose:** QFile wrapper that exposes asynchronous-friendly signals for open/header/error completion.
- **Important symbols/config:** slot `open()`, signal `headerRead`, signal `networkError`, signal `finished(bool)`.
- **Dependencies:** `QFileInfo`, `QNetworkReply::NetworkError`, header formatting via `QNetworkHeadersPrivate`.
- **Integration role:** Used by file reply backend when opening in background thread.
- **Risks:** Emits metadata based on `QFileInfo` pre-open; file can change between stat and read.
- **Study notes:** Error mapping distinguishes directory, not-found, and access-denied cases.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkfile_p.h`
- **Purpose:** Private declaration for `QNetworkFile`.
- **Important symbols/config:** slot-based `open()/close()` and network-specific signals.
- **Dependencies:** `QFile`, `QNetworkReply`.
- **Integration role:** Bridge class to make `QFile` operations signal-driven and invokable across threads.
- **Risks:** Private API only.
- **Study notes:** `using QFile::open;` keeps base overloads while adding slot overload.

---

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkreply.cpp`
- **Purpose:** Base `QNetworkReply` implementation: metadata/attribute/header accessors, error/finished state, SSL hooks.
- **Important symbols/config:** `NetworkError` metatype, default sequential I/O behavior, header APIs (`rawHeader`, `headers()`), protected setters (`setError`, `setFinished`, `setHeaders`), SSL virtual implementations.
- **Dependencies:** `QNetworkRequest`, `QNetworkAccessManager`, optional SSL types.
- **Integration role:** Common superclass for protocol/file/data concrete replies; consumed by app code through unified interface.
- **Risks:** `setError()` does not emit `errorOccurred`; no-op base `ignoreSslErrors()` unless backend overrides; sequential semantics may surprise callers expecting random-access.
- **Study notes:** Focus on separation between public wrappers and virtual `*Implementation()` SSL methods.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkreply.h`
- **Purpose:** Public reply contract and error taxonomy.
- **Important symbols/config:** large `NetworkError` enum (categorized ranges), signals (`finished`, `errorOccurred`, progress, redirect, SSL), pure virtual `abort()`.
- **Dependencies:** I/O base (`QIODevice`), request/manager types, optional SSL.
- **Integration role:** Main object returned by manager operations; standard event and data access API.
- **Risks:** Correct lifetime handling is on caller (`deleteLater()` patterns).
- **Study notes:** Newer typed-header APIs (`QHttpHeaders`) coexist with legacy raw header access.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkreply_p.h`
- **Purpose:** Private per-reply state and shared header storage.
- **Important symbols/config:** `QNetworkReplyPrivate` fields (`request`, `originalRequest`, `url`, `attributes`, progress timers, `errorCode`, `isFinished`), `progressSignalInterval=100ms`.
- **Dependencies:** `QIODevicePrivate`, `QNetworkHeadersPrivate`, `QPointer`.
- **Integration role:** Used by all concrete reply implementations for consistent metadata/state behavior.
- **Risks:** Internal state transitions are implicit across subclasses.
- **Study notes:** `setManager()` helper links reply back to creator manager in post-processing.

---

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkreplydataimpl.cpp`
- **Purpose:** Concrete `QNetworkReply` for `data:` URLs.
- **Important symbols/config:** constructor decodes via `qDecodeDataUrl`, queues `metaDataChanged/downloadProgress/readyRead/finished`; error path uses `ProtocolFailure`.
- **Dependencies:** private data URL decoder, `QBuffer`.
- **Integration role:** Fast-path backend selected by manager for `data` scheme.
- **Risks:** Entire payload is decoded into memory up front (explicit TODO notes possible streaming alternative).
- **Study notes:** Signals are queued, so even synchronous decode still follows async-style observer behavior.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkreplydataimpl_p.h`
- **Purpose:** Private declaration/storage for data reply backend.
- **Important symbols/config:** `QNetworkReplyDataImplPrivate::decodedData` (`QBuffer`), overridden `readData/size/bytesAvailable`.
- **Dependencies:** reply base private APIs.
- **Integration role:** Encapsulates decoded payload serving through sequential reply API.
- **Risks:** Private API only; memory-backed buffer size equals decoded payload.
- **Study notes:** Straightforward class; key behavior is in constructor and queued signal ordering.

---

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkreplyfileimpl.cpp`
- **Purpose:** Concrete `QNetworkReply` for local file-like schemes (`file`, `qrc`, Android assets) and manager background file opens.
- **Important symbols/config:** background mode via `BackgroundRequestAttribute`, async open using `QNetworkFile` moved to manager thread, Unix UNC rejection, `fileOpenFinished()`, `readData()` sets pseudo-HTTP 200/OK attributes.
- **Dependencies:** `QNetworkAccessManagerPrivate` thread creation, `QFile/QFileInfo`, request attributes.
- **Integration role:** Manager fast-path for local file GET/HEAD requests.
- **Risks:** Cross-thread lifetime and queued signal timing are subtle; behavior differs between sync and async open paths.
- **Study notes:** Compare sync vs async constructor branches; destructor handles thread-affine deletion of `realFile`.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkreplyfileimpl_p.h`
- **Purpose:** Private declaration/storage for file reply backend.
- **Important symbols/config:** `QNetworkReplyFileImplPrivate` holds `managerPrivate` and `QPointer<QFile> realFile`; slot `fileOpenFinished`.
- **Dependencies:** reply base private APIs, manager private API.
- **Integration role:** Internal state for file-backed reply and background thread handoff.
- **Risks:** Tight coupling to manager private internals; private header instability.
- **Study notes:** Metatype export for `QNetworkRequest::KnownHeaders` supports queued signal transport in async path.

