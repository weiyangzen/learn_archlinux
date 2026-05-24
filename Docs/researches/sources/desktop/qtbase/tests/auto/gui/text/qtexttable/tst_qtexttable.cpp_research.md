# Research: sources/desktop/qtbase/tests/auto/gui/text/qtexttable/tst_qtexttable.cpp

Source group: `group-016308-13cce25f9f4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtexttable/.gitignore`
- **Purpose**: Ignores the local test executable `tst_qtexttable` produced by in-tree or standalone builds.
- **Important config**: Single ignore entry, no patterns/globs.
- **Dependencies**: Coupled to target name defined in CMake (`tst_qtexttable`).
- **Integration role**: Keeps generated test binaries out of source control for this test directory.
- **Risks**: If target name changes, stale binary may stop being ignored.
- **Study notes**: Conventional Qt test folder hygiene; nothing behavioral.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtexttable/CMakeLists.txt`
- **Purpose**: Defines build logic for the `tst_qtexttable` auto-test.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qtexttable ...)`.
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`; conditionally `Qt::Widgets` via `qt_internal_extend_target(... CONDITION TARGET Qt::Widgets)`.
- **Dependencies**: Qt build internals, Qt GUI module, private GUI APIs, optional Widgets module.
- **Integration role**: Registers this source as part of Qt’s auto-test suite and adapts to both monorepo and standalone test builds.
- **Risks**:
  - Uses private API (`Qt::GuiPrivate`), so test may need updates with internal refactors.
  - Widget-specific tests are compile-time gated; coverage depends on build features.
- **Study notes**: Minimal CMake; most behavior gates are delegated to compile-time macros inside the test source.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtexttable/tst_qtexttable.cpp`
- **Purpose**: Comprehensive regression and behavior test suite for `QTextTable` editing/layout semantics in `QTextDocument`.
- **Important symbols/configuration**:
  - Fixture class: `tst_QTextTable` with `init()/cleanup()` creating/resetting `QTextDocument` + `QTextCursor`.
  - Helpers: `create2x2Table()`, `create4x4Table()`, `createTable(rows, cols)`.
  - Test taxonomy:
    - Core structure/cursor tests: `cursorPositioning`, `variousTableModifications`, `tableShrinking`, `multiBlockCells`.
    - Span/merge/split behavior: `spans`, `mergeCells`, `mergeAndInsert`, `splitCells`, `rowAt`, `rowAtWithSpans`.
    - Row/column mutation correctness: `insertRows`, `removeRows1..5`, `removeColumns1..5`, `removeColumnsInTableWithMergedRows`.
    - Lifetime/removal: `removeTableByRemoveRows`, `removeTableByRemoveColumns`.
    - Undo/internal manager behavior: `tableManager_undo`, `tableManager_removeCell`.
    - Formatting: `setCellFormat`, `blocksForTableShouldHaveEmptyFormat`.
    - HTML/CSS parsing & border mapping: `checkBorderAttributes[_data]`, `checkTableBorderAttributes[_data]` (guarded by `QT_NO_TEXTHTMLPARSER`).
    - Bug regressions by ID: `QTBUG11282`, `QTBUG22011`, `QTBUG31330`, `QTBUG138678`.
  - Conditional compilation:
    - `QT_NO_WIDGETS` gates UI/layout tests requiring `QTextEdit` and exposed windows.
    - `QT_NO_PRINTER` + `QT_BUILD_INTERNAL` gates print/render regression test with custom `QPagedPaintDevice`.
- **Dependencies**:
  - Public Qt APIs: `QTest`, `QTextDocument`, `QTextCursor`, `QTextTable`, `QTextEdit`, painting/printing classes.
  - Private headers: `qtextdocumentlayout_p.h`, `qpagedpaintdevice_p.h`.
  - Build-time feature macros heavily influence active coverage.
- **Integration role**: Guards core rich-text table behavior used by Qt GUI text engine; catches regressions in edit operations, layout calculations, HTML import, and print rendering.
- **Risks / fragility points**:
  - Many assertions depend on exact block positions/plain-text lengths; sensitive to internal representation changes.
  - Several tests are “don’t crash” style and validate weakly (`QVERIFY(true)` or no deep invariants).
  - GUI exposure waits (`qWaitForWindowExposed`) can be environment-sensitive in CI/headless setups.
  - Feature-gated sections reduce effective coverage in minimal builds.
- **Study notes**:
  - `setCellFormat` verifies span/object-index fields are not blindly accepted from `QTextCharFormat` for structural span state.
  - Border tests explicitly map CSS properties to `QTextFormat` table-cell/table-frame properties.
  - `QTBUG31330_renderBackground` checks per-page background painting behavior for long cell content across pagination.

