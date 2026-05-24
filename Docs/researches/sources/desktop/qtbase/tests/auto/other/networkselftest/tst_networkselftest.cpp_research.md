# Research: sources/desktop/qtbase/tests/auto/other/networkselftest/tst_networkselftest.cpp

Source group: `group-016434-2f9146ade5de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/networkselftest/BLACKLIST`

**Purpose**
- Declares known platform-specific skips/failures for `networkselftest` subtests.

**Important Symbols / Configuration**
- `# QTBUG-27571`: tracks the underlying issue.
- `[ftpProxyServer]` blacklisted on `windows-10`.
- `[smbServer]` blacklisted on `opensuse-leap`.

**Dependencies**
- Consumed by Qt test infrastructure’s blacklist handling for per-testcase/per-platform exclusion.

**Integration Role**
- Prevents noisy CI failures on known-broken environments while preserving coverage elsewhere.

**Risks**
- Can mask regressions if entries are not periodically revalidated.
- Narrow OS labels may become stale as distro/OS naming evolves.

**Study Notes**
- Treat this file as policy/triage state, not protocol logic.
- Cross-check bug status before adding/removing blacklist entries.


## `sources/desktop/qtbase/tests/auto/other/networkselftest/CMakeLists.txt`

**Purpose**
- Defines build/test target `tst_networkselftest` and required runtime test services.

**Important Symbols / Configuration**
- Standalone-test bootstrap when not building inside full Qt.
- `qt_internal_add_test(tst_networkselftest ...)`.
- Linked libs: `Qt::CorePrivate`, `Qt::Network`.
- `QT_TEST_SERVER_LIST`: `"danted" "squid" "apache2" "ftp-proxy" "vsftpd" "cyrus" "echo"`.

**Dependencies**
- Qt internal CMake macros (`Qt6BuildInternals`, `qt_internal_add_test`).
- External/integration services expected in test environment (proxy/ftp/http/imap/echo stack).

**Integration Role**
- Encodes infra contract: this test is integration-heavy and expects a provisioned network test server ecosystem.

**Risks**
- Service list drift vs actual test logic can break CI provisioning.
- Use of `CorePrivate` implies tighter coupling to Qt internals than pure public API tests.

**Study Notes**
- When failures occur, verify service containers/hosts first, then test code.
- `QT_TEST_SERVER_LIST` is a key entry point for infra debugging.


## `sources/desktop/qtbase/tests/auto/other/networkselftest/tst_networkselftest.cpp`

**Purpose**
- End-to-end self-test of Qt network stack against real services: DNS, TCP reachability, FTP/IMAP/HTTP/HTTPS, HTTP proxy auth modes, SOCKS5 (with/without auth), and SMB access.

**Important Symbols / Configuration**
- `tst_NetworkSelfTest` test class with many protocol-specific slots.
- `Chat` DSL (`Send`, `Expect`, `DiscardUntil`, `Reconnect`, `StartEncryption`, etc.) for scripted socket dialogues.
- `netChat()` interpreter executes chat scripts over `QTcpSocket`/`QSslSocket`.
- Timeouts: `defaultReadTimeoutMS = 4000`, connection waits typically `10000`.
- Environment split via `QT_TEST_SERVER` and feature gates like `QT_NO_SSL`, `QT_CONFIG(process)`.
- Uses `QtNetworkSettings` (`../../network-settings.h`) for host/service mapping and connectivity checks.
- `qt_ForceTlsSecurityLevel()` (OpenSSL builds) influences TLS behavior in tests.
- `ftpProxyServer()` currently hard-skipped (`QSKIP("FTP not currently supported.")`).

**Dependencies**
- Qt modules: `QtTest`, `QtNetwork`, `QtCore` (including private `qiodevice_p.h` for timeout helper).
- External services on fixed ports (7, 13, 21, 22, 80, 139, 143, 443, 1080/1081, 2121, 3128/3129/3130).
- Platform tools: `smbclient` on non-Windows SMB path; native UNC on Windows.
- Credentials/protocol expectations hardcoded for test server fixtures (e.g., basic auth token, FTP file sizes).

**Integration Role**
- Acts as an infrastructure gate validating that test-network assumptions are correct before other network-dependent Qt tests run.
- Also validates low-level socket behavior and protocol handling in realistic, multi-service scenarios.

**Risks**
- High flakiness potential from network timing, DNS, remote service drift, and environmental misconfiguration.
- Hardcoded fixture data (paths, file lengths, auth headers) is brittle if server images/configs change.
- Uses permissive TLS test behavior (`ignoreSslErrors`) suitable for test infra but not production-like trust checks.
- Some assertions depend on exact server response formatting; server upgrades may cause false failures.

**Study Notes**
- Read `initTestCase()` first: it defines the required environment contract.
- Understand `Chat` + `netChat()` once; most protocol tests are declarative scripts built on that abstraction.
- Distinguish Docker test server behavior (`QT_TEST_SERVER`) from legacy/shared-host assumptions; many branches are conditioned on this.
- SMB and proxy tests are especially environment-sensitive and common failure hotspots.

