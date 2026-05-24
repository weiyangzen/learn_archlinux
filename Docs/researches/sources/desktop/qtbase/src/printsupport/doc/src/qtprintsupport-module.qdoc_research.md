# Research: sources/desktop/qtbase/src/printsupport/doc/src/qtprintsupport-module.qdoc

Source group: `group-014680-8d8ba34f8e4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/printsupport/doc/src/dontdocument.qdoc`
- **Purpose**: Excludes specific internal/low-level symbols from generated public docs.
- **Important symbols/configuration**: `\dontdocument (QMetaTypeId QPlatformPrintDevice QPlatformPrinterSupportPlugin)`.
- **Dependencies**: QDoc parsing pipeline; symbol names must match C++ API identifiers present in the module.
- **Integration role**: Documentation hygiene gate, preventing internal/platform plugin types from appearing in end-user API docs.
- **Risks**: If symbol names change and this list is not updated, internals may leak into docs or intended suppression may stop working silently.
- **Study notes**: Track alongside API renames/refactors in Print Support internals.

### `sources/desktop/qtbase/src/printsupport/doc/src/qt6-changes.qdoc`
- **Purpose**: Qt 5→6 migration note for Print Support API changes.
- **Important symbols/configuration**:
  - Page: `\page printsupport-changes-qt6.html`
  - Grouping: `\ingroup changes-qt-5-to-6`
  - Key migration guidance: deprecated/removed `QPrinter` paper-size/margin setters replaced by `QPagedPaintDevice::{setPageLayout,setPageSize,setPageOrientation,setPageMargins}`.
- **Dependencies**: Links to `QPageSize`, `QPrinter`, `QPagedPaintDevice`; relies on those classes’ docs being present and accurate.
- **Integration role**: Central compatibility guidance page referenced by module index/evolution sections.
- **Risks**: Drift between stated migration path and actual API behavior in newer Qt 6 minors could mislead porting users.
- **Study notes**: Verify this page whenever Print Support layout/orientation APIs evolve.

### `sources/desktop/qtbase/src/printsupport/doc/src/qtprintsupport-index.qdoc`
- **Purpose**: Main user-facing module guide for printing workflows in Qt (printer setup, painting, widget/complex-widget printing, licensing notes).
- **Important symbols/configuration**:
  - Main page: `\page qtprintsupport-index.html`, `\ingroup qt-graphics`
  - Platform availability statement: not available on Android/iOS (as written here)
  - Core APIs referenced: `QPrinter`, `QPainter`, `QPrintDialog`, `QPagedPaintDevice`-adjacent concepts via linked docs, `QWidget::render`, `QTextDocument::print`, etc.
  - Structural inclusions: `\annotatedlist printing`, snippets (`widgetprinting.cpp`, `printing-qprinter/object.cpp`), module-use includes for CMake/qmake.
  - Additional doc entities in same file: `pdf-licensing.html` page and `printing` group definition.
- **Dependencies**: Snippet files must exist and remain line-stable; linked class/function docs must resolve; image asset `printer-rects.png`; include file `module-use.qdocinc`.
- **Integration role**: Hub page tying class docs, build-system usage, migration page, and licensing/trademark guidance together.
- **Risks**:
  - Content staleness (e.g., availability/platform claims) if module support matrix changes.
  - Broken snippet/include/image links can fail doc builds or degrade page quality.
  - Minor textual issues (typos like “with and height”) indicate potential editorial debt.
- **Study notes**: High-value file for understanding intended user journey through Print Support; check all `\snippet` and `\include` targets during doc maintenance.

### `sources/desktop/qtbase/src/printsupport/doc/src/qtprintsupport-module.qdoc`
- **Purpose**: Declares module metadata page for QtPrintSupport C++ API.
- **Important symbols/configuration**:
  - `\module QtPrintSupport`
  - Package/build metadata: `\qtcmakepackage PrintSupport`, `\qtvariable printsupport`
  - Grouping: `\ingroup modules`
  - Availability note: “not available on iOS.”
- **Dependencies**: QDoc module system and build/docs tooling that consume `\qtcmakepackage` and `\qtvariable`.
- **Integration role**: Canonical module identity and build integration anchor; links users to the broader “Qt Print Support” guide.
- **Risks**: Availability statement may diverge from index page/platform reality; metadata drift can confuse build/docs consumers.
- **Study notes**: Keep synchronized with module packaging names and platform support policy across docs.

