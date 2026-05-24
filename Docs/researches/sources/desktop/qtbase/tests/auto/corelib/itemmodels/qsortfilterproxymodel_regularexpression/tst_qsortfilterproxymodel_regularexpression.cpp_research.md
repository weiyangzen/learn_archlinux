# Research: sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel_regularexpression/tst_qsortfilterproxymodel_regularexpression.cpp

Source group: `group-015263-76041f36b451`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel_regularexpression/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qsortfilterproxymodel_regularexpression` in this test directory.
- **Important symbols/config**: Single ignore entry matching local build artifact name.
- **Dependencies**: Indirectly tied to build system output naming (qmake/cmake test binary naming).
- **Integration role**: Keeps repo clean during local/CI test builds by preventing accidental binary commits.
- **Risks**: If output binary name changes (currently CMake target is `tst_qsfpm_regex`), this ignore may become stale/incomplete.
- **Study notes**: Compare ignored filename vs current CMake target/output conventions to confirm whether both legacy and current names should be covered.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel_regularexpression/CMakeLists.txt`

- **Purpose**: Defines standalone/in-tree build wiring for the `QSortFilterProxyModel` regular-expression behavior test.
- **Important symbols/configuration**:
  - Guard for standalone tests: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Standalone bootstrap: `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qsfpm_regex ...)`.
  - Source file: `tst_qsortfilterproxymodel_regularexpression.cpp`.
  - Extra include path: `../../../other/qabstractitemmodelutils`.
  - Linked private test lib: `Qt::TestPrivate`.
- **Dependencies**: Qt test infrastructure (`qt_internal_add_test`), Qt build internals package, and Qt private test library.
- **Integration role**: Registers this unit test in QtBase’s `corelib/itemmodels` auto-test suite and enables both in-tree and standalone execution.
- **Risks**:
  - Private API dependency (`Qt::TestPrivate`) can be brittle across internal refactors.
  - Relative include path can break with directory layout changes.
- **Study notes**: Verify whether `qabstractitemmodelutils` is actually consumed by this source; if not, include path may be removable technical debt.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/itemmodels/qsortfilterproxymodel_regularexpression/tst_qsortfilterproxymodel_regularexpression.cpp`

- **Purpose**: Regression/behavior tests for interactions between `QSortFilterProxyModel::filterRegularExpression` and `filterCaseSensitivity`, including QTBUG-92260 scenarios.
- **Important symbols/configuration**:
  - Test class: `tst_QSortFilterProxyModelRegularExpression` with 5 slots.
  - Coverage points:
    - `tst_invalid()`: string pattern round-trip into `QRegularExpression`.
    - `tst_caseSensitivity()`: row filtering behavior toggling `CaseInsensitive`/`CaseSensitive`.
    - `tst_keepCaseSensitivity_QTBUG_92260()`: setting regex via string preserves effective case-sensitivity while resetting unrelated options.
    - `tst_keepPatternOptions_QTBUG_92260()`: changing case sensitivity preserves other pattern options (e.g., `MultilineOption`).
    - `tst_regexCaseSensitivityNotification()`: signal emission correctness when `setFilterRegularExpression` implicitly changes case sensitivity.
  - Signal verification: `QSignalSpy` on `filterCaseSensitivityChanged`.
  - Harness: `QTEST_MAIN(...)` and MOC include.
- **Dependencies**: `QTest`, `QSignalSpy`, `QStringListModel`, `QSortFilterProxyModel`, `QRegularExpression`, Qt meta-object system.
- **Integration role**: Protects API contract and regression boundaries for model filtering semantics and emitted notifications in Qt Core item model stack.
- **Risks**:
  - Tests are narrowly scoped to case and option interactions; they do not cover broader regex behaviors (invalid regex syntax, locale edge cases, large models, dynamic model updates).
  - Assertions depend on current coupling between `CaseInsensitiveOption` and `filterCaseSensitivity`; behavior changes could require synchronized API/test updates.
- **Study notes**:
  - Key invariant from QTBUG-92260: case-sensitivity changes should not erase unrelated regex options, and string-based regex updates should preserve case intent.
  - Signal semantics are explicitly part of expected behavior, not just filtering result correctness.

