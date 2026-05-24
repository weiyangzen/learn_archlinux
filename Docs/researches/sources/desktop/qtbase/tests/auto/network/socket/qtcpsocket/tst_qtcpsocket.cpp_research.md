# Research: sources/desktop/qtbase/tests/auto/network/socket/qtcpsocket/tst_qtcpsocket.cpp

Source group: `group-016378-9a6046e40225`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/socket/qtcpsocket/.gitignore`
- **Purpose**: Keeps locally built test executables out of version control.
- **Ignored artifacts**:
  - `tst_qtcpsocket` (main auto-test binary)
  - `stressTest/stressTest` (auxiliary stress tool binary)
  - `crashingServer/crashingServer` (helper server binary)
- **Integration role**: Supports clean repo state for Qt test development/CI by excluding generated binaries.
- **Risks**:
  - If binary names change in build scripts, stale artifacts may stop being ignored.
- **Study notes**:
  - This file implies test infrastructure includes helper programs beyond the main test binary.

### `sources/desktop/qtbase/tests/auto/network/socket/qtcpsocket/BLACKLIST`
- **Purpose**: Declares platform/config-specific expected failures/skips for `tst_qtcpsocket` test rows.
- **Important structure**:
  - Section headers like `[timeoutConnect:WithSocks5Proxy:ip]` map to specific test function + data row.
  - Body lines specify affected environments (`windows`, `qnx ci`, `macos arm`, `windows-10 gcc developer-build`).
  - Inline bug references (e.g., `QTBUG-101274`, `QTBUG-66247`) document known issues.
- **Integration role**:
  - Stabilizes CI by suppressing known flaky/failing matrix combinations without removing coverage everywhere.
  - Closely coupled to data-driven row names in `tst_qtcpsocket.cpp`; renaming rows can invalidate blacklist entries.
- **Risks**:
  - Silent coverage erosion if blacklist grows without periodic cleanup.
  - Fragility from exact string matching of row names.
- **Study notes**:
  - Major pain points are proxy + timeout/error-path tests on QNX/Windows and some bind cases on macOS ARM.

### `sources/desktop/qtbase/tests/auto/network/socket/qtcpsocket/CMakeLists.txt`
- **Purpose**: Builds the `qtcpsocket` auto-test subtree with conditional gating.
- **Important configuration**:
  - Standalone-test bootstrap when not building as part of full Qt (`find_package(Qt6BuildInternals ... STANDALONE_TEST)`).
  - Hard gate: `if(NOT QT_FEATURE_private_tests) return()`.
  - Subdirs:
    - Always adds `test`.
    - Adds `stressTest` except on `VXWORKS`.
- **Dependencies**:
  - Qt build internals package and private test feature flags.
- **Integration role**:
  - Entry point wiring for this test suite in Qt’s CMake-based test build graph.
- **Risks**:
  - Platform exclusions (e.g., VxWorks) can hide regressions in helper-tool-dependent scenarios.
- **Study notes**:
  - `stressTest` is optional by platform, and its absence affects scenarios like sudden disconnect stress validation.

### `sources/desktop/qtbase/tests/auto/network/socket/qtcpsocket/tst_qtcpsocket.cpp`
- **Purpose**: Comprehensive Qt auto-test suite for `QTcpSocket` behavior across connection lifecycle, I/O semantics, errors, threading, proxies, and platform edge cases.
- **Core symbols and test scaffolding**:
  - `class tst_QTcpSocket : QObject`: main test class with many `private slots` test cases.
  - `newSocket()`: central factory choosing `QSslSocket` vs `QTcpSocket` based on global `ssl` data row.
  - Global data rows in `initTestCase_data()` define matrix axes:
    - `setProxy` (on/off)
    - `proxyType` (`Socks5Proxy`, `HttpProxy`, auth variants)
    - `ssl` (if SSL enabled)
  - Proxy auth handler: `proxyAuthenticationRequired(...)` sets test credentials.
  - Event-loop helpers: static `enterLoop/exitLoop/timeout`, `loopLevel` guard.
  - Local helper types:
    - `SocketPair` for connected local endpoint pairs.
    - `ReceiverThread`, `TestThread`, `TestThread2`, `RemoteCloseErrorServer`, `Foo` for multithreaded/specialized scenarios.
- **Major tested areas**:
  - Construction invariants (`constructing`, socket defaults).
  - Bind/connect behaviors including post-bind host resolve (`bind`, `bindThenResolveHost`).
  - Descriptor adoption and validity (`setSocketDescriptor`, `setInvalidSocketDescriptor`, `socketDescriptor`).
  - Blocking and non-blocking protocol interactions (IMAP/HTTP/FTP flows).
  - Timeout and error mapping (`timeoutConnect`, `connectToHostError`, `connectionRefused`, host-not-found).
  - State transitions on close/disconnect race windows (`delayedClose`, `disconnectWhile...`, `remoteCloseError`, `abortiveClose`).
  - Buffer semantics (`partialRead`, `unget`, `readLine`, `readAllAfterClose`, `increaseReadBufferSize`, overflow/write interplay).
  - Thread affinity and threaded usage (`socketInAThread`, `socketsInThreads`, `moveToThread0`).
  - Proxy-specific behavior (`invalidProxy`, `proxyFactory`) when network proxy support is enabled.
  - Regression tests tied to historical bugs (`qtbug14268_peek`, `taskQtBug5799...`, `taskQtBug7054...`).
- **Dependencies**:
  - Qt modules: `QtTest`, `QtNetwork` (`QTcpSocket`, `QTcpServer`, `QNetworkProxy`, `QHostInfo`, optionally `QSslSocket`), core threading/event classes.
  - Private API: `private/qhostinfo_p.h` (`qt_qhostinfo_clear_cache`, `qt_qhostinfo_cache_inject`).
  - Test infra: `../../../network-settings.h` (`QtNetworkSettings::*` endpoints, verification helpers, protocol reply comparators).
  - Optional OS APIs for socket descriptor and Linux FIFO case.
  - Optional `QProcess` for stress subprocess scenario.
- **Integration role**:
  - High-surface regression safety net for QtNetwork socket layer, especially around async state machines and platform-specific behavior.
  - Consumed by CI with matrix filtering via `BLACKLIST`.
- **Risks / fragility points**:
  - Heavy external-network dependency (`QtNetworkSettings` servers/proxies); can cause flakes/timeouts.
  - Timing-sensitive event-loop tests (`waitFor...`, `singleShot`, nested loops) are race-prone across platforms/CI load.
  - Uses private host-info cache APIs, increasing coupling to internals.
  - Some tests conditionally skip for proxies/SSL/platforms, reducing coverage in those modes.
- **Study notes**:
  - Start analysis from lifecycle buckets: construction → connect/bind → I/O → close/error → thread/proxy.
  - Track tests by `QFETCH_GLOBAL` usage; many semantics differ materially with `setProxy`/`ssl`.
  - Correlate blacklist entries with exact row labels in this file to understand active CI exclusions.

