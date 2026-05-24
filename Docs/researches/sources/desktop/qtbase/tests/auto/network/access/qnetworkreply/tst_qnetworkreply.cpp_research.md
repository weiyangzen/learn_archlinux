# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/tst_qnetworkreply.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/tst_qnetworkreply.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/tst_qnetworkreply.cpp/chunk-7cce27777c78-00001-of-00002_research.md` |
| 2 | 262144-419966 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/tst_qnetworkreply.cpp/chunk-7cce27777c78-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7cce27777c78-00001-of-00002`

## CHUNK Notes — `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/tst_qnetworkreply.cpp` (bytes 0–262144)

### Purpose
This chunk defines the main test harness for `QNetworkReply`/`QNetworkAccessManager` behavior across file/data/FTP/HTTP/HTTPS, including request methods, redirects, auth, proxying, cookies, caching, upload/download progress, and connection reuse. It is a broad regression suite with many Qt bug references (`QTBUG-*`) encoded as targeted tests.

### Important symbols and configuration
- `class tst_QNetworkReply : QObject`
  - Central test fixture with many `private slots` test cases.
  - Shared state: `QNetworkAccessManager manager`, custom `MyCookieJar`, temp file paths, proxy list, SSL backend flags, event-loop coordination.
- Request runners:
  - `runSimpleRequest`, `runCustomRequest`, `runMultipartRequest`, `waitForFinish`.
  - These normalize async/sync request execution and timeout/error handling.
- Helper infrastructure:
  - `MiniHttpServer`: lightweight controllable TCP/SSL test server, request capture, header parsing (`Content-Length`), redirect/broken-reply simulation.
  - `BlockingTcpServer`, `FastSender`, `RateControlledReader`: flow-control/rate/progress tests.
  - `DataReader`, `SlowReader`: consume reply data via signals.
  - `SocketPair`, `QLocalServer` path: streaming upload-device tests.
  - `MyMemoryCache`, `MySpyMemoryCache`: cache semantics and instrumentation.
  - `MyProxyFactory`: proxy-selection behavior checks.
  - `SslServer`: minimal HTTPS endpoint for SSL/upload tests.
- Key compile/runtime gates:
  - `QT_CONFIG(...)` for `ssl`, `http`, `networkproxy`, `localserver`, `process`, `networkdiskcache`.
  - `QT_BUILD_INTERNAL` enables extra private/internal tests.
  - `QT_TEST_SERVER`/`QtNetworkSettings` select external test infrastructure and cert paths.
- Utility constants/helpers:
  - Redirect response builders (`301/302/307/308`), `httpEmpty200Response`, `md5sum`, `validateRedirectedResponseHeaders`.

### Dependencies
- Qt Test stack: `QTest`, `QSignalSpy`, `QTestEventLoop`, `QVERIFY/QCOMPARE/QSKIP/QEXPECT_FAIL`.
- Qt Network stack: `QNetworkAccessManager`, `QNetworkReply`, proxy/cookie/cache APIs, SSL APIs.
- External test settings: `../../../network-settings.h` (`QtNetworkSettings::*` hostnames, proxies, server checks).
- Test assets/resources: files like `rfc3252.txt`, `bigfile`, images, and gzip/zstd resources.
- Optional external executables: `echo` process test path.

### Integration role
- Acts as a high-surface regression contract for Qt Network Access behavior.
- Verifies protocol-specific correctness and cross-feature interactions:
  - GET/PUT/POST/DELETE/custom verbs.
  - Auth/proxy-auth caching and synchronous-mode behavior.
  - Redirect semantics with request bodies (notably 307/308 body forwarding expectations).
  - Cache policy interpretation (`AlwaysNetwork`, `PreferCache`, `AlwaysCache`, revalidation).
  - Signal correctness (`finished`, `errorOccurred`, progress signals).
  - Connection reuse and proxy command formatting.
- Confirms behavior under both real network test server and local synthetic servers.

### Risks and fragility hotspots
- Timing-sensitive logic (`QTimer`, wait loops, signal-count progress heuristics) can be flaky under slow/virtualized CI.
- Strong dependence on external infrastructure (`QtNetworkSettings` servers/proxies/certs); many tests skip/fail if unavailable.
- Platform/backend variance:
  - SSL backend differences (`SecureTransport`, `Schannel`, OpenSSL behavior).
  - OS-specific file permission and UNC/SMB handling.
- Shared mutable fixture state (`manager` proxy/cache/auth/cookies) requires strict cleanup; leakage can cause order-dependent failures.
- Some known expectation gaps are explicitly marked (`QEXPECT_FAIL`, disabled/skipped tests).

### Study notes
- Start by understanding helper classes (`MiniHttpServer`, request runners); most tests compose around them.
- Group tests by concern for easier navigation: protocol basics, auth/proxy, caching, redirects, upload/download flow control, SSL.
- Pay attention to synchronous vs asynchronous code paths; this suite intentionally tests both.
- This is only chunk `1/2`; several declared tests are not yet visible here, and the chunk ends mid-function (`httpReUsingConnectionFromFinishedSlot`).

### Chunk 2: `chunk-7cce27777c78-00002-of-00002`

## `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/tst_qnetworkreply.cpp` (chunk `00002-of-00002`)

### Purpose
This chunk is the large back half of `tst_QNetworkReply`, focused on regression and behavior tests for `QNetworkReply`/`QNetworkAccessManager` under real protocol edge cases: SSL handling, auth caching, redirects, compression/decompression, connection reuse/expiry, timeout behavior, abort/close semantics, upload retry/corruption, and reply lifetime management.

### Important Symbols / Configuration
- Test helpers/classes:
  - `HttpRecursiveCreationHelper`
  - `GetFromHttpIntoBuffer2Server`, `GetFromHttpIntoBuffer2Client`
  - `AuthenticationCacheHelper`
  - `QtBug13431Helper`, `QtBug27161Helper`, `Qtbug25280Server`
  - `RateLimitedUploadDevice`
  - `SameOriginRedirector`
  - `PutWithServerClosingConnectionImmediatelyHandler`, `PutWithServerClosingConnectionImmediatelyServer`
- Key test groups in this chunk:
  - SSL: `ignoreSslErrorsList*`, `sslConfiguration*`, `encrypted`, `abortOnEncrypted`, `sslSessionSharing*`
  - Buffering/IO: `getFromHttpIntoBuffer*`, `ioGetFromHttpWithoutContentLength`, broken chunked/gzip cases
  - Auth/proxy cache behavior: `authenticationCacheAfterCancel`, `authenticationWithDifferentRealm`, `httpWithNoCredentialUsage`, `synchronousAuthenticationCache`
  - Redirect policy/method semantics: `ioHttpRedirect*`, `ioHttpRedirectPolicy*`, `ioHttpUserVerifiedRedirect`
  - Caching correctness: partial content/non-200 + compression removal paths, disk-cache redirect behavior
  - Compression: `contentEncoding*`, big payload, progress/error/404 cases
  - Connection behavior: cache expiry controls, HTTP/1 connection limits, resend idempotent requests
  - Lifecycle: auto-delete reply attributes/global manager setting, abort-and-error ordering
- Compile/runtime gates:
  - `#if QT_CONFIG(ssl/http/networkproxy/networkdiskcache/brotli/zstd)`
  - `#ifdef QT_BUILD_INTERNAL`
  - platform guards for Windows/macOS SecureTransport/Schannel
  - FTP availability via `ftpSupported`

### Dependencies
- Heavy use of Qt Test and Qt Network primitives: `QSignalSpy`, `QTestEventLoop`, `QTRY_*`, `QNetworkRequest` attributes, `QHttp1Configuration`, SSL config/session APIs.
- Relies on external in-test infrastructure defined elsewhere in the file/suite:
  - `MiniHttpServer`, `SslServer`, `QtNetworkSettings`, `waitForFinish`, `runSimpleRequest`, `runMultipartRequest`, `validateRedirectedResponseHeaders`, `MySpyMemoryCache`.
- Uses private/internal APIs in places (`QSslConfigurationPrivate`, private download buffer attribute behavior), indicating low-level contract testing.

### Integration Role
This is a protocol-contract and regression safety net for Qt Network internals. It validates cross-feature interactions that are easy to break in backend changes: redirects with method/body rewriting, auth cache rules, decompression and progress accounting, connection cache eviction timing, and signal ordering/lifetime semantics.

### Risks / Fragility
- Timing-sensitive and potentially flaky tests (explicit comments note instability/non-determinism).
- Many async/event-loop assertions depend on CI timing and socket scheduling.
- Static counters in helper slots and shared `manager` state require careful reset discipline.
- Behavior differences across SSL backends and OSes are handled by skips/workarounds, reducing uniform coverage.
- Some tests exercise private or semi-private behavior (download buffer, session-sharing internals), which can churn with internals.

### Study Notes
- Read this chunk by feature band, not by function order: SSL/auth, redirect policy, compression, cache/connection lifecycle.
- Pay close attention to `QNetworkRequest` attributes; they encode most test intent (redirect policy, sync mode, cache expiry, auth reuse, transfer timeout, auto-delete).
- For debugging regressions, these tests are a map of expected signal/error contracts (`finished`, `errorOccurred`, `redirected`, `metaDataChanged`, `readyRead`) under abnormal network conditions.
