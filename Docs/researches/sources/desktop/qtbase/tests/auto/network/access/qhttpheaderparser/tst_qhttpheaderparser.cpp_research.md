# Research: sources/desktop/qtbase/tests/auto/network/access/qhttpheaderparser/tst_qhttpheaderparser.cpp

Source group: `group-016333-f7fe15962790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/access/qhttpheaderparser/CMakeLists.txt`
- **Purpose:** Defines and conditionally enables the `tst_qhttpheaderparser` auto-test target for Qt Network private HTTP header parsing.
- **Important symbols/config:**
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)` sets up standalone test mode outside a full Qt build.
  - `if(NOT QT_FEATURE_private_tests) return()` hard-gates this test behind private-test enablement.
  - `qt_internal_add_test(tst_qhttpheaderparser ... LIBRARIES Qt::NetworkPrivate)` registers the test and links private network internals.
- **Dependencies:** CMake `>=3.16` (standalone path), `Qt6BuildInternals` with `STANDALONE_TEST`, and `Qt::NetworkPrivate`.
- **Integration role:** Build-system entry point connecting this test source into Qt’s `tests/auto/network/access` suite while respecting private API build policy.
- **Risks:** Test silently excluded when `QT_FEATURE_private_tests` is off; coupling to `Qt::NetworkPrivate` means churn in private internals can break build/tests frequently.
- **Study notes:** This file confirms the test is explicitly for private internals, not public API conformance.

### FILE: `sources/desktop/qtbase/tests/auto/network/access/qhttpheaderparser/tst_qhttpheaderparser.cpp`
- **Purpose:** Verifies `QHttpHeaderParser` default state and behavior of adjustable header-size/count limits during `parseHeaders()`.
- **Important symbols/config:**
  - Test class `tst_QHttpHeaderParser` with slots: `constructor`, `limitsSetters`, `adjustableLimits_data`, `adjustableLimits`.
  - Uses private parser API from `<QtNetwork/private/qhttpheaderparser_p.h>`.
  - Validates defaults against `HeaderConstants::{MAX_HEADER_FIELDS, MAX_HEADER_FIELD_SIZE, MAX_TOTAL_HEADER_SIZE}`.
  - Data-driven cases use `qsizetype(-1)` as sentinel meaning “do not set this limit”.
- **Dependencies:** `QtTest` (`QTEST_MAIN`, `QCOMPARE`, `QFETCH`, data tables), `QObject`, Qt Network private header parser implementation.
- **Integration role:** Focused unit test for parser limit configuration; complements broader HTTP parsing tests (explicitly deferred to `tst_QHttpNetworkReply` per comment).
- **Risks/gaps:**
  - Coverage is narrow: mostly default values + pass/fail limit boundaries.
  - Asserts only boolean `parseHeaders()` result; no checks for parser state/error details after failures.
  - No scenarios for incremental input, malformed syntax variants, duplicate headers, or protocol-version/status-line evolution.
- **Study notes:**
  - Boundary intent is explicit: `cookieHeader` length is compile-time checked (`51`) and tested against limit `50`.
  - Constructor expectation `statusCode == 100` indicates parser initializes to a nonzero provisional default, which may matter for callers assuming “unset” semantics.

