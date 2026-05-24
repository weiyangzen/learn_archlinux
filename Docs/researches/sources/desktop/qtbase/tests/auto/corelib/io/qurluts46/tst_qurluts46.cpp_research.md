# Research: sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/tst_qurluts46.cpp

Source group: `group-015242-5be993f60090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/CMakeLists.txt`
- **Purpose**: Declares and wires the `tst_qurluts46` Qt autotest.
- **Important config/symbols**:
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qurluts46 ...)` registers:
    - Source: `tst_qurluts46.cpp`
    - Test data: `testdata/IdnaTestV2.txt`
- **Dependencies**: Qt internal CMake APIs (`qt_internal_add_test`) and `Qt6BuildInternals` for standalone test builds.
- **Integration role**: Connects this test into QtBase’s corelib/io test suite and ensures the IDNA conformance data file is packaged/located during test execution.
- **Risks**:
  - Uses internal Qt build macros; portability outside Qt’s build system depends on `Qt6BuildInternals`.
  - Test correctness depends on `TESTDATA` path stability.
- **Study notes**:
  - This file is mostly build plumbing; behavioral logic lives entirely in `tst_qurluts46.cpp`.

### `sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/tst_qurluts46.cpp`
- **Purpose**: Data-driven conformance test for UTS #46/IDNA behavior of `QUrl::toAce` and `QUrl::fromAce` using `IdnaTestV2.txt`.
- **Important symbols/configuration**:
  - `class tst_QUrlUts46` with slots:
    - `idnaTestV2_data()` builds test rows from spec data.
    - `idnaTestV2()` executes conversions/assertions.
  - `fatalErrors` (`QSet<QByteArray>`) currently contains only `"A4_2"` (empty ASCII label) as fatal for expected-failure logic.
  - `postProcessField()`:
    - Converts `\uXXXX` escapes.
    - Distinguishes `""` (empty string) from empty field (null), matching testdata semantics.
  - `isToAsciiOk` lambda interprets bracketed error lists like `[B1, ...]` and deems row acceptable unless a fatal code appears.
  - `TEST_TRAILING_EMPTY_ROOT` macro sets `QEXPECT_FAIL` for domains ending with `.` (known Qt gap).
- **Dependencies**:
  - QtCore: `QUrl`, `QFile`, `QString`, `QByteArray`, `QSet`.
  - Qt Test framework: `QTest`, `QFETCH`, `QTest::addRow`, `QTEST_APPLESS_MAIN`.
  - STL: `std::all_of`.
  - Implicit use of `QRegularExpression` (not directly included in this file).
- **Integration role**:
  - Regression/safety net for internationalized domain handling in Qt URL code.
  - Validates both non-transitional and transitional ACE processing:
    - `QUrl::toAce(source)`
    - `QUrl::toAce(source, QUrl::AceTransitionalProcessing)`
    - Round-trip normalization via `QUrl::fromAce(..., QUrl::IgnoreIDNWhitelist)`.
- **Risks / edge cases**:
  - Known expected failure: trailing empty root label (`example.`) not yet rejected.
  - Parser assumes exactly 7 semicolon-separated fields (`Q_ASSERT(fields.size() == 7)`); malformed data could break test assumptions.
  - Include hygiene risk: `QRegularExpression` is used without explicit include (may rely on transitive includes).
  - `fatalErrors` is intentionally minimal; changes in UTS error handling policy may require updates.
- **Study notes**:
  - Field fallback logic is important: null fields inherit from earlier computed values (`source`, `toUnicode`, `toAsciiN`).
  - Success criteria differ between strict match and “empty-or-match” depending on expected validity flags.
  - Comments reference UTR #46 rev.31 / Unicode 15.1, useful anchor when checking future spec drift.

