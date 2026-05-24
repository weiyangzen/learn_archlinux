# Research: sources/desktop/qtbase/tests/auto/network/kernel/qnetworkproxyfactory/tst_qnetworkproxyfactory.cpp

Source group: `group-016365-322069268897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/kernel/qnetworkproxyfactory/CMakeLists.txt`

- **Purpose**: Defines the `tst_qnetworkproxyfactory` auto-test target for Qt Network proxy factory behavior.
- **Key configuration**:
  - Conditional standalone bootstrap:
    - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), sets `cmake_minimum_required(3.16)`, creates project, and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Test registration via `qt_internal_add_test(...)`.
  - Source file: `tst_qnetworkproxyfactory.cpp`.
  - Linked library: `Qt::NetworkPrivate` (test relies on private network internals).
- **Dependencies**: CMake + Qt internal build macros, Qt6 build internals package for standalone mode, Network private module.
- **Integration role**: Hooks this test into QtBase’s auto-test suite and enables both in-tree and standalone execution paths.
- **Risks/notes**:
  - Dependence on `Qt::NetworkPrivate` increases coupling to internal API behavior.
  - Build behavior differs by context (standalone vs in-tree), so CI matrix coverage matters.

## FILE: `sources/desktop/qtbase/tests/auto/network/kernel/qnetworkproxyfactory/tst_qnetworkproxyfactory.cpp`

- **Purpose**: Validates `QNetworkProxyFactory` behavior across query types, localhost bypass rules, environment-based generic proxy parsing, and thread-call regression coverage.
- **Important symbols**:
  - `tst_QNetworkProxyFactory`: main QObject test class.
  - `QDebugProxyFactory` (subclass of `QNetworkProxyFactory`):
    - Overrides `queryProxy()` to call `systemProxyForQuery(query)`.
    - Captures returned proxies and increments static `requestCounter`.
  - Test slots:
    - `systemProxyForQuery_data()` / `systemProxyForQuery()`: data-driven proxy query tests.
    - `systemProxyForQuery_local()`: localhost/loopback bypass and app-proxy behavior.
    - `genericSystemProxy_data()` / `genericSystemProxy()`: env var parsing path (`http_proxy`) where generic backend is used.
    - `systemProxyForQueryCalledFromThread()`: regression test for threaded call stability (`QTBUG-18799`).
  - `QSPFQThread`: helper thread invoking `systemProxyForQuery`.
- **Key configuration/logic**:
  - Constructor sets application proxy factory globally (`setApplicationProxyFactory(factory)`).
  - Data rows cover URL requests (`http/https/ftp`, intranet-like names), socket/server/UDP query types, protocol tags, and interface-local addresses.
  - Capability assertions verify proxies satisfy required flags (tunneling/listening/UDP tunneling) when specified.
  - Generic proxy tests are compiled to run only on platforms using env-based fallback (non-Windows/macOS/Android/non-libproxy).
- **Dependencies**:
  - Qt Test (`QTest`, `QTestEventLoop`), Qt Network (`QNetworkProxyFactory`, `QNetworkProxyQuery`, `QNetworkInterface`, etc.), Qt Core threading/timing/env (`QThread`, `QElapsedTimer`, `qputenv`).
  - Platform macros (`Q_OS_WIN`, `Q_OS_MACOS`, `Q_OS_ANDROID`, `QT_CONFIG(libproxy)`).
- **Integration role**:
  - Acts as cross-platform behavioral guard for proxy resolution paths (system backend, generic env backend, thread usage).
  - Protects regressions in both API contract and platform-specific proxy semantics.
- **Risks**:
  - Heavy platform/environment sensitivity; results can differ with host proxy settings.
  - Uses global mutable state (`setApplicationProxyFactory`, `setApplicationProxy`, env vars), which can cause inter-test interference if isolation breaks.
  - Thread regression test includes known skip for Windows 7 SP1 hang (`QTQAINFRA-1200`), signaling historical flakiness.
- **Study notes**:
  - Distinguish `proxyForQuery()` (app/global proxy resolution path) vs `systemProxyForQuery()` (system backend query).
  - Localhost assertions intentionally allow both empty list and explicit `NoProxy`, reflecting backend variation.
  - Generic env-proxy test scope is intentionally narrow (`http_proxy` parsing and proxy type/host/port extraction).

