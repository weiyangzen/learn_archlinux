# Research: sources/desktop/qtbase/tests/auto/network/socket/qtcpserver/tst_qtcpserver.cpp

Source group: `group-016375-69312af9e2c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/socket/qtcpserver/.gitignore`
- **Purpose:** Ignores local test artifacts produced by this test suite.
- **Important entries:** `tst_qtcpserver`, `crashingServer/crashingServer`, `crashingServer/crashingServer.exe`.
- **Integration role:** Keeps platform-specific binaries (Unix + Windows) out of version control for the main test binary and crash helper executable.
- **Risk notes:** If helper binary name/path changes, stale ignore patterns can miss new artifacts.

### `sources/desktop/qtbase/tests/auto/network/socket/qtcpserver/BLACKLIST`
- **Purpose:** Declares known failing/unstable test rows by platform/configuration.
- **Important symbols/config:** Section names map to specific QTest functions/rows, e.g. `[listenWhileListening:WithSocks5Proxy]`, `[ipv6Server:WithoutProxy]`, `[serverAddress]`.
- **Dependencies:** Tied to QTest row naming in `tst_qtcpserver.cpp`; comments reference tracked bugs (`QTBUG-103056`, `QTBUG-127568`).
- **Integration role:** CI/runtime suppression for expected failures on `linux`, `windows`, `osx`, `qnx`, `windows-10`, `macos-12 arm`, `macos arm`.
- **Risk notes:** Drift between test row names and blacklist keys silently removes intended coverage control.

### `sources/desktop/qtbase/tests/auto/network/socket/qtcpserver/CMakeLists.txt`
- **Purpose:** Build entrypoint for the `qtcpserver` auto-test subtree.
- **Important config:**  
  - Standalone mode bootstrap when `NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`.  
  - Requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- **Dependencies:** `crashingServer` helper target and `test` subdirectory are both mandatory via `add_subdirectory(...)`.
- **Integration role:** Ensures crash helper is built alongside tests that depend on subprocess crash behavior.
- **Risk notes:** Misconfigured standalone flags or missing `Qt6BuildInternals` breaks out-of-tree test execution.

### `sources/desktop/qtbase/tests/auto/network/socket/qtcpserver/tst_qtcpserver.cpp`
- **Purpose:** Comprehensive behavioral test suite for `QTcpServer` across listen/bind, pending queue, proxy, IPv4/IPv6, descriptor adoption, and signal semantics.
- **Important symbols/configuration:**
- `tst_QTcpServer` test object with many `private slots` test cases and `_data` providers.
- Global data columns: `setProxy`, `proxyType` drive two-mode execution (`WithoutProxy`, optional `WithSocks5Proxy`).
- Compile guards: `_WIN32`, `Q_OS_LINUX`, `QT_NO_NETWORKPROXY`, `QT_CONFIG(process)`, `QT_CONFIG(socks5)`.
- Linux/QEMU workaround path: `shouldSkipIpv6TestsForBrokenGetsockopt()` + `ipv6GetsockoptionMissing(...)`.
- Custom helper classes: `ThreadConnector`, `SeverWithBlockingSockets`, `MyProxyFactory`, `Qtbug14268Helper`, `NonListeningTcpServer`, `DerivedServer`.
- **Dependencies:**
- Qt modules/types: `QTcpServer`, `QTcpSocket`, `QNetworkProxy`, `QNetworkInterface`, `QSignalSpy`, `QProcess`, `QTestEventLoop`.
- External test infra: `../../../network-settings.h` (`QtNetworkSettings`) and optional test network/proxy endpoints.
- OS socket APIs: `socket/bind/listen/getsockopt/ioctl` or Winsock equivalents.
- **Integration role:**
- Validates core `QTcpServer` contract used by Qt Network stack: connection acceptance, queue limits, error reporting, proxy selection/failure, pause/resume accepting, and `pendingConnectionAvailable` behavior in base vs derived server implementations.
- Exercises historical regressions (`qtbug6305`, `qtbug14268`) as non-regression anchors.
- **Risk notes:**
- Flaky timing/network sensitivity: multiple `waitFor...`, fixed sleeps, threaded connector, and real socket scheduling.
- Environmental coupling: requires reachable network test services unless skipped.
- Port collision risk from fixed ports (`11423`, `8944`, `7896`) on shared runners.
- Platform divergence intentionally handled via skips/blacklist; real behavior may be under-covered on excluded targets.
- **Study notes:**
- Read `initTestCase_data/init/cleanup` first to understand proxy-mode matrix and global side effects.
- Group tests by concern: basic lifecycle, IPv6/dual-stack, proxy handling, descriptor/low-level socket behavior, and signal ordering.
- For semantics focus, compare `newConnection` vs `pendingConnectionAvailable` in `pendingConnectionAvailable()` with `DerivedServer::incomingConnection()`.

