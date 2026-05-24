# Research: sources/desktop/qtbase/tests/auto/gui/text/qsyntaxhighlighter/tst_qsyntaxhighlighter.cpp

Source group: `group-016288-b4ae9939c3f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/text/qsyntaxhighlighter/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qsyntaxhighlighter` in this test directory.
- **Important symbols/config**: Single ignore entry `tst_qsyntaxhighlighter`.
- **Dependencies**: None (Git metadata behavior only).
- **Integration role**: Keeps local/build artifacts out of version control for this auto-test target.
- **Risks**: If build output name changes, stale binaries may stop being ignored.
- **Study notes**: Confirms expected test binary name used by the build script.

## `sources/desktop/qtbase/tests/auto/gui/text/qsyntaxhighlighter/CMakeLists.txt`
- **Purpose**: Defines and configures the `tst_qsyntaxhighlighter` Qt auto-test target.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qsyntaxhighlighter SOURCES tst_qsyntaxhighlighter.cpp LIBRARIES Qt::Gui)`.
  - Conditional Widgets linkage: `qt_internal_extend_target(... CONDITION TARGET Qt::Widgets LIBRARIES Qt::Widgets)`.
- **Dependencies**:
  - Always: `Qt::Gui`.
  - Optional: `Qt::Widgets` when available.
  - Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_extend_target`).
- **Integration role**: Hooks this test into Qt’s internal test infrastructure and allows widget-specific test coverage when widgets are built.
- **Risks**:
  - Uses Qt internal CMake macros, so portability outside Qt’s build ecosystem is limited.
  - Widget-dependent test path is compiled conditionally; coverage differs by build config.
- **Study notes**: Good example of Qt test setup supporting both in-tree and standalone test builds.

## `sources/desktop/qtbase/tests/auto/gui/text/qsyntaxhighlighter/tst_qsyntaxhighlighter.cpp`
- **Purpose**: Regression and behavior test suite for `QSyntaxHighlighter` interactions with `QTextDocument`, block states, formatting, and rehighlight scheduling.
- **Important symbols/configuration**:
  - `QTestDocumentLayout`: custom `QAbstractTextDocumentLayout` that tracks `documentChanged()` calls (`documentChangedCalled`) to assert layout notifications.
  - `TestHighlighter`: generic test highlighter collecting `highlighted`, `callCount`, `highlightedText`, and applying predefined `FormatRange`s.
  - `CommentTestHighlighter`: highlights full-line comments starting with `;` (task 104409 path).
  - `StateTestHighlighter`: mutates per-block state via `setCurrentBlockState` to verify incremental stop conditions.
  - Test slots cover:
    - Basic formatting application/removal (`basic`, `removeFormatsOnDelete`).
    - Edge edits and empty blocks (`emptyBlocks`, `setCharFormat`, `unindent`, `task108530`).
    - Initialization and append behavior (`highlightOnInit`, `highlightOnInitAndAppend`).
    - Incremental/highlight-range behavior (`stopHighlightingWhenStateDoesNotChange`, `highlightToEndOfDocument*`).
    - Preedit handling (`preservePreeditArea`).
    - Rehighlight scheduling correctness (`avoidUnnecessaryRehighlight`, `avoidUnnecessaryDelayedRehighlight`, `rehighlight`, `rehighlightBlock`).
    - Signal/notification integrity (`noContentsChangedDuringHighlight` with `QSignalSpy`).
    - Widgets parent-document wiring (`textEditParent`, guarded by `#ifndef QT_NO_WIDGETS`).
- **Dependencies**:
  - Qt Test framework (`QTest`, `QTRY_VERIFY`, `QCOMPARE`, `QTEST_MAIN`).
  - Qt GUI text stack (`QTextDocument`, `QTextLayout`, `QSyntaxHighlighter`, `QTextCursor`, block/layout APIs).
  - Event loop timing (`QCoreApplication::processEvents`).
  - Optional `QTextEdit` from Widgets module.
- **Integration role**: Serves as a focused behavioral contract for syntax-highlighting internals, especially around incremental updates and regression-prone async rehighlight paths.
- **Risks**:
  - Some assertions depend on event-loop timing (`QTRY_VERIFY`, `processEvents`), which can be sensitive under slow/loaded CI.
  - `callCount`-based expectations assume stable internal rehighlight granularity; engine refactors could require test updates.
  - Custom layout stub returns minimal geometry; good for logic isolation but not rendering-path coverage.
- **Study notes**:
  - Useful map of expected `QSyntaxHighlighter` semantics: when highlighting should trigger, stop, or be canceled.
  - `preservePreeditArea` is key for IME/preedit correctness and format-offset shifting behavior.
  - `noContentsChangedDuringHighlight` verifies highlighting is format-only and should not mutate document text content semantics.

