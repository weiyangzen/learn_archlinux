# Research: sources/desktop/qtbase/tests/auto/corelib/time/qdatetimeparser/tst_qdatetimeparser.cpp

Source group: `group-016031-b2ec2054e715`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/time/qdatetimeparser/.gitignore`

- **Purpose:** Ignore the built test binary `tst_qdatetimeparser` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qdatetimeparser`.
- **Dependencies:** Tied to local build artifact naming from Qt test build rules.
- **Integration role:** Keeps repository clean during local/CI builds of this auto test.
- **Risks:** If binary name changes (platform/toolchain suffixes or target rename), ignore rule may become incomplete.
- **Study notes:** Confirms expected test target name matches CMake target in this folder.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/time/qdatetimeparser/CMakeLists.txt`

- **Purpose:** Define and register the Qt auto-test target `tst_qdatetimeparser`.
- **Important symbols/configuration:**
  - Conditional standalone setup when not building inside full Qt tree:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qdatetimeparser LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - `qt_internal_add_test(tst_qdatetimeparser ...)`
  - Source: `tst_qdatetimeparser.cpp`
  - Strict compile defines: `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_FOREACH`, `QT_NO_KEYWORDS`
  - Link dependency: `Qt::CorePrivate`
- **Dependencies:** Qt internal test infrastructure and private Core API (`qdatetimeparser_p.h` usage in test requires `CorePrivate`).
- **Integration role:** Hooks this test into Qt’s corelib/time auto-test suite under both in-tree and standalone test modes.
- **Risks:** Reliance on private APIs and internal test macros can break with Qt internal refactors.
- **Study notes:** The `CorePrivate` link is a strong signal this test validates private parser internals, not only public API behavior.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/time/qdatetimeparser/tst_qdatetimeparser.cpp`

- **Purpose:** Regression and behavior tests for `QDateTimeParser`, especially parsing edge cases (time zone suffixes and short/negative years).
- **Important symbols/configuration:**
  - Includes private header: `<private/qdatetimeparser_p.h>`.
  - `QDTPUnitTestParser` subclass exposes internals for unit testing:
    - forwards `ParsedSection`, `State`, `parseSection`
    - `setText()` mutates parser internal text (`m_text`)
  - Custom comparison and pretty-print support:
    - `operator==` for `ParsedSection`
    - `toString(const ParsedSection&)` for QTest diagnostics
  - Test slots:
    - `reparse()` (QTBUG-114575 regression around timezone/timeSpec parsing)
    - `parseSection_data()` / `parseSection()` (section-level year parsing states)
    - `intermediateYear_data()` / `intermediateYear()` (short year yields `Intermediate` with expected date)
  - Test harness macro: `QTEST_APPLESS_MAIN(tst_QDateTimeParser)`.
- **Dependencies:**
  - Qt Test (`QTest`, data-driven rows via `QTest::newRow`).
  - `QDateTimeParser` private API and state machine (`StateNode`, `Acceptable`, `Intermediate`).
  - Locale/timezone behavior (`QLocale`, `QTimeZone`, `timeZoneAbbreviation`, `displayName`).
- **Integration role:** Acts as a guardrail for parser semantics in Qt Core, including a known bugfix path (`QTBUG-114575`) and ambiguous numeric year parsing behavior.
- **Risks:**
  - Uses private internals (`m_text`, private parser methods), so tests are brittle to internal structure changes.
  - Timezone assertions depend on local/system timezone characteristics; code mitigates this with `expect(...)` logic but complexity remains.
  - Ambiguous input expectations (e.g., `12--15`) encode parser precedence decisions that may be controversial if parsing rules evolve.
- **Study notes:**
  - `reparse()` explicitly validates both system-locale formatting and C-locale formatting paths.
  - `intermediateYear()` intentionally anchors base datetime at `1900-01-01` with comment about `Indian/Cocos` transition to avoid hidden timezone-offset effects.
  - Data tables are the key spec artifact: they document expected state transitions (`Intermediate` vs `Acceptable`) and parsed numeric year handling.

