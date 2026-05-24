# Research: sources/desktop/qtbase/tests/auto/corelib/text/qstringlist/tst_qstringlist.cpp

Source group: `group-015994-befcb1f6217a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/text/qstringlist/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qstringlist` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qstringlist`.
- **Dependencies:** Relies on local build output naming matching Qt test target name.
- **Integration role:** Keeps repository clean when running/building this specific auto test.
- **Risks:** If binary naming changes (platform/toolchain suffixes), artifacts may stop being ignored.
- **Study notes:** Confirms conventional Qt test target-to-binary naming is used here.

### `sources/desktop/qtbase/tests/auto/corelib/text/qstringlist/CMakeLists.txt`
- **Purpose:** Defines build setup for the `tst_qstringlist` auto test.
- **Important symbols/configuration:**
  - Standalone-test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target:
    - `qt_internal_add_test(tst_qstringlist SOURCES tst_qstringlist.cpp)`
- **Dependencies:** CMake (min 3.16 in standalone path), Qt6 build internals, Qt internal test macros.
- **Integration role:** Registers this test with Qt’s test infrastructure for in-tree and standalone execution.
- **Risks:** Uses Qt internal CMake APIs (`qt_internal_add_test`), so portability outside Qt build ecosystem is limited.
- **Study notes:** The dual-path setup is a common Qt pattern: in-tree build vs standalone test project bootstrapping.

### `sources/desktop/qtbase/tests/auto/corelib/text/qstringlist/tst_qstringlist.cpp`
- **Purpose:** Comprehensive unit test suite for `QStringList` behavior across constructors, search/filter APIs, sorting, replacement, duplicates, containment, joining, streaming, and initialization.
- **Important symbols/configuration:**
  - Test class: `tst_QStringList : QObject` with `Q_OBJECT`.
  - Entry macro: `QTEST_APPLESS_MAIN(tst_QStringList)`.
  - Data-driven tests via `QTest::addColumn`, `QTest::newRow`, `QFETCH` in:
    - `indexOf_*`, `lastIndexOf_*`, `contains_*`, `removeDuplicates_*`, `join_*`, `joinChar_*`.
  - Locale-sensitive sort test uses:
    - `setlocale(LC_ALL, "C.UTF-8")`
    - `QScopeGuard` to restore locale.
  - String API coverage includes `QString`, `QStringView`, `QLatin1String/View`, `QRegularExpression`, `QStringMatcher`, `QLatin1StringMatcher`.
- **Dependencies:**
  - Qt test/runtime: `QTest`, `QStringList`, `QRegularExpression`, `QStringMatcher`, `QScopeGuard`, Qt string literal helpers (`Qt::StringLiterals`).
  - C/C++ stdlib: `setlocale` (`locale.h`), `std::equal` (`<algorithm>`).
- **Integration role:** Validates corelib text container behavior and overload consistency; acts as regression protection for API semantics and implicit-sharing/detach behavior.
- **Risks / edge observations:**
  - `sort()` case-insensitive block appears to sort `list3` but validates `list4` ordering; this may reduce effective verification of actual sort result.
  - Locale mutation (`setlocale`) is process-global; guarded restore helps, but failures/skips can still make behavior environment-dependent.
  - Duplicate row names in `contains_data` (`"arthur"` repeated) and `join_data` repeated `"data4"` content are harmless but reduce clarity.
- **Study notes:**
  - Strong emphasis on overload parity (same expected result across string/view/latin1/regex variants).
  - Explicit tests for regex metacharacter escaping in `indexOf/lastIndexOf`.
  - Detach semantics are intentionally checked (`isDetached`, `isSharedWith`) in mutating operations.
  - `joinEmptiness` asserts both `isEmpty()` and `isNull()` for empty-list join with empty separator, documenting subtle API contract expectations.

