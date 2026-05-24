# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextcursor/tst_qtextcursor.cpp

Source group: `group-016290-2c41eccd5d4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/text/qtextcursor/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qtextcursor` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qtextcursor`.
- **Dependencies**: None at code level; tied to local build artifact naming.
- **Integration role**: Keeps repository clean when building/running this autotest in-tree.
- **Risks**: If executable naming changes (platform/config suffixes), extra artifacts may remain unignored.
- **Study notes**: Confirms this folder is intended to produce one primary test binary.

## `sources/desktop/qtbase/tests/auto/gui/text/qtextcursor/CMakeLists.txt`

- **Purpose**: Defines build logic for the `tst_qtextcursor` Qt autotest.
- **Important symbols/configuration**:
  - Standalone test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target creation:
    - `qt_internal_add_test(tst_qtextcursor ...)`
    - Source: `tst_qtextcursor.cpp`
    - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
- **Dependencies**: Qt test infrastructure + private Qt modules (`CorePrivate`, `GuiPrivate`) indicating internal-behavior coverage.
- **Integration role**: Registers this test with Qt’s internal test build system and enables both in-repo and standalone test builds.
- **Risks**: Private module linkage can break with internal refactors; this is expected for low-level behavioral tests.
- **Study notes**: Presence of private libs aligns with the test’s use of private headers/APIs in the source.

## `sources/desktop/qtbase/tests/auto/gui/text/qtextcursor/tst_qtextcursor.cpp`

- **Purpose**: Comprehensive regression/behavior test suite for `QTextCursor` operations across plain text, blocks, tables, frames, selection semantics, undo/redo, HTML/Markdown insertion, and grapheme deletion behavior.
- **Important symbols/configuration**:
  - Test class: `tst_QTextCursor : public QObject` with many `private slots` test cases.
  - Fixture lifecycle:
    - `init()` allocates `QTextDocument` and cursor.
    - `cleanup()` detaches cursor then deletes doc.
  - Logging category: `Q_LOGGING_CATEGORY(lcTests, "qt.gui.tests")` for debug output in selected tests.
  - Helper:
    - `blockCount()` iterates blocks for structure assertions.
  - Conditional compilation gates:
    - `#ifndef QT_NO_TEXTHTMLPARSER` for HTML-related navigation/insertion tests.
    - `#if QT_CONFIG(textmarkdownreader)` and `QT_CONFIG(textmarkdownwriter)` for Markdown behavior.
    - `#if !defined(QT_NO_EMOJISEGMENTER)` for emoji grapheme-cluster deletion cases.
  - Private API usage:
    - Includes `<private/qtextcursor_p.h>`.
    - `anchorInitialized2()` uses `QTextCursorPrivate::fromPosition(...)`.
- **Dependencies**:
  - Qt Test (`QTest`, `QCOMPARE`, `QVERIFY`, data-driven `*_data` patterns).
  - Qt GUI text stack: `QTextDocument`, `QTextCursor`, `QTextTable`, `QTextFrame`, `QTextDocumentFragment`, layout classes.
  - Font APIs (`QFontDatabase`, `QFontInfo`) for environment-sensitive markdown assertions.
- **Integration role**:
  - Acts as regression protection for cursor/document invariants:
    - Cursor position/anchor updates under edits and concurrent cursors.
    - Table-cell navigation/selection rules.
    - Block/char format propagation and object-index safety.
    - Undo/redo cursor restoration (`doc->undo(&cursor)` / `redo(&cursor)`).
    - Unicode deletion correctness for emoji vs non-emoji combining scripts.
- **Risks**:
  - **Brittleness by exact positions**: many tests assert absolute indices; internal text model/layout changes may require mass updates.
  - **Feature-flag variance**: behavior coverage depends on build-time options (`textmarkdown*`, HTML parser, emoji segmenter).
  - **Environment sensitivity**: markdown tests skip when system general font is fixed-pitch (explicit `QSKIP` path).
  - **Private API coupling**: tests may need updates on private structure changes even when public behavior is unchanged.
- **Study notes**:
  - High-value clusters for understanding cursor semantics:
    - `navigation*` suite for movement edge cases.
    - `selectionsInTable()` and `mergeCellShouldUpdateSelection()` for table-aware anchor/position evolution.
    - `update()` data-driven cases for cursor adjustment under external edits.
    - `adjustCursorsOnInsert()` for `setKeepPositionOnInsert` semantics.
    - `deletePreviousGraphemeCluster*` for Unicode/backspace policy split (emoji cluster vs script combining marks).
  - Good reference for expected Qt text-editing invariants when implementing editor-like features or diagnosing regressions.

