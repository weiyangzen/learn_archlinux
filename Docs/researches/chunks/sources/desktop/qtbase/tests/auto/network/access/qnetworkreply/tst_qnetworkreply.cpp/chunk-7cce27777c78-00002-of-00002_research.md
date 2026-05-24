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
