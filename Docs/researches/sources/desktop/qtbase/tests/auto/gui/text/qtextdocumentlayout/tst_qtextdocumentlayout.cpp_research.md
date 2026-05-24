# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentlayout/tst_qtextdocumentlayout.cpp

Source group: `group-016293-eb1f6d35e699`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentlayout/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qtextdocumentlayout` in this test directory.
- **Important symbols/config**: Single entry `tst_qtextdocumentlayout`.
- **Dependencies**: Depends on local build behavior that emits an executable with this name.
- **Integration role**: Keeps repository clean when running/building this specific autotest out-of-tree or in-place.
- **Risks**: If build output name changes, new artifacts may start showing up in git status.
- **Study notes**: Standard per-test ignore pattern in Qt test dirs.

### `sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentlayout/BLACKLIST`
- **Purpose**: Marks a known-failing or unstable test case on specific distros.
- **Important symbols/config**:
  - Test function key: `[imageAtRightAlignedTab]`
  - Platforms: `sles`, `centos`
- **Dependencies**: Qt test blacklist mechanism (platform-conditioned skip/expect-fail handling).
- **Integration role**: Prevents CI noise for known environment-specific behavior in text/image tab alignment metrics.
- **Risks**: Can hide real regressions if issue gets fixed upstream but blacklist remains; distro labels may age out.
- **Study notes**: This points directly to font-metric/layout sensitivity in `imageAtRightAlignedTab()`.

### `sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentlayout/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qtextdocumentlayout` autotest target.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
  - Target: `qt_internal_add_test(tst_qtextdocumentlayout ...)`
  - Core link: `Qt::Gui`
  - Conditional extension: link `Qt::Widgets` only if `TARGET Qt::Widgets`
- **Dependencies**: Qt internal CMake API, `Qt6BuildInternals` for standalone mode, source file `tst_qtextdocumentlayout.cpp`.
- **Integration role**: Makes test runnable in both full-Qt and standalone test builds; optional Widgets coverage for widget-specific test slots.
- **Risks**: Build-mode conditionals can cause missing deps if environment macros are mis-set; widget tests are compile-time gated.
- **Study notes**: Widgets-linked scope mirrors `#ifndef QT_NO_WIDGETS` in source.

### `sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentlayout/tst_qtextdocumentlayout.cpp`
- **Purpose**: Regression/behavior test suite for `QTextDocument` layout, pagination, wrapping, hidden blocks, tables, images, and hit-testing edge cases.
- **Important symbols/config**:
  - Test class: `tst_QTextDocumentLayout` (`Q_OBJECT`, private slots).
  - Lifecycle: `init()` allocates `doc`; `cleanup()` deletes; `cleanupTestCase()` removes generated PNGs unless `QTEST_KEEP_IMAGEDATA!=0`.
  - Compile-time feature gates:
    - `QT_NO_TEXTHTMLPARSER`: HTML/table/image+HTML tests excluded.
    - `QT_NO_WIDGETS`: `QTextEdit` scrollbar/wrap test excluded.
  - High-signal test slots:
    - `defaultPageSizeHandling`, `idealWidth`: baseline sizing semantics.
    - `lineSeparatorFollowingTable`, `clippedTableCell`: table+layout clipping/intersection correctness.
    - `floatingTablePageBreak`, `largeImage`: pagination thresholds.
    - `imageAtRightAlignedTab`: right-tab + inline image width math (`rightBearing` sensitive).
    - `blockVisibility`, `testHitTest`: hidden block layout/hit-test correctness.
    - `wrapTextWithSpacesAndTabs`: wrap mode restoration under overflow-sensitive whitespace/tab input.
- **Dependencies**:
  - Qt Test (`QTest`, `QVERIFY`, `QCOMPARE`, `QTEST_MAIN`)
  - Qt GUI/Text stack: `QTextDocument`, `QAbstractTextDocumentLayout`, `QTextCursor`, `QTextTable`, `QTextLayout`, `QTextOption`, `QFontMetricsF`, `QPainter`, `QImage`
  - Optional Widgets: `QTextEdit`, `QScrollBar`
  - File I/O: `QFile` for artifact cleanup.
- **Integration role**: Protects QTextDocumentLayout behavior across rendering backends/platforms; many tests correspond to past bugs/task IDs and pagination regressions.
- **Risks**:
  - Font/rendering/platform variance can make pixel or metric assertions brittle (`imageAtRightAlignedTab`, image draw comparisons).
  - Tests generating files (`img.png`, `expected.png`) rely on cleanup env convention.
  - Some assertions depend on implicit layout triggers (`pageCount()`, `documentSize()`), which can mask timing/order bugs if internals change.
- **Study notes**:
  - This file is a concentrated map of historically fragile layout paths: float tables, tab stops with inline objects, hidden block geometry, and HTML parser interactions.
  - `markContentsDirty()` usage in `blockVisibility()` is key for forcing relayout after visibility toggles.
  - `largeImage()` captures threshold behavior with near-boundary page sizes (off-by-one style pagination guards).

