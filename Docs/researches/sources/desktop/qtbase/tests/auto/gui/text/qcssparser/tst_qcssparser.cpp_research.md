# Research: sources/desktop/qtbase/tests/auto/gui/text/qcssparser/tst_qcssparser.cpp

Source group: `group-016271-619a064cac4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/text/qcssparser/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qcssparser` in this test directory.
- **Important symbols/config**: Single ignore rule: `tst_qcssparser`.
- **Dependencies**: None at code level; tied to local build artifact naming.
- **Integration role**: Keeps repo clean when building/running this auto test locally.
- **Risks**: If executable naming changes (platform/toolchain suffixes, out-of-tree conventions), ignore may be incomplete.
- **Study notes**: Confirms this directory is focused on a single test target.

### `sources/desktop/qtbase/tests/auto/gui/text/qcssparser/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qcssparser` Qt autotest target.
- **Important symbols/configuration**:
  - Standalone test guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test data discovery: `file(GLOB_RECURSE test_data ... testdata/*)`.
  - Test target: `qt_internal_add_test(tst_qcssparser ...)`.
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Xml`.
- **Dependencies**:
  - Qt test infrastructure (`Qt6BuildInternals`, `qt_internal_add_test`).
  - Private API usage via `Qt::GuiPrivate` (intentional for internal parser tests).
- **Integration role**: Registers the parser test in Qt’s CI/autotest system and packages scanner fixtures as `TESTDATA`.
- **Risks**:
  - `GLOB_RECURSE` can hide missing explicit file tracking in CMake reconfigure workflows.
  - Reliance on private module means API churn can break tests across refactors.
- **Study notes**: Good entry point for understanding how Qt internal tests consume fixture directories and private headers.

### `sources/desktop/qtbase/tests/auto/gui/text/qcssparser/tst_qcssparser.cpp`
- **Purpose**: Comprehensive regression/behavior test suite for Qt’s internal CSS parser (`QCss::Parser`, `Scanner`, `StyleSelector`, `ValueExtractor`).
- **Important symbols/configuration**:
  - Test class: `tst_QCssParser` with extensive `*_data()` table-driven cases.
  - Helper coverage:
    - Token introspection: `tokenName()`, `debug(...)`.
    - DOM-backed selector adapter: `DomStyleSelector : QCss::StyleSelector`.
  - Broad feature coverage:
    - Lexing/parsing primitives (`scanner`, `term`, `expr`, `import`, `media`, `ruleset`, `selector`, `prio`, `escapes`).
    - At-rules and error recovery (`animation`, `page`, `malformedDeclarations`, `invalidAtKeywords`).
    - Selector semantics/specificity (`styleSelector`, `specificity`, `specificitySort`, `rulesForNode`, `pseudoElement`).
    - Value extraction and shorthands (`margin`, `background`, `gradient`, `font`, `border`, `border-image`, `border-color`, text-decoration, white-space, stroke join/cap).
  - Known expected failures:
    - `QEXPECT_FAIL(... "QTBUG-131842" ...)` for unquoted URL query parsing paths.
- **Dependencies**:
  - Qt Test (`QTest`), Qt XML (`QDomDocument`), Qt GUI types (`QColor`, `QBrush`, `QFontMetrics`), internal CSS parser header `private/qcssparser_p.h`.
  - Runtime environment affects some tests (font availability, platform path logic, app palette).
- **Integration role**:
  - Guards parser correctness and compatibility for Qt stylesheet behavior.
  - Exercises both parse-tree correctness and downstream extraction APIs consumed by widget/style subsystems.
- **Risks**:
  - Uses private APIs and internal structs (`decl.d->...`), making tests sensitive to internal representation changes.
  - Environment-sensitive assertions:
    - Font test may skip (`Times New Roman` missing).
    - Metrics-based `em/ex` values depend on font metrics.
    - Palette-based expected colors depend on current app palette.
  - Intentional expected failures can mask regressions if bug status changes and expectation is not updated.
  - Manual memory in `DomStyleSelector` (`new QDomElement` in node duplication) relies on correct `freeNode` paths.
- **Study notes**:
  - Best map of supported Qt stylesheet grammar and edge-case behavior in one file.
  - `*_data()` sections define canonical accepted/rejected syntax; useful for parser migration or bug triage.
  - Pay special attention to repeated “second evaluation should give same results” checks: these target extractor idempotency/regression stability.

