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
