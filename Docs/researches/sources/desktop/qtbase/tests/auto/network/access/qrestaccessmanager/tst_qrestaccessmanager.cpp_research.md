# Research: sources/desktop/qtbase/tests/auto/network/access/qrestaccessmanager/tst_qrestaccessmanager.cpp

Source group: `group-016352-64fdf22676a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qrestaccessmanager/CMakeLists.txt`

- **Purpose**: Defines the `tst_qrestaccessmanager` auto-test target for Qt Network REST access manager behavior.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project`, and pulls `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Test target: `qt_internal_add_test(tst_qrestaccessmanager ...)`.
  - Sources: `tst_qrestaccessmanager.cpp`, `httptestserver.cpp`, `httptestserver_p.h`.
  - Link deps: `Qt::Network`, `Qt::CorePrivate`.
- **Dependencies**: Qt internal test infra + Qt Network; private Core API use is explicit via `Qt::CorePrivate`.
- **Integration role**: Wires this test directory into Qt’s test build in both in-tree and standalone modes.
- **Risks**: Reliance on private Qt APIs can make tests sensitive to internal refactors.
- **Study notes**: If build issues appear, first check standalone-vs-in-tree path and `Qt6BuildInternals` availability.

---

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qrestaccessmanager/httptestserver.cpp`

- **Purpose**: Implements a minimal local HTTP test server used to inspect incoming requests and synthesize controlled responses (including chunked body delivery timing).
- **Important symbols/config**:
  - `HttpTestServer : QTcpServer`, listens on `QHostAddress::LocalHost`.
  - `url()` returns `http://127.0.0.1:<port>`.
  - Single active socket model: `m_socket` + `Q_ASSERT(!m_socket)` on new connection.
  - Request parse state machine: `ReadingMethod -> ReadingUrl -> ReadingStatus -> ReadingHeader -> ReadingBody -> AllDone`.
  - Parsing helpers: `readMethod`, `readUrl`, `readStatus`, `readHeaders`, `readBody`.
  - Response assembly from `HttpData`, with optional chunk pacing via `ResponseControl.responseChunkSize` and `readyForNextChunk`.
- **Dependencies**:
  - Qt networking (`QTcpServer`, `QTcpSocket`, `QHttpHeaders`).
  - Event loop pumping (`QCoreApplication::processEvents`, `qApp->processEvents`).
  - Internal locale helper `ascii_isspace` from `<private/qlocale_p.h>`.
- **Integration role**: Acts as deterministic in-process server fixture for `tst_qrestaccessmanager`, enabling method/body/header/status/streaming tests without external services.
- **Risks**:
  - Designed for one concurrent connection only; concurrency is intentionally unsupported.
  - Parser is intentionally narrow (no chunked transfer decoding, limited method rules, simplistic HTTP version parse).
  - Heavy `processEvents()` loops can hide reentrancy/timing issues in tests.
  - Uses `Q_ASSERT` for correctness; behavior differs in non-assert builds.
- **Study notes**:
  - Host header is post-parsed to update request URL host/port.
  - `readBody` depends on `Content-Length`; absent header results in zero-length body.
  - Chunk-response path is key for `readText()` streaming behavior tests.

---

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qrestaccessmanager/httptestserver_p.h`

- **Purpose**: Declares lightweight request/response data carriers and the test HTTP server interface.
- **Important symbols/config**:
  - `HttpData`: `url`, `status`, `body`, `method`, `port`, `version`, `headers`.
  - `ResponseControl`: `respond`, `responseChunkSize`, `readyForNextChunk`.
  - `HttpTestServer`:
    - Public parser state `State` and method enum `Method`.
    - `Handler` callback signature: `(const HttpData&, HttpData&, ResponseControl&)`.
    - `setHandler(...)` installs testcase-controlled behavior.
- **Dependencies**: Qt Network (`QTcpServer`, `QHttpHeaders`), Qt Core (`QUrl`), `<functional>`.
- **Integration role**: Shared contract between server implementation and tests; makes request capture/response injection explicit and type-safe.
- **Risks**:
  - Public mutable parse state/fragment expose internal mechanics; fine for tests, fragile for broader reuse.
  - Include guard typo (`QRESTACCESSSMANAGER...`) is consistent but easy to misread.
- **Study notes**: `Handler` is the main extension seam; most test scenarios are built by mutating `HttpData response` + `ResponseControl`.

---

## FILE: `sources/desktop/qtbase/tests/auto/network/access/qrestaccessmanager/tst_qrestaccessmanager.cpp`

- **Purpose**: End-to-end and API-surface tests for `QRestAccessManager`/`QRestReply` behavior: construction, callback typing/lifetime, request overloads, status/error semantics, and body/json/text decoding.
- **Important symbols/config**:
  - Test slots: `initialization`, `destruction`, `callbacks`, `requests` (`#if QT_CONFIG(http)`), `reply`, `errors`, `body`, `json`, `text`, `textStreaming`.
  - Macros:
    - `VERIFY_REPLY_OK` for request/method/success checks.
    - `VERIFY_HTTP_ERROR_STATUS` for HTTP-status-vs-network-error expectations.
    - `VERIFY_TEXT_REPLY_OK` / `VERIFY_TEXT_REPLY_ERROR` for charset paths.
  - Compile-time callback checks via `isCompatibleCallback(...)` and `QtPrivate::AreFunctionsCompatible`.
  - Uses `HttpTestServer` handler to capture `serverSideRequest` and control response.
- **Dependencies**:
  - Qt Network REST stack: `QRestAccessManager`, `QRestReply`, `QNetworkAccessManager`, `QNetworkReply`, `QNetworkRequestFactory`.
  - HTTP multipart (`QHttpMultiPart`) gated by `QT_CONFIG(http)`.
  - Qt Test (`QTest`, `QTRY_*`, ignored warnings), JSON, string converters.
  - Private Qt feature header `<QtCore/private/qglobal_p.h>`.
- **Integration role**: Primary behavioral contract test for REST convenience APIs over QNAM, including overload coverage and callback safety when context objects/managers are destroyed.
- **Risks**:
  - Timing-sensitive assertions use short waits (`qWait(20)`), potentially flaky on slow/loaded CI.
  - Several checks depend on warning text literals; message changes can break tests.
  - Localhost/socket/event-loop assumptions may vary across environments.
  - Coverage is broad for API overloads but intentionally tied to this custom test server’s simplified HTTP behavior.
- **Study notes**:
  - Key distinction tested: HTTP non-2xx is treated as unsuccessful (`isSuccess()==false`) but not necessarily `hasError()`.
  - `callbacks()` is especially valuable for template/SFINAE regression detection in overload resolution.
  - `text()` + `textStreaming()` stress charset parsing robustness, malformed UTF handling, and incremental decode behavior.

