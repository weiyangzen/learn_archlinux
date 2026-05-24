# Research: sources/desktop/qtbase/tests/auto/printsupport/kernel/qprinter/tst_qprinter.cpp

Source group: `group-016456-0490c62c22fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/printsupport/kernel/qprinter/.gitignore`

- **Purpose**: Keeps local/ephemeral test artifacts out of version control for this `qprinter` test directory.
- **Important entries**:
  - `tqpluginloader/st_qprinter`
  - `silly`
  - `test.pdf`
- **Dependencies/Integration**: Aligns with `tst_qprinter.cpp` behavior that writes temporary output files (PDF/print artifacts), reducing repo noise during local runs.
- **Risks**:
  - Narrow pattern set; newly introduced artifact names may still leak into git status.
- **Study notes**:
  - The ignored names map to historically used test output prefixes and generated PDFs.

## FILE: `sources/desktop/qtbase/tests/auto/printsupport/kernel/qprinter/BLACKLIST`

- **Purpose**: Declares known failing/unstable test cases on specific platforms.
- **Important entries**:
  - `taskQTBUG4497_reusePrinterOnDifferentFiles` blacklisted on `vxworks` (linked to `QTBUG-130742` comment).
  - `testPrintPreviewDialog` blacklisted on `wayland`.
- **Dependencies/Integration**:
  - Consumed by Qt test infrastructure to skip expected-problem cases in CI/platform runs.
- **Risks**:
  - Blacklist can hide regressions if not revisited after bug fixes.
  - Platform labels are coarse; failure might be backend- or driver-specific.
- **Study notes**:
  - Keep blacklist entries traceable to bug IDs (already done for one case).

## FILE: `sources/desktop/qtbase/tests/auto/printsupport/kernel/qprinter/CMakeLists.txt`

- **Purpose**: Build definition for the `tst_qprinter` auto-test target.
- **Important symbols/config**:
  - Standalone-test bootstrapping when not building inside full Qt (`find_package(Qt6BuildInternals ... STANDALONE_TEST)`).
  - `qt_internal_add_test(tst_qprinter ...)` with source `tst_qprinter.cpp`.
  - Links against `Qt::Gui`, `Qt::PrintSupport`, `Qt::Widgets`.
- **Dependencies/Integration**:
  - Integrates this test into Qt’s internal test harness and standalone test mode.
- **Risks**:
  - Missing/incorrect module linkage would break runtime paths for dialog/printing tests.
- **Study notes**:
  - Minimal, conventional Qt test CMake setup; no custom compile defs here.

## FILE: `sources/desktop/qtbase/tests/auto/printsupport/kernel/qprinter/tst_qprinter.cpp`

- **Purpose**: Comprehensive behavior/regression suite for `QPrinter` and related print UI/engine APIs, across PDF and native printer backends.
- **Important symbols/configuration**:
  - `tst_QPrinter` test class (`Q_OBJECT`) with many `private slots` test cases.
  - `#if QT_CONFIG(printer)` gates almost all tests; `initTestCase()` skips cleanly when print support is disabled.
  - `PrinterPtr` (`QSharedPointer<QPrinter>`) + `Q_DECLARE_METATYPE` for data-driven tests.
  - Helpers: `testFileName()`, `testPdfFileName()`, static `fileNumber`, `QTemporaryDir m_tempDir`.
  - UI helper: `MyPreviewDialog` with `paintRequested(QPrinter*)` slot drawing 4 pages.
  - Extra gate for completer/filedialog test: `#if QT_CONFIG(completer) && QT_CONFIG(filedialog)`.
  - OS-conditional logic for behavior differences (`Q_OS_WIN`, `Q_OS_MACOS`, etc.).
- **Dependencies**:
  - Qt Test (`QTest`, `QCOMPARE`, `QVERIFY`, data tables).
  - Print stack: `QPrinter`, `QPrintDialog`, `QPageSetupDialog`, `QPrintPreviewDialog/Widget`, `QPrinterInfo`, `QPageLayout`, `QPageSize`, `QPrintEngine`.
  - Rendering/file I/O: `QPainter`, `QFile`, temporary directories.
- **Integration role**:
  - Auto-test for `qtbase` PrintSupport kernel path, validating API contracts, backend consistency, and regressions (including specific QTBUG scenarios).
  - Verifies both functional outputs (rects, margins, metadata) and state-preservation semantics when toggling output format/backend.
- **Risk areas / flakiness vectors**:
  - **Environment-dependent**: many tests require installed native printers; otherwise they `QSKIP`.
  - **Platform divergence**: explicit conditional expectations for macOS/Windows in page order, paper source, resolution handling, etc.
  - **UI exposure timing**: preview/dialog tests rely on window activation/exposure and can be compositor/backend sensitive.
  - **PDF byte-level assertions**: robustly excludes variable fields (`CreationDate`, `ModDate`, `ID`) in one test, but still sensitive to generator changes in others.
  - **Tolerance-based geometry checks**: margins/sizes use numeric tolerances; small engine rounding changes can affect borderline results.
- **Study notes**:
  - Test coverage is broad and grouped into:
    - Geometry/layout invariants (`pageRect`, `paperRect`, orientation, margins, metrics).
    - Setter/getter and `QPrintEngine` key mapping with value-preservation across `NativeFormat`/`PdfFormat`.
    - Dialog/basic UI non-crash behavior.
    - Regression tests for file reuse, title encoding, custom sizes and paint metrics.
  - Useful anchor tests for future print-engine changes: `testPageMetrics`, `testMultipleKeys`, `customPageSizePaintMetrics`, `taskQTBUG4497_reusePrinterOnDifferentFiles`.

