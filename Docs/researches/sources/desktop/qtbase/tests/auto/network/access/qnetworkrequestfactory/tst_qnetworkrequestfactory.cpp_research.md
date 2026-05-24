# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkrequestfactory/tst_qnetworkrequestfactory.cpp

Source group: `group-016351-5954f9ebecf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkrequestfactory/CMakeLists.txt`

**Purpose**
- Defines the `tst_qnetworkrequestfactory` auto test target for Qt Network’s `QNetworkRequestFactory`.

**Important symbols/configuration**
- Conditional standalone bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qnetworkrequestfactory ...)`
  - Source: `tst_qnetworkrequestfactory.cpp`
  - Linked libs: `Qt::Core`, `Qt::Test`, `Qt::Network`

**Dependencies**
- Build-time: CMake, Qt6 build internals for standalone mode.
- Link-time: Qt Core/Test/Network modules.

**Integration role**
- Hooks this test into Qt’s internal test infrastructure while still allowing standalone test builds.

**Risks**
- If standalone/non-standalone flags are mis-set, configuration can fail or use wrong build path.
- Tight coupling to Qt internal CMake macros (`qt_internal_add_test`) limits portability outside Qt build ecosystem.

**Study notes**
- This file is minimal; behavior coverage is entirely in the `.cpp` test body.
- Good entry point to understand which module under test (`QNetworkRequestFactory`) and test linkage scope.

---

### FILE: `sources/desktop/qtbase/tests/auto/network/access/qnetworkrequestfactory/tst_qnetworkrequestfactory.cpp`

**Purpose**
- Comprehensive unit/regression test suite for `QNetworkRequestFactory` behavior when generating `QNetworkRequest` objects.

**Important symbols/configuration**
- Test class: `tst_QNetworkRequestFactory : QObject`, `Q_OBJECT`, QtTest slot-based cases.
- Data-driven test:
  - `urlAndPath_data()` + `urlAndPath()` validate base URL + request path combination rules.
- Covered API areas:
  - URL/path joining and encoding preservation (`%21` vs `!`, double slash behavior).
  - Query composition precedence (`createRequest(...)`, factory-level query params, path-embedded query).
  - SSL config propagation (`setSslConfiguration`, guarded by `#ifndef QT_NO_SSL`).
  - Common headers via `QHttpHeaders`.
  - Bearer token behavior and `Authorization` precedence.
  - Copy/move operators and implicit sharing detachment checks.
  - Transfer timeout (`std::chrono` durations).
  - User info (`userName`, `password`) and debug redaction checks.
  - Request priority propagation.
  - Request attributes set/get/clear semantics with defaults.
- Security/privacy assertions:
  - Debug output must redact secret fields (`bearerToken`, `password`).
- Entry point: `QTEST_MAIN(tst_QNetworkRequestFactory)`.

**Dependencies**
- QtTest (`QTest`, `QCOMPARE`, `QVERIFY`, message expectations).
- QtNetwork (`QNetworkRequestFactory`, `QNetworkRequest`, `QHttpHeaders`, SSL classes).
- QtCore (`QUrl`, `QUrlQuery`, `QRegularExpression`, string literals, chrono literals).

**Integration role**
- Acts as behavior contract and regression guard for `QNetworkRequestFactory`, including bug-specific expectations (e.g., `QTBUG-138878` encoded `!` handling).
- Verifies precedence and merging rules likely relied on by higher-level network client code.

**Risks**
- Some expectations are explicitly “current behavior” (double `//` retention), indicating potential future semantics changes.
- Query ordering assumptions are encoded in exact URL string checks; implementation changes in merge order could break tests.
- SSL test coverage is skipped when `QT_NO_SSL`, reducing matrix coverage in no-SSL builds.
- Warning-message checks use regex `"The provided path*"`; brittle if warning text changes.

**Study notes**
- This file is a strong spec surrogate for `QNetworkRequestFactory` precedence rules:
  - Bearer token overrides manual `Authorization` header.
  - Per-request query/path inputs combine with factory-level defaults rather than replacing all state.
  - Secret values are intentionally hidden in debug stream output.
- Useful for anyone implementing wrappers around `QNetworkRequestFactory`: mirror these precedence and redaction expectations.

