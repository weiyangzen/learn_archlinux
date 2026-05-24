# Research: sources/desktop/qtbase/tests/auto/network/access/http2/CMakeLists.txt

Source group: `group-016325-672cd8814514`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/http2/CMakeLists.txt`

- **Purpose:** Declares and wires the `tst_http2` autotest target for Qt Network HTTP/2 behavior.
- **Important symbols/configuration:**
  - Conditional standalone setup: `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`.
  - `qt_internal_add_test(tst_http2 ...)` with sources `http2srv.cpp/.h` and `tst_http2.cpp`.
  - Links private/internal APIs: `Qt::CorePrivate`, `Qt::NetworkPrivate`, `Qt::TestPrivate`.
  - Test cert assets: `certs/fluke.key`, `certs/fluke.cert`.
  - `BUNDLE_ANDROID_OPENSSL_LIBS` for Android runtime SSL availability.
- **Dependencies:** Qt test infrastructure + Qt Network private internals + SSL test cert files.
- **Integration role:** Build entry point that makes the in-process HTTP/2 server and test suite executable under Qt’s test system.
- **Risks:** Heavy use of private modules means breakage risk when internals change; cert testdata pathing must stay correct.
- **Study notes:** Good map of “what this test relies on” before diving into behavior code.

---

## FILE: `sources/desktop/qtbase/tests/auto/network/access/http2/http2srv.cpp`

- **Purpose:** Implements a minimal but protocol-aware in-process HTTP/2 test server (TLS ALPN, h2c upgrade, direct modes) used to drive client-side Qt HTTP/2 tests.
- **Important symbols/configuration:**
  - Connection modes: `H2Type` handling (`h2Alpn`, `h2c`, `h2Direct`, `h2cDirect`).
  - Handshake/state flags: `waitingClientPreface`, `waitingClientSettings`, `waitingClientAck`, `upgradeProtocol`, `connectionError`.
  - Frame I/O pipeline: `FrameReader`/`FrameWriter`, handlers `handleSETTINGS`, `handleDATA`, `handleWINDOW_UPDATE`, `processRequest`.
  - Flow-control state: `sessionRecvWindowSize`, `sessionCurrRecvWindow`, per-stream `streamWindows`, `suspendedStreams`.
  - HPACK encode/decode path: `encoder`, `decoder`, `pendingMaxTableSizeUpdate`.
  - Behavior toggles for scenarios: push promise, early error, GOAWAY emulation, redirects, trailing HEADERS, auth challenge/required, informational 1xx.
- **Dependencies:** Qt Network private HTTP/2 + HPACK internals, TCP/SSL sockets, HTTP/1.1 parser via `QHttpNetworkReplyPrivate` for h2c upgrade bootstrap.
- **Integration role:** Acts as deterministic peer endpoint that emits test signals and injects protocol edge cases for `tst_http2`.
- **Risks:**
  - Intentional simplifications may diverge from full RFC behavior; safe for tests but not production semantics.
  - Uses private classes/APIs (`QHttpNetworkReplyPrivate`, internal frame/HPACK classes).
  - Some frame types marked TODO (PING/GOAWAY/RST_STREAM handling not exhaustive).
  - State-machine correctness depends on queued event ordering and thread interactions.
- **Study notes:** Core learning file for Qt’s internal HTTP/2 expectations: preface/settings sequencing, stream-ID validation, flow-control accounting, and error signaling patterns.

---

## FILE: `sources/desktop/qtbase/tests/auto/network/access/http2/http2srv.h`

- **Purpose:** Declares `Http2Server`, a `QTcpServer` subclass exposing invokable frame/connection operations and rich test signals.
- **Important symbols/configuration:**
  - `H2Type` enum defines 4 transport/negotiation modes.
  - `RawSettings` (`QMap<Http2::Settings, quint32>`) models SETTINGS payload expectations.
  - Public scenario controls: `enablePushPromise`, `setResponseBody`, `enableSendEarlyError`, `setContentEncoding`, auth/redirect/trailing-headers/GOAWAY knobs.
  - `Q_INVOKABLE` methods used across threads (`startServer`, frame senders, protocol handlers).
  - Signal surface for assertions: preface/status/errors/received request/data/window updates.
  - Internal stores: active/closed streams, per-stream windows, suspended send offsets.
- **Dependencies:** Private Qt Network HTTP/2/HPACK/request-reply headers, Qt object/threading primitives, STL containers.
- **Integration role:** Contract layer between test harness and server implementation; enables worker-thread control via queued invocations.
- **Risks:** Header exposes many mutable test toggles; misuse/order issues can create non-deterministic behavior in new tests.
- **Study notes:** Best quick reference for available server capabilities and observable signals before reading implementation/test logic.

---

## FILE: `sources/desktop/qtbase/tests/auto/network/access/http2/tst_http2.cpp`

- **Purpose:** End-to-end and regression-oriented Qt HTTP/2 client tests using `QNetworkAccessManager` and lower-level `QHttpNetworkConnection` against `Http2Server`.
- **Important symbols/configuration:**
  - Default client config helpers: `qt_defaultH2Configuration()`, `qt_H2ConfigurationToSettings()`.
  - Threaded server lifecycle: worker `QThread`, `ServerPtr` custom deleter, queued invocations.
  - Shared test state counters/flags: `nRequests`, `nSentRequests`, `prefaceOK`, `serverGotSettingsACK`, `windowUpdates`.
  - Coverage areas include:
    - transport negotiation (`h2c`, `h2cDirect`, `h2Alpn`, `h2Direct`);
    - flow control (client/server-side);
    - PUSH_PROMISE;
    - GOAWAY behaviors and mapped client errors;
    - early response/error races;
    - abort paths;
    - preconnect (`connectToHost*`) behavior;
    - frame sizing and DATA frame structure;
    - content-encoding decode paths (`gzip/deflate/br/zstd` by build flags);
    - auth challenge/success/failure behavior;
    - redirect policy;
    - trailing HEADERS;
    - low concurrent stream limits;
    - header-table-size edge case.
- **Dependencies:** Qt Test, Qt Network public + private internals, SSL feature gates, event loop helpers (`QTestEventLoop`, `QSignalSpy`, `QSemaphore`, `QDeadlineTimer`).
- **Integration role:** Main verification harness for HTTP/2 protocol handler behavior, error mapping, and connection reuse semantics in Qt Network.
- **Risks:**
  - Timing-sensitive/race tests can be flaky across CI environments and emulators (explicit ARM-on-x86 skip exists).
  - Relies on self-signed certs and private internals; environment/backend differences matter.
  - Global/env side effects (`QT_NETWORK_H2C_ALLOWED`, temporary keychain env) require careful cleanup.
- **Study notes:** Start with `singleRequest`, `flowControl*`, `authenticationRequired`, and `earlyError` to understand baseline, windowing, auth retry, and race-hardening intent.

