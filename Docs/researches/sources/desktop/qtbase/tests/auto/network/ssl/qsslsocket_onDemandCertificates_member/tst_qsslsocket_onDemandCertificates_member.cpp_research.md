# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket_onDemandCertificates_member/tst_qsslsocket_onDemandCertificates_member.cpp

Source group: `group-016411-bfd933bdfe73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket_onDemandCertificates_member/BLACKLIST`

- **Purpose:** Declares known-failing/disabled test cases for this test target in specific environments.
- **Important configuration:**
  - References `QTBUG-101274` and skips `[onDemandRootCertLoadingMemberMethods:WithoutProxy]` on “qnx ci”.
  - References `QTBUG-63481` and blacklists `[onDemandRootCertLoadingMemberMethods]` with `*` (all environments matched by this stanza).
- **Dependencies:** Qt test blacklist parsing conventions (section labels align with QTest function/data row names).
- **Integration role:** Prevents noisy CI failures for known platform/issues while keeping the test in source.
- **Risks:** Broad `*` blacklisting can hide regressions if not revisited after bug fixes.
- **Study notes:** Cross-check bug status before trusting pass/fail trends for this test on CI dashboards.

## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket_onDemandCertificates_member/CMakeLists.txt`

- **Purpose:** Builds/registers `tst_qsslsocket_onDemandCertificates_member` as a Qt internal auto test.
- **Important configuration:**
  - Standalone test bootstrap when not building inside full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - Early `return()` unless `QT_FEATURE_private_tests` is enabled.
  - `qt_internal_add_test(...)` with source `tst_qsslsocket_onDemandCertificates_member.cpp`.
  - Links private libs: `Qt::CorePrivate`, `Qt::NetworkPrivate`.
  - Declares `QT_TEST_SERVER_LIST "squid" "danted"` and `BUNDLE_ANDROID_OPENSSL_LIBS`.
- **Dependencies:** Qt internal CMake macros/features, private Qt modules, test infra proxy servers.
- **Integration role:** Wires the test into Qt’s network/SSL test matrix with required proxy services.
- **Risks:** Private API linkage and server-list requirements reduce portability outside Qt CI-style environments.
- **Study notes:** This target is intentionally internal-facing; failures may be infrastructure-related (proxy services missing), not only code regressions.

## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket_onDemandCertificates_member/tst_qsslsocket_onDemandCertificates_member.cpp`

- **Purpose:** Verifies `QSslSocket` behavior for on-demand root certificate loading across direct and proxied TLS connections.
- **Important symbols/configuration:**
  - Test class: `tst_QSslSocket_onDemandCertificates_member`.
  - Gated by `#ifndef QT_NO_OPENSSL`; private/internal checks further gated by `QT_BUILD_INTERNAL`.
  - Constructor calls `qt_ForceTlsSecurityLevel()` (TLS policy setup).
  - Proxy matrix enum `ProxyTests` with type/auth bitmasks.
  - Data rows in `initTestCase_data()` cover no proxy, SOCKS5, SOCKS5+auth, HTTP, HTTP+basic auth.
  - `initTestCase()` validates reachability of proxy endpoints (`1080/1081`, `3128/3129/3130`) or skips when no test network settings.
  - `init()` sets app-wide proxy via `QNetworkProxy::setApplicationProxy(...)` and clears host cache (`qt_qhostinfo_clear_cache()`).
  - `newSocket()` installs `proxyAuthenticationRequired` slot; slot uses fixed creds `qsockstest/password`.
  - `waitForEncrypted()` runs event loop up to 30s; exits on `encrypted`, `sslErrors`, or timeout.
  - Main test `onDemandRootCertLoadingMemberMethods()` checks:
    - Empty CA cert list should fail.
    - Default config (on-demand loading path) should succeed.
    - Empty CA cert list again should fail.
    - Explicit empty `QSslConfiguration` behavior compared against `QSslSocketPrivate::rootCertOnDemandLoadingSupported()` with OS expectations.
- **Dependencies:**
  - QtTest (`QTEST_MAIN`, data-driven rows).
  - QtNetwork SSL/proxy/auth classes.
  - Internal/private headers (`qhostinfo_p.h`, `qsslsocket_p.h`) and `network-settings.h`.
  - External network target `www.qt.io:443` plus local/CI proxy services.
- **Integration role:** Regression coverage for certificate-loading semantics that depend on platform SSL backend and proxy path.
- **Risks:**
  - Network-coupled test can be flaky (DNS, internet reachability, proxy infra).
  - Uses global application proxy state; cleanup exists, but shared-process interference is still a general concern.
  - Final internal check calls `waitForEncrypted()` twice on the same socket path; second wait may observe different state/timing than first.
- **Study notes:**
  - Distinguish “empty CA list” vs “default/empty configuration” semantics; they are intentionally tested differently.
  - Platform expectation is explicit only for Linux/Windows and Apple; other platforms are marked undecided in comments.
  - BLACKLIST entries are essential context when evaluating expected CI outcomes for this test.

