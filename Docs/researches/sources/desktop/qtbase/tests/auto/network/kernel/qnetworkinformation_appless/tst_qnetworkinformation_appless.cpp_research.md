# Research: sources/desktop/qtbase/tests/auto/network/kernel/qnetworkinformation_appless/tst_qnetworkinformation_appless.cpp

Source group: `group-016362-8f376851b06d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/kernel/qnetworkinformation_appless/CMakeLists.txt`

**Purpose**
- Defines the `tst_qnetworkinformation_appless` auto test target for Qt Network.
- Supports both in-tree Qt builds and standalone test builds.

**Important symbols / configuration**
- Guarded standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qnetworkinformation_appless ...)`
  - Source: `tst_qnetworkinformation_appless.cpp`
  - Link dependency: `Qt::Network`

**Dependencies**
- CMake 3.16+ (for standalone path).
- Qt internal build macros (`qt_internal_add_test`).
- `Qt::Network` module.

**Integration role**
- Registers this test into Qt’s auto-test infrastructure under `network/kernel`.
- Minimal target definition: one source file, one Qt module dependency.

**Risks**
- Uses internal Qt test macro; external consumers cannot reuse this verbatim without Qt internals.
- Standalone path depends on `Qt6BuildInternals` package presence.

**Study notes**
- This file is intentionally thin; behavior is mostly in the C++ test and Qt test framework macros.


### `sources/desktop/qtbase/tests/auto/network/kernel/qnetworkinformation_appless/tst_qnetworkinformation_appless.cpp`

**Purpose**
- Verifies `QNetworkInformation` can be initialized, torn down with `QCoreApplication` lifetime, and reinitialized in a new app instance (appless lifecycle edge case).

**Important symbols / configuration**
- Test class: `tst_QNetworkInformation_appless` with slot `reinit()`.
- Main macro: `QTEST_APPLESS_MAIN(...)`.
- Key API checks:
  - `QNetworkInformation::availableBackends()`
  - `QNetworkInformation::loadDefaultBackend()`
  - `QNetworkInformation::instance()`
- Windows guard:
  - Under `QT_CONFIG(cpp_winrt)`, skips on a specific Windows 11 24H2 version range due to crash (`QTBUG-135599`).

**Dependencies**
- Qt Core: `QCoreApplication`, `QOperatingSystemVersion`.
- Qt Network: `QNetworkInformation`.
- Qt Test: `QTest`, `QVERIFY`, `QSKIP`, app-less test entry macro.

**Integration role**
- Acts as a regression/lifecycle test for singleton-style network info backend handling across app destruction/recreation.
- Ensures no stale global instance remains after first `QCoreApplication` scope ends (`QVERIFY(!QNetworkInformation::instance())`).

**Risks**
- Platform/version-conditional skip can hide regressions on affected Windows versions.
- Test requires at least one network backend at runtime; otherwise skipped (`No backends available!`), reducing coverage in constrained environments.
- Relies on process-global singleton behavior, which can be sensitive to backend/plugin side effects.

**Study notes**
- Core assertion sequence:
  1. Create app, load backend, ensure instance exists.
  2. Destroy app scope, ensure instance is null.
  3. Recreate app, load backend again, ensure instance exists again.
- This specifically targets cleanup/reinit correctness rather than network state semantics.

