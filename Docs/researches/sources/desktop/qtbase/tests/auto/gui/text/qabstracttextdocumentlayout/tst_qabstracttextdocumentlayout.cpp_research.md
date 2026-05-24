# Research: sources/desktop/qtbase/tests/auto/gui/text/qabstracttextdocumentlayout/tst_qabstracttextdocumentlayout.cpp

Source group: `group-016270-531279bd59ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/text/qabstracttextdocumentlayout/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qabstracttextdocumentlayout` in this test directory.
- **Important symbols/config**: Single ignore entry; no pattern wildcards.
- **Dependencies**: Depends on local build output naming convention.
- **Integration role**: Keeps generated executable out of source control for this Qt auto-test.
- **Risks**: If build artifact name changes, stale binaries may stop being ignored.
- **Study notes**: Confirms this directory is intended to build/run a standalone test executable with that exact name.

### `sources/desktop/qtbase/tests/auto/gui/text/qabstracttextdocumentlayout/CMakeLists.txt`
- **Purpose**: Defines build logic for Qt auto-test `tst_qabstracttextdocumentlayout`.
- **Important symbols/configuration**:
  - Conditional standalone bootstrap:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qabstracttextdocumentlayout ...)`
    - Source: `tst_qabstracttextdocumentlayout.cpp`
    - Linked library: `Qt::Gui`
- **Dependencies**: Qt internal CMake APIs, Qt6 build internals, `Qt::Gui`.
- **Integration role**: Registers this test in Qt’s test infrastructure while still allowing standalone execution in non-Qt superbuild contexts.
- **Risks**: Uses internal Qt CMake function (`qt_internal_add_test`), so portability outside Qt build ecosystem is limited.
- **Study notes**: Minimal target definition; all behavior is in the C++ test file.

### `sources/desktop/qtbase/tests/auto/gui/text/qabstracttextdocumentlayout/tst_qabstracttextdocumentlayout.cpp`
- **Purpose**: Regression/behavior tests for `QAbstractTextDocumentLayout` APIs: paint device get/set, block-count/relayout behavior under max-block trimming, and hit queries (`anchorAt`, `imageAt`, `formatAt`) with HTML/preedit text.
- **Important symbols/configuration**:
  - Test class: `tst_QAbstractTextDocumentLayout` with slots:
    - `getSetCheck()`
    - `maximumBlockCount()`
    - `anchorAt()`, `imageAt()`, `formatAt()` (guarded by `#ifndef QT_NO_TEXTHTMLPARSER`)
  - Helper subclass: `MyAbstractTextDocumentLayout : QAbstractTextDocumentLayout`
    - Overrides required virtuals (`draw`, `hitTest`, `pageCount`, `documentSize`, `frameBoundingRect`, `blockBoundingRect`, `documentChanged`)
    - Tracks:
      - `gotFullLayout` (detects full-document relayout via `documentChanged` arguments)
      - `blockCount` (from `blockCountChanged` slot)
      - `changeEvents` counter
  - Entry point: `QTEST_MAIN(...)` + MOC include.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QCOMPARE`, `QVERIFY`)
  - Qt GUI/Text classes: `QTextDocument`, `QAbstractTextDocumentLayout`, `QTextCursor`, `QTextLayout`, `QTextFormat`, `QFontMetrics`, `QImage`, etc.
  - HTML parser features for parser-gated tests.
- **Integration role**:
  - Validates text layout semantics relied on by Qt text rendering/editing stack.
  - Specifically guards against incorrect anchor/image/format hit detection around IME preedit regions and against unwanted full relayout when `maximumBlockCount` is enforced.
- **Risks / fragile points**:
  - Geometry assertions use `QFontMetrics::boundingRect`; can be font/backend sensitive.
  - Assumes specific `documentChanged` event counts/order (`2`, `3`, `5`, `6`), potentially brittle if internals evolve.
  - `gotFullLayout` heuristic depends on `from==0 && length==lastPos`; tightly coupled to current signal semantics.
  - HTML-parser-gated tests are skipped when `QT_NO_TEXTHTMLPARSER`, reducing coverage in such builds.
- **Study notes**:
  - `maximumBlockCount()` is the key behavioral test: ensures capped block count and verifies incremental change notifications instead of full relayout.
  - `anchorAt/imageAt/formatAt` tests intentionally manipulate preedit areas to probe edge-case hit-testing safety and correctness.
  - Good file to study for expected contract between `QTextDocument` mutations and `QAbstractTextDocumentLayout::documentChanged()`.

