# Research: sources/desktop/qtbase/src/network/access/qtcpkeepaliveconfiguration_p.h

Source group: `group-014450-41fe1c992fb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/network/access/qnetworkrequestfactory_p.h`

- **Purpose:** Private shared-data backing for request factory behavior (base URL + defaults -> concrete `QNetworkRequest`).
- **Important symbols/config:**
  - `QNetworkRequestFactoryPrivate : QSharedData` for implicit sharing.
  - `newRequest(...)` and `requestUrl(...)` are the core builders.
  - Stored defaults: `baseUrl`, `headers`, bearer/basic auth fields, `queryParameters`, `priority`, `transferTimeout`, per-request `attributes`, optional `sslConfig` (`QT_CONFIG(ssl)`).
- **Dependencies:** `QNetworkRequest`, `QHttpHeaders`, `QUrl/QUrlQuery`, `QVariant`, `QHash`, optional `QSslConfiguration`.
- **Integration role:** Central state object used by higher-level REST/request-factory APIs to stamp consistent headers/auth/timeouts/attributes onto outgoing requests.
- **Risks:** Private header (ABI/API unstable); auth material stored as plain members; merge/override precedence (base query vs request query, headers vs explicit request headers) depends on unseen implementation.
- **Study notes:** Read corresponding `.cpp` to confirm URL composition and overwrite rules for headers/query/auth.

---

### FILE: `sources/desktop/qtbase/src/network/access/qrestaccessmanager.cpp`

- **Purpose:** Implementation of `QRestAccessManager`, a callback-friendly wrapper over `QNetworkAccessManager` for REST-style methods/data types.
- **Important symbols/config:**
  - `Q_LOGGING_CATEGORY(lcQrest, "qt.network.access.rest")`.
  - Method impl families: `get/post/put/patch/head/deleteResource/sendCustomRequest`.
  - `PATCH()` helper uses `sendCustomRequest`.
  - `executeRequest(...)` overloads in private class:
    - generic operation path.
    - JSON-specialized path that auto-adds `Content-Type: application/json` if absent and sends compact JSON.
  - Active callback bookkeeping via `activeRequests` and `createActiveRequest(...)`.
- **Dependencies:** `QNetworkAccessManager/QNetworkReply`, `QHttpMultiPart`, `QJsonDocument`, thread checks via `QThread`, private `QRestReply`.
- **Integration role:** Bridges templated API in header to concrete QNAM calls; wraps completion into `QRestReply` and invokes user callback with context-lifetime safety.
- **Risks:**
  - Thread-affinity violations only warn + `Q_ASSERT(false)` (assert may be disabled in release).
  - `QNetworkAccessManager*` is non-owning; null manager only logs and returns `nullptr`.
  - `QRestReply` passed to callback is stack-scoped (must not outlive callback unless moved/copied per API guidance).
  - `activeRequests` cleanup relies on `finished/destroyed/context destroyed` signals; unusual reply lifecycles could skip callback.
- **Study notes:** Validate behavior with `setAutoDeleteReplies()` and long-lived streaming replies; check whether `deletesRepliesOnFinished` (private field) is intentionally unused.

---

### FILE: `sources/desktop/qtbase/src/network/access/qrestaccessmanager.h`

- **Purpose:** Public API surface for REST operations with optional typed callback/context ergonomics.
- **Important symbols/config:**
  - Macro-generated overload sets:
    - `QREST_METHOD_NO_DATA`
    - `QREST_METHOD_WITH_DATA`
    - `QREST_METHOD_CUSTOM_WITH_DATA`
  - Callback compatibility gate:
    - `CallbackPrototype = void(*)(QRestReply&)`
    - `if_compatible_callback` via `QtPrivate::AreFunctionsCompatible`.
  - Exposes methods for `QByteArray`, `QJsonDocument`, `QVariantMap`, `QHttpMultiPart*`, `QIODevice*` depending on verb.
- **Dependencies:** `QNetworkAccessManager`, QtPrivate callable/object machinery.
- **Integration role:** Front-door interface; forwards to private impl methods that centralize execution/callback wiring.
- **Risks:** Heavy macro API can obscure compiler errors and overload resolution; callback signature mismatch failures may be non-obvious to users.
- **Study notes:** Compare generated signatures with docs to verify all advertised method/data combinations exist.

---

### FILE: `sources/desktop/qtbase/src/network/access/qrestaccessmanager_p.h`

- **Purpose:** Private state/engine for request execution and callback dispatch.
- **Important symbols/config:**
  - `QRestAccessManagerPrivate : QObjectPrivate`.
  - `ReqOpRef` / `ReqOpRefJson` (`qxp::function_ref`) for low-overhead callable dispatch.
  - `CallerInfo { QPointer<const QObject> contextObject; SlotObjUniquePtr slot; }`.
  - `activeRequests` as `QVarLengthFlatMap<QNetworkReply*, CallerInfo, 4>`.
  - Non-owning `QNetworkAccessManager *qnam`.
- **Dependencies:** Qt private object internals, flatmap, logging category, JSON types.
- **Integration role:** Shared backend for all REST verb overloads; enforces thread affinity and tracks in-flight callbacks.
- **Risks:** Non-owning raw `qnam` pointer lifetime assumptions; private API instability; map keyed by reply pointer depends on pointer uniqueness assumptions.
- **Study notes:** Inspect callers to see expected max concurrency and whether `QVarLengthFlatMap<...,4>` was chosen from measured request patterns.

---

### FILE: `sources/desktop/qtbase/src/network/access/qrestreply.cpp`

- **Purpose:** Implementation of `QRestReply`, a lightweight convenience wrapper around `QNetworkReply`.
- **Important symbols/config:**
  - Data readers: `readJson`, `readBody`, `readText`.
  - `readText` lazily creates persistent `QStringDecoder`; charset parsed from `Content-Type`, fallback UTF-8.
  - Status/error helpers: `httpStatus`, `isHttpStatusSuccess`, `hasError`, `error`, `errorString`.
  - Debug stream operator prints rich reply diagnostics.
  - `QRestReplyPrivate::contentCharset(...)` uses `QtContentTypeParser`.
- **Dependencies:** `QNetworkReply`, JSON parser, `QStringConverter`, content-type parser, logging category from REST manager private header.
- **Integration role:** Callback payload type used by `QRestAccessManager`; standardizes common REST response handling.
- **Risks:**
  - Read methods consume underlying reply data (`readAll()`); repeated reads can surprise callers.
  - `readJson` on unfinished reply returns `nullopt` with `NoError` sentinel (easy to misinterpret).
  - `hasError()` treats post-header errors narrowly (`RemoteHostClosedError`) once HTTP status exists; may underreport other late transport failures.
  - Text decode failures return empty string, potentially conflating empty payload vs decode error unless logs are monitored.
- **Study notes:** Confirm intended `hasError()` semantics against tests/docs; it is stricter than plain `QNetworkReply::error()`.

---

### FILE: `sources/desktop/qtbase/src/network/access/qrestreply.h`

- **Purpose:** Public wrapper type for response consumption/status checks in REST workflows.
- **Important symbols/config:**
  - Move-only semantics; non-copyable.
  - Holds `QPointer<QNetworkReply> wrapped` + private decoder state pointer.
  - Convenience checks: `isSuccess() = !hasError() && isHttpStatusSuccess()`.
  - `Q_DECLARE_SHARED(QRestReply)` present despite move-only behavior.
- **Dependencies:** `QNetworkReply`, `std::optional`, Qt move-assignment helpers.
- **Integration role:** Used in callbacks from `QRestAccessManager` and can be user-constructed from raw `QNetworkReply*`.
- **Risks:** Wrapper does not own reply; lifetime tied to external QNAM/reply policy. Users can mistakenly treat it as owning/persistent.
- **Study notes:** Verify expectations when QNAM auto-deletes replies and user stores `QRestReply` beyond callback scope.

---

### FILE: `sources/desktop/qtbase/src/network/access/qrestreply_p.h`

- **Purpose:** Private storage for `QRestReply` text-decoding state and charset helper.
- **Important symbols/config:**
  - `std::optional<QStringDecoder> decoder` to preserve incremental decoding state.
  - `static QByteArray contentCharset(const QNetworkReply *reply)`.
- **Dependencies:** private `qstringconverter_p.h`, `QNetworkReply`.
- **Integration role:** Enables safe chunked text decoding across multiple `readText()` calls.
- **Risks:** Private API instability; charset parsing fallback may mask incorrect server headers.
- **Study notes:** Pair with `qrestreply.cpp` to understand decode-error propagation behavior.

---

### FILE: `sources/desktop/qtbase/src/network/access/qsocketabstraction_p.h`

- **Purpose:** Internal adapter utilities to treat `QAbstractSocket` and `QLocalSocket` uniformly behind `QIODevice*`.
- **Important symbols/config:**
  - `visit(fn, QIODevice*, ...)` dispatches by runtime cast.
  - `socketState`, `socketError`, `socketPeerName` wrappers.
  - `QT_CONFIG(localserver)` gates local-socket support.
- **Dependencies:** `QAbstractSocket`, optional `QLocalSocket`, `qxpfunctional`.
- **Integration role:** Reduces duplicated branching in network-access code paths that handle both TCP-like and local sockets.
- **Risks:** `Q_UNREACHABLE()` if passed a `QIODevice` that is neither supported socket type; relies on enum-value compatibility assumptions for local socket casts.
- **Study notes:** Audit callers to ensure precondition (“device is socket/local socket”) always holds before invoking adapter.

---

### FILE: `sources/desktop/qtbase/src/network/access/qtcpkeepaliveconfiguration_p.h`

- **Purpose:** Private POD-like config carrier for TCP keepalive tuning.
- **Important symbols/config:**
  - Fields: `idleTimeBeforeProbes`, `intervalBetweenProbes` (`std::chrono::duration<int>`), `probeCount`.
  - Equality helpers `isEqual`, `operator==`, `operator!=`.
  - `Q_DECLARE_TYPEINFO(..., Q_PRIMITIVE_TYPE)`.
- **Dependencies:** Qt global/type traits, `<chrono>`.
- **Integration role:** Shared internal value object for applying/propagating keepalive settings across network stack layers.
- **Risks:** No in-struct default initializers; careless default construction can leave fields uninitialized unless explicitly set.
- **Study notes:** Locate writers/readers to confirm default policy and unit expectations for durations (seconds vs other units at call sites).

