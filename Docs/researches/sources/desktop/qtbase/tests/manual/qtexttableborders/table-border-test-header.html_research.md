# Research: sources/desktop/qtbase/tests/manual/qtexttableborders/table-border-test-header.html

Source group: `group-017267-ecb0e4052a5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/CMakeLists.txt`
- **Purpose**: Defines the Qt 6 manual test target `qtexttableborders`, its sources, linked modules, and embedded HTML resources.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(qtexttableborders ...)`
  - `ENABLE_AUTOGEN_TOOLS uic` to generate UI code from `widget.ui`.
  - `qt_internal_add_resource(... PREFIX "/" FILES ...)` packs HTML files into Qt resource system.
- **Dependencies**: `Qt::Gui`, `Qt::PrintSupport`, `Qt::Widgets`; source files `main.cpp`, `widget.cpp/h`, `widget.ui`.
- **Integration role**: Build-system entry for Qt’s manual test suite; ensures runtime can load `:/table-border-test*.html`.
- **Risks**: Resource list drift (if HTML renamed/not added); hidden coupling to `widget.cpp` hardcoded resource paths.
- **Study notes**: Confirms canonical Qt 6 build path; compare with `.pro` for legacy/qmake compatibility.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/main.cpp`
- **Purpose**: Minimal app bootstrap for the manual test.
- **Important symbols/config**:
  - `QApplication a(argc, argv);`
  - `Widget w; w.show(); return a.exec();`
- **Dependencies**: `Widget` class and Qt Widgets event loop.
- **Integration role**: Launches interactive harness where HTML can be previewed/printed.
- **Risks**: None beyond standard GUI startup assumptions.
- **Study notes**: No CLI flags or test automation hooks; this is intentionally manual-only.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/qtexttableborders.pro`
- **Purpose**: qmake project file for the same manual app (legacy build flow).
- **Important symbols/config**:
  - `QT += core gui printsupport widgets`
  - `CONFIG += c++11`
  - `RESOURCES += resources.qrc`
  - Comment references `QTBUG-36152`.
- **Dependencies**: Same module set as CMake variant plus `resources.qrc`.
- **Integration role**: Backward-compatible project metadata for qmake-based builds/environments.
- **Risks**: Dual build-definition maintenance (CMake vs qmake) can diverge.
- **Study notes**: Explicitly ties test intent to a specific historical bug.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/resources.qrc`
- **Purpose**: Declares embedded HTML assets under root resource prefix.
- **Important symbols/config**:
  - `<qresource prefix="/">`
  - Files: `table-border-test-header.html`, `table-border-test.html`
- **Dependencies**: Loaded by `Widget::onDocumentSelected()` via `:/...` paths.
- **Integration role**: Makes test documents available without filesystem dependency.
- **Risks**: Path/prefix changes will break combo-box item data URLs.
- **Study notes**: Mirrors CMake resource declaration; both must stay aligned.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/table-border-test-header.html`
- **Purpose**: Stress case for printable tables with repeated headers across pages.
- **Important symbols/config**:
  - `<thead>` with custom bottom borders (`1px` and `4px` blue).
  - Many `<tbody>` rows with `border-top: 1px solid red` on second column.
  - Instruction text documenting expected differences vs Firefox/Chrome.
- **Dependencies**: Rendered by `QTextEdit::setHtml`; exercised through print/preview and external browser comparison.
- **Integration role**: Repro case for page-break/repeated-header border behavior.
- **Risks**: Browser-comparison text can become stale; large static table is hard to maintain.
- **Study notes**: Key for validating border conflict behavior at page boundaries, not just on-screen rendering.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/table-border-test.html`
- **Purpose**: Catalog of working and known-nonworking table-border scenarios for QTextDocument/QTextTable rendering.
- **Important symbols/config**:
  - Organized test IDs: `TC-A*`, `TC-B*`, `TC-C*`, `TC-X*`.
  - Covers `border-collapse: separate|collapse`, HTML border attributes, CSS cell/row border rules, and competing edge widths/colors.
  - Includes notes where browser behavior differs.
- **Dependencies**: Same rendering pipeline as above (`QTextEdit`, print/preview/browser).
- **Integration role**: Primary manual regression matrix for QTBUG-36152-related behavior.
- **Risks**: Expected outcomes embedded as prose; no machine-checkable assertions. Typo-level doc quality issues (e.g., “failes”) can reduce clarity.
- **Study notes**: Valuable map of supported vs unsupported border semantics; treat `TC-X*` as known gaps.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/widget.cpp`
- **Purpose**: Implements the interactive manual-test UI logic (load sample HTML, live preview, print, preview print, open in browser).
- **Important symbols/config**:
  - Signal wiring:
    - `docComboBox.currentIndexChanged -> onDocumentSelected`
    - Print/Preview/Open Browser buttons to respective slots.
    - `sourceEdit.textChanged` lambda updates `htmlEdit` and preserves vertical scroll position.
  - Document registration:
    - `"Table Border Test" -> :/table-border-test.html`
    - `"Table Border Header Test" -> :/table-border-test-header.html`
  - Conditional compilation:
    - `QT_NO_PRINTER` gates print/preview.
    - `QT_NO_DESKTOPSERVICES` gates browser launch.
  - Temp-file flow in `onOpenBrowser()` via `QTemporaryFile`.
- **Dependencies**: Generated `Ui::Widget`, Qt Widgets/TextEdit, `QFile`, `QTemporaryFile`, optional PrintSupport/DesktopServices.
- **Integration role**: Core harness bridging static HTML test vectors with Qt rich-text rendering and output paths.
- **Risks**:
  - `QTemporaryFile` allocated with `new` and parent-owned; can accumulate during session if repeatedly used.
  - Live `setHtml()` on every source edit may be expensive for large docs.
  - No explicit error feedback on file-open/print failures.
- **Study notes**: Scroll-preservation in the live preview lambda is a small but useful usability detail for manual investigation.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/widget.h`
- **Purpose**: Declares `Widget` test harness class and slots.
- **Important symbols/config**:
  - `Q_OBJECT` enables Qt meta-object/signal-slot integration.
  - Private slots: `onDocumentSelected`, `onPrint`, `onPreview`, `onOpenBrowser`.
  - `Ui::Widget *ui` ownership pointer.
- **Dependencies**: `QWidget`, generated `ui_widget.h`.
- **Integration role**: Interface contract between UI definition and implementation.
- **Risks**: Raw pointer ownership relies on constructor/destructor discipline (currently handled).
- **Study notes**: Standard Qt Designer pattern; no business logic here.

## `sources/desktop/qtbase/tests/manual/qtexttableborders/widget.ui`
- **Purpose**: Qt Designer XML defining manual-test layout and controls.
- **Important symbols/config**:
  - Top bar: `docComboBox`, `printButton`, `previewButton`, `openBrowserButton`.
  - Main area: horizontal `QSplitter` with `htmlEdit` and `sourceEdit`.
  - Window title: `QTextTable Border Manual Test`.
- **Dependencies**: Consumed by `uic` to generate `ui_widget.h`; widgets used by `widget.cpp`.
- **Integration role**: Provides two-pane “rendered vs source” workflow essential for rapid manual iteration.
- **Risks**: Both panes are generic `QTextEdit`; no read-only protection on preview pane, so accidental edits there are possible unless code handles it elsewhere.
- **Study notes**: Splitter-based side-by-side setup is central to comparing source changes with rendering behavior quickly.

