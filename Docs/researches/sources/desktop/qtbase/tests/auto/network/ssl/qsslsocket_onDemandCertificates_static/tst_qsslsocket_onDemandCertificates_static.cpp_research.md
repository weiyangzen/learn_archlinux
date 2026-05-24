# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket_onDemandCertificates_static/tst_qsslsocket_onDemandCertificates_static.cpp

Source group: `group-016412-9538fd4ce932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket_onDemandCertificates_static/CMakeLists.txt`

- **Purpose**: Declares the `tst_qsslsocket_onDemandCertificates_static` Qt auto-test target and wires it into Qt’s internal test build system.
- **Important symbols/configuration**:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`: allows building this test outside full Qt build context.
  - `if(NOT QT_FEATURE_private_tests) return()`: hard gate; test is skipped unless private tests are enabled.
  - `qt_internal_add_test(...)`: registers test source and metadata.
  - `LIBRARIES Qt::CorePrivate Qt::NetworkPrivate`: test depends on private Qt APIs.
  - `QT_TEST_SERVER_LIST "squid" "danted"`: declares required proxy test services.
  - `BUNDLE_ANDROID_OPENSSL_LIBS`: ensures OpenSSL libs are bundled on Android test runs.
- **Dependencies**: Qt internal CMake APIs (`qt_internal_add_test`), Qt private modules, and external proxy servers (`squid`, `danted`) in test infrastructure.
- **Integration role**: Build/test harness glue; ties runtime proxy/network fixture requirements to this SSL regression test.
- **Risks**:
  - Private-test gating can silently exclude this test in many build configs.
  - External server dependency may cause flaky/infra-dependent CI behavior.
- **Study notes**:
  - This file defines test availability and environment assumptions more than behavior.
  - `QT_TEST_SERVER_LIST` is the key hint for required network topology during CI.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket_onDemandCertificates_static/tst_qsslsocket_onDemandCertificates_static.cpp`

- **Purpose**: Verifies SSL connection behavior when default SSL configuration is emptied, including operation under various proxy modes; specifically checks that encrypted connection fails without default cert config.
- **Important symbols/configuration**:
  - `tst_QSslSocket_onDemandCertificates_static`: QObject test class.
  - `ProxyTests` enum: bitmask-style proxy/auth mode encoding (`Socks5Proxy`, `HttpProxy`, `AuthBasic`, `AuthNtlm`).
  - `initTestCase_data()`: parameterizes runs with no proxy, SOCKS5, and HTTP proxy variants (NTLM row present but commented out).
  - `initTestCase()`: validates reachability of proxy endpoints/ports or skips when no test network.
  - `init()/cleanup()`: sets global application proxy and restores default proxy after each test; clears host info cache via private API.
  - `newSocket()`: creates `QSslSocket`, connects `proxyAuthenticationRequired`, resets auth-call counter.
  - `proxyAuthenticationRequired(...)`: supplies fixed credentials `qsockstest/password`.
  - `onDemandRootCertLoadingStaticMethods()`: core test; sets empty `QSslConfiguration` as global default, attempts TLS to `www.qt.io:443`, expects `waitForEncrypted(4000)` to fail, then restores original default config.
- **Dependencies**:
  - QtTest (`QTest` data-driven framework), QtNetwork (`QSslSocket`, `QNetworkProxy`, `QAuthenticator`, `QSslConfiguration`).
  - Private header `qhostinfo_p.h` for `qt_qhostinfo_clear_cache()`.
  - Shared network test config via `network-settings.h` / `QtNetworkSettings`.
  - OpenSSL availability guard: most logic is under `#ifndef QT_NO_OPENSSL`.
- **Integration role**: Regression/safety test in Qt Network SSL suite ensuring global SSL config changes affect handshake behavior predictably, including proxy-path setup.
- **Risks**:
  - Internet dependency on `www.qt.io` can introduce external flakiness.
  - Hardcoded 4s timeout may be unstable in slow CI environments.
  - Global state mutation (`setDefaultConfiguration`, `setApplicationProxy`) risks cross-test interference if restoration fails.
  - NTLM path is intentionally untested (commented), leaving auth-mode coverage gap.
- **Study notes**:
  - Test intent is negative-path validation (expect failure), not successful cert loading.
  - `QT_TEST_MAIN` means single-test binary entrypoint; all behavior is driven through QtTest lifecycle hooks.
  - Clearing host cache suggests attempts to minimize DNS/proxy caching side effects between parameterized runs.

