# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkreply_local/tst_qnetworkreply_local.cpp

Source group: `group-016349-11f9e66b2611`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply_local/CMakeLists.txt`

**Purpose**
- Defines the `tst_qnetworkreply_local` auto test target for Qt Network local-reply behavior.

**Important symbols/configuration**
- `qt_internal_add_test(tst_qnetworkreply_local ...)`
- Sources:
  - `minihttpserver.h`
  - `tst_qnetworkreply_local.cpp`
- Links private APIs:
  - `Qt::CorePrivate`
  - `Qt::NetworkPrivate`
- `BUNDLE_ANDROID_OPENSSL_LIBS` enabled for Android packaging/runtime SSL availability.

**Dependencies**
- Qt internal test infrastructure and private Qt modules.

**Integration role**
- Wires this test into QtBase’s `network/access` auto-test suite, including platform-specific SSL bundling behavior on Android.

**Risks**
- Reliance on private Qt modules can break with internal API refactors.
- Android SSL runtime issues if bundling assumptions change.

**Study notes**
- This file is purely build orchestration; behavior is in the two source files below.

---

### FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply_local/minihttpserver.h`

**Purpose**
- Provides an in-process minimal HTTP-like server helper (`MiniHttpServerV2`) for deterministic tests over TCP and optionally local sockets.

**Important symbols/configuration**
- `default200Response()` returns fixed HTTP 200 + `"Hello World!"`.
- `MiniHttpServerV2::bind(QTcpServer*)` and `bind(QLocalServer*)` (guarded by `QT_CONFIG(localserver)`).
- `addressForScheme(QStringView)` maps:
  - `http` -> `host:port`
  - `unix+http` / `local+http` -> local server name.
- Request tracking:
  - `QHash<QIODevice*, State> clientStates`
  - `State` fields: `receivedData`, `contentLength`, `contentRead`, `checkedContentLength`, `foundContentLength`.
- Request parsing flow:
  - `readyReadSlot` detects `\r\n\r\n`, parses `Content-Length`, waits for full body, then `reply(...)`.
- Transport toggles:
  - `doClose`, `multiple`, `stopTransfer`.
- Error hooks:
  - SSL errors (if `QT_CONFIG(ssl)`), socket errors for TCP/local sockets.

**Dependencies**
- Qt Network: `QTcpServer/QTcpSocket`, optional `QLocalServer/QLocalSocket`, optional `QSslSocket`.
- Qt Core: `QObject`, `QIODevice`, `QHash`, `QByteArrayView`.

**Integration role**
- Shared test utility used by `tst_qnetworkreply_local.cpp` to validate `QNetworkAccessManager/QNetworkReply` behavior without external servers.

**Risks**
- `parseContentLength` lowercases via `toByteArray().toLower()` each parse; test-scale OK, but not production-grade parsing.
- `slotError` assumes sender casts to `QTcpSocket*`; local-socket error lambda forwards enum but sender remains `QLocalSocket`, so assertion may fail if triggered.
- For `multiple == true`, only header bytes are removed, not necessarily body bytes; partial pipelining semantics could be fragile (likely unused in this test).

**Study notes**
- Designed as a controlled fixture, not a full HTTP server.
- Key value: captures raw incoming request bytes for assertions (headers/body/content-length behavior).

---

### FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply_local/tst_qnetworkreply_local.cpp`

**Purpose**
- End-to-end auto tests for `QNetworkReply` over `http`, `unix+http`, and `local+http` (when local sockets are enabled), focusing on payload upload semantics and local-server-name routing.

**Important symbols/configuration**
- `QTEST_THROW_ON_FAIL` for immediate failure behavior.
- Test data setup:
  - `initTestCase_data()` provides `scheme` rows (`http`, optionally `unix+http`, `local+http`).
- Helpers:
  - `getServerForCurrentScheme()` creates/binds TCP or local server.
  - `getUrlForCurrentScheme()` builds URL from scheme/address.
- Test cases:
  - `get()`: simple GET, expects body `"Hello World!"` and status 200.
  - `requestWithPayload_data()/requestWithPayload()`: PUT/POST/custom verbs with payload; validates server-observed `Content-Length` and body framing.
  - `emptyDeviceUpload_data()/emptyDeviceUpload()`: empty sequential/non-sequential devices; asserts whether `Content-Length` is present by method/verb.
  - `fullServerName_data()/fullServerName()` (`QT_CONFIG(localserver)` only): verifies `FullLocalServerNameAttribute` works and request line/host header are correct.
- Local test device:
  - `EmptySequentialDevice` (`QIODevice`, `isSequential()==true`).

**Dependencies**
- Qt Test (`QTest`, `QTRY_VERIFY`, data-driven rows).
- Qt Network (`QNetworkAccessManager`, `QNetworkReply`, `QNetworkRequest`, local server attributes).
- `minihttpserver.h` fixture.

**Integration role**
- Validates request construction and transport behavior in Qt Network’s local/TCP paths, especially around upload bodies and local socket addressing.

**Risks**
- In `requestWithPayload_data()`, row `"get"` currently sets `Method::Put` (not `Get`), which may reduce GET-with-payload coverage.
- Local-socket tests are conditionally skipped on Android/UIKit for platform behavior limitations.
- Assertions depend on fixture parsing assumptions (single-request framing, content-length parsing).

**Study notes**
- Strong self-contained design: no external server dependency, per-test ephemeral endpoints.
- Particularly useful for understanding how Qt decides `Content-Length` emission for empty devices and custom verbs.

