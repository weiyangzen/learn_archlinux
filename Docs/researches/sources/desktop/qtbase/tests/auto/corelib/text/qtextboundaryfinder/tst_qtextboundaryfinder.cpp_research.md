# Research: sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/tst_qtextboundaryfinder.cpp

Source group: `group-015998-0482987108ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/.gitignore`
- **Purpose:** Keeps local build artifact `tst_qtextboundaryfinder` out of version control.
- **Important symbols/config:** Single ignore entry for the test executable name.
- **Dependencies:** Assumes test binary is generated in or under this test directory with that exact basename.
- **Integration role:** Prevents noisy diffs during local/CI test builds.
- **Risks:** If binary output name changes (suffix/prefix/platform variant), ignore rule may miss artifacts.
- **Study notes:** Minimal file; mainly confirms expected test target name.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/CMakeLists.txt`
- **Purpose:** Defines how `tst_qtextboundaryfinder` is configured and built in both in-tree and standalone test modes.
- **Important symbols/configuration:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `cmake_minimum_required(3.16)` and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test data collection: `file(GLOB_RECURSE test_data RELATIVE ... data/*)`.
  - Test target: `qt_internal_add_test(tst_qtextboundaryfinder SOURCES tst_qtextboundaryfinder.cpp TESTDATA ${test_data})`.
- **Dependencies:** Qt internal CMake API (`qt_internal_add_test`), `Qt6BuildInternals`, and test data files under `data/`.
- **Integration role:** Connects source + Unicode conformance data into Qt’s autotest infrastructure.
- **Risks:** Recursive glob can mask missing explicit file tracking; added files may need CMake reconfigure depending on generator behavior.
- **Study notes:** Good entry point for understanding how data-driven Unicode break tests are packaged.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/tst_qtextboundaryfinder.cpp`
- **Purpose:** Comprehensive autotest suite for `QTextBoundaryFinder` behavior across grapheme/word/sentence/line boundaries, including conformance data and regression cases.
- **Important symbols/configuration:**
  - Test class: `tst_QTextBoundaryFinder` with slots for move semantics, boundary-type tests, empty/constructor/assignment behaviors, and soft hyphen handling.
  - Helpers:
    - `generateDataFromFile(...)` (under `QT_BUILD_INTERNAL`) parses Unicode break test files (`÷`=`0xF7`, `×`=`0xD7`) into expected UTF-16 boundary positions.
    - `doTestData(...)` is the core verifier: checks forward/backward traversal and `boundaryReasons()` consistency.
  - Internal-only toggle: external `qt_initcharattributes_default_algorithm_only` with `QScopedValueRollback` to force default algorithm path for internal conformance tests.
  - Custom `QTest::toString` specializations for readable failure output (`BoundaryReasons`, `QList<int>`).
- **Dependencies:** QtTest (`QTest`, `QFETCH`, `QTEST_MAIN`), QtCore (`QString`, `QFile`, `QList`, `QSet`, `QScopedValueRollback`), and `QTextBoundaryFinder`.
- **Integration role:** Acts as regression and conformance gate for text segmentation logic in `qtbase/corelib/text`; validates both API semantics and Unicode-boundary behavior.
- **Risks:**
  - Position expectations are UTF-16 index based; easy to misread around surrogate pairs/emoji.
  - `QT_BUILD_INTERNAL` guard means some Unicode test-file coverage is absent in non-internal builds.
  - Explicit skip for `Extend_ConjunctLinker` documents known deviation (QTBUG-121907) for Indic grapheme segmentation.
  - `Line` tests intentionally prepend boundary at start (`0`), reflecting Qt-specific behavior that differs from some external expectations.
- **Study notes:**
  - Manual datasets encode many edge cases: ZWJ/variation selectors, regional indicators, CR/LF combinations, apostrophes, soft hyphen, and word-joiner (`U+2060`) wrapped text.
  - `doTestData` pattern is reusable for auditing future boundary-reason regressions (`BreakOpportunity`, `MandatoryBreak`, `StartOfItem`, `EndOfItem`, `SoftHyphen`).
  - `moveSemantics`, `emptyText`, and `assignmentOperator` cover API object lifecycle correctness beyond segmentation rules.

