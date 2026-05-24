# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpdfwriter/tst_qpdfwriter.cpp

Source group: `group-016252-2f3ec2c99326`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpdfwriter/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qpdfwriter` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qpdfwriter`.
- **Dependencies**: None.
- **Integration role**: Keeps local/build artifacts out of version control for this specific auto-test.
- **Risks**: Minimal; if build system emits differently named binaries, they may still show up as untracked files.
- **Study notes**: Confirms expected test target name aligns with CMake target.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpdfwriter/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qpdfwriter` Qt auto-test.
- **Important symbols/config**:
  - Standalone-test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`
  - Test target:
    - `qt_internal_add_test(tst_qpdfwriter ...)`
  - Source: `tst_qpdfwriter.cpp`
  - Define: `QT_USE_USING_NAMESPACE`
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`
- **Dependencies**: Qt test infrastructure + GUI module; uses private GUI API via `Qt::GuiPrivate`.
- **Integration role**: Registers this test into QtBase’s auto-test suite while also supporting standalone execution.
- **Risks**:
  - Reliance on `Qt::GuiPrivate` can be sensitive to internal API changes.
  - Standalone/non-standalone branching may hide config issues if only one mode is routinely used.
- **Study notes**: Good entry point for understanding how Qt internal tests are made dual-mode (in-tree vs standalone).

## `sources/desktop/qtbase/tests/auto/gui/painting/qpdfwriter/tst_qpdfwriter.cpp`
- **Purpose**: Regression/behavior test suite for `QPdfWriter` page setup, metrics, metadata, and a historical crash case (`QTBUG-59443`).
- **Important symbols/config**:
  - Test class: `tst_QPdfWriter : QObject`
  - Slots:
    - `basics()`: validates title/creator/resolution/page size/orientation/margins/XMP metadata.
    - `testPageMetrics_data()`: table-driven test rows for A4/custom sizes, portrait/landscape, with/without margins.
    - `testPageMetrics()`: verifies legacy metrics behavior (`widthMM/heightMM`) vs `QPageLayout` semantics across orientation changes.
    - `qtbug59443()`: ensures non-crash path when printing a `QTextDocument` with Korean text after specific setup.
  - Harness macro: `QTEST_MAIN(tst_QPdfWriter)`.
- **Dependencies**:
  - Qt Test (`QTest`, `QCOMPARE`, `QFETCH`, `QTest::newRow`)
  - Qt GUI text/printing stack: `QPdfWriter`, `QPageLayout`, `QPageSize`, `QTextDocument`, `QAbstractTextDocumentLayout`, `QTextCursor`
  - File I/O fixture: `QTemporaryFile`
- **Integration role**:
  - Validates compatibility/contract of PDF page metrics and orientation behavior used by other Qt printing flows.
  - Guards against regressions in text-document-to-PDF rendering path (especially the referenced bug scenario).
- **Risks**:
  - Some checks use exact floating-point comparisons (e.g., `3.53` mm defaults), which can be brittle if conversion/rounding behavior changes.
  - Font family `"Calibri"` may not exist on all systems; test currently only asserts no crash, but environment-dependent font fallback could still affect behavior if expanded.
  - Embedded XMP payload includes unusual strings/typos; acceptable for round-trip byte test but not semantic metadata validation.
- **Study notes**:
  - File documents a subtle distinction: `pageSize().size(mm)` remains portrait-oriented, while paint metrics and rects follow current orientation.
  - Useful reference for expected interactions between `setPageSize`, `setPageOrientation`, and margin-preserving behavior.

