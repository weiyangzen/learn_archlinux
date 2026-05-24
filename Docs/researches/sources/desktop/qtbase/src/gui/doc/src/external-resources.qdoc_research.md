# Research: sources/desktop/qtbase/src/gui/doc/src/external-resources.qdoc

Source group: `group-014342-908de946666f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/doc/src/coordsys.qdoc`
- **Purpose**: Canonical Qt GUI docs page for painting coordinate systems (`coordsys.html`), covering logical vs physical coordinates, aliased/antialiased rasterization rules, transforms, and window/viewport mapping.
- **Important symbols/config**: `\page`, `\ingroup qt-graphics`, `QPainter`, `QPaintDevice`, `QPaintEngine`, `QTransform`, `QRect/QRectF` caveat, `QPainter::Antialiasing`, `setWindow()/setViewport()`, `worldTransform()`, many `\snippet` and `\inlineimage` references.
- **Dependencies**: Pulls code from `code/doc_src_coordsys.cpp` and `../widgets/widgets/analogclock/analogclock.cpp`; depends on many image assets (`coordinatesystem-*.svg/png`, `qrectf-diagram-*`, etc.).
- **Integration role**: Foundational conceptual page linked from Paint System topics; explains behavior that affects most QPainter API usage and examples.
- **Risks**: High risk of doc/code drift if snippets/images move or behavior changes; historical `QRect::right()/bottom()` semantics are easy for users to misuse; typo-level issues can propagate widely because this is a core reference page.
- **Study notes**: Key mental model is mapping pipeline: logical coords -> world transform -> window/viewport conversion -> device coords. Also separates geometric model from rasterization coverage rules.

## `sources/desktop/qtbase/src/gui/doc/src/dnd.qdoc`
- **Purpose**: Overview page for Qt drag-and-drop (`dnd.html`) including widgets workflow, MIME handling, drop actions, clipboard relation, and platform interop.
- **Important symbols/config**: `QDrag`, `QMimeData`, `QDropEvent`, `Qt::DropAction(s)`, `QWidget::dragEnterEvent/dragMoveEvent/dropEvent`, `setAcceptDrops(true)`, `QStyleHints::startDrag*`, `QClipboard`, `selectionChanged()` for X11.
- **Dependencies**: Heavy `\snippet` reliance (`dragging/*`, `draganddrop/*`, `dropevents/*`, `clipboard/*`, etc.); external protocol links (XDND, IANA MIME types).
- **Integration role**: Primary conceptual guide for cross-widget/cross-app data transfer in Qt GUI; bridges Widgets and Qt Quick docs and platform backend behavior.
- **Risks**: Platform behavior differences can age quickly; external standards links may rot; ownership/lifecycle guidance (`QDrag`/`QMimeData` managed by Qt) is safety-critical and must stay accurate.
- **Study notes**: Focus on event acceptance contract: without accepting `dragEnterEvent`, later move/drop handlers may not fire. Also note action negotiation (`proposedAction`, `possibleActions`, override via `setDropAction`).

## `sources/desktop/qtbase/src/gui/doc/src/dontdocument.qdoc`
- **Purpose**: Central exclusion list for QDoc via `\dontdocument`, hiding selected internal/private or legacy symbols from generated public docs.
- **Important symbols/config**: Single `\dontdocument (...)` block listing types like `QPlatform*`, dialog options internals, and other non-public-facing classes.
- **Dependencies**: Tied to symbol names in QtGui sources; no snippets/assets.
- **Integration role**: Documentation hygiene control point preventing accidental publication of private APIs.
- **Risks**: Stale list can either leak internals (missing entries) or hide newly public APIs (overbroad entries); renames can silently break intended filtering.
- **Study notes**: Treat as policy file for API surface curation; changes should be reviewed with module maintainers and release/doc tooling owners.

## `sources/desktop/qtbase/src/gui/doc/src/external-resources.qdoc`
- **Purpose**: Registry of `\externalpage` references used by Qt GUI docs (fonts, accessibility, OpenGL/Vulkan, Freedesktop specs, Android file-sharing docs).
- **Important symbols/config**: Multiple `\externalpage URL` + `\title` blocks.
- **Dependencies**: External web resources only.
- **Integration role**: Centralizes outbound links so other pages can reference normalized external titles/pages.
- **Risks**: Link rot and URL migrations are likely over time; mixed `http`/`https` and “latest” spec URLs can cause reproducibility and security concerns.
- **Study notes**: Good candidate for periodic link validation automation.

## `sources/desktop/qtbase/src/gui/doc/src/paintsystem.qdoc`
- **Purpose**: Multi-page Paint System docs (`paintsystem.html` plus subpages) defining painting architecture, devices/backends, drawing/filling, and image I/O.
- **Important symbols/config**: `\group painting`, `\group painting-3D`, pages `paintsystem-devices.html`, `paintsystem-drawing.html`, `paintsystem-images.html`; core classes `QPainter/QPaintDevice/QPaintEngine`, `QImage/QPixmap/QPicture/QOpenGLPaintDevice`, `QPen/QBrush/QGradient/QImageReader/QImageWriter/QImageIOHandler`.
- **Dependencies**: Uses many inline images (`paintsystem-*.png`) and links to coordinate system page.
- **Integration role**: Top-level conceptual map for Qt 2D painting stack; feeds class discovery via `\annotatedlist painting`.
- **Risks**: Broad scope means higher maintenance burden; statements about backend behavior or capabilities can go stale as rendering stack evolves.
- **Study notes**: Useful as “hub” doc: architecture first, then drill into devices, primitives, fills, and format plugins.

## `sources/desktop/qtbase/src/gui/doc/src/qt6-changes.qdoc`
- **Purpose**: Porting/upgrade notes page (`gui-changes-qt6.html`) summarizing Qt GUI API and behavior changes from Qt 5 to Qt 6.
- **Important symbols/config**: Changes for `QBitmap`, `QCursor`, `QKeyCombination`, `QFontDatabase`, `QFont::Weight`, OpenGL module moves, ANGLE removal, clipboard converter migration (`QWindowsMimeConverter`, `QUtiMimeConverter`).
- **Dependencies**: Cross-links to other porting guides/modules (Qt OpenGL, Qt Print Support).
- **Integration role**: Migration reference for maintainers upgrading codebases and build/module dependencies.
- **Risks**: Version-scoped guidance can become ambiguous without precise version markers (some content already references “Since Qt 6.6”); platform-specific notes require upkeep.
- **Study notes**: Emphasizes stronger type-safety (`QKeyCombination`) and module boundary changes; this page is critical for breakage triage during upgrades.

## `sources/desktop/qtbase/src/gui/doc/src/qtgui-overview.qdoc`
- **Purpose**: High-level module overview (`qtgui-overview.html`) of Qt GUI capabilities: windows/events, 2D graphics, RHI, OpenGL/Vulkan integration, math types, drag-and-drop.
- **Important symbols/config**: `QGuiApplication`, `QWindow`, `QBackingStore`, `QPainter`, QRhi family list, OpenGL convenience classes, Vulkan classes (`QVulkanInstance`, etc.), note about limited compatibility guarantee for RHI APIs.
- **Dependencies**: Links to external graphics API docs and internal examples (`Raster Window`, `RHI Window`, Vulkan/OpenGL examples).
- **Integration role**: Entry point for developers deciding whether to use low-level Qt GUI APIs directly versus Qt Quick/widgets abstractions.
- **Risks**: Technology landscape shifts quickly (RHI/OpenGL/Vulkan/platform backend defaults); stale claims can mislead architecture choices.
- **Study notes**: Read this as capability map, then pivot into focused topic pages (Paint System, RHI, DnD) for implementation detail.

## `sources/desktop/qtbase/src/gui/doc/src/qtgui-toc.qdoc`
- **Purpose**: Table-of-contents page (`qtgui-toc.html`) linking major Qt GUI topic pages and subtopics.
- **Important symbols/config**: Structured nested `\list` with links to Overview, Paint System subtree, Rich Text subtree, Drag and Drop, Qt5->Qt6 changes, private classes reference.
- **Dependencies**: Depends on stable page titles/anchors across referenced docs.
- **Integration role**: Navigation spine for module-level documentation discovery.
- **Risks**: Broken/renamed titles cause navigation regressions; manual list can drift from actual topic set.
- **Study notes**: Keep synchronized with new/retired topic pages; this file is a quick sanity check for docs IA (information architecture).

## `sources/desktop/qtbase/src/gui/doc/src/qtgui.qdoc`
- **Purpose**: Module definition and landing content for `QtGui` and `QtGuiPrivate`, plus index page `qtgui-index.html`.
- **Important symbols/config**: `\module QtGui`, `\qtcmakepackage Gui`, `\qtvariable gui`; private module block with `GuiPrivate`; includes `module-use.qdocinc`; references API groups and license/attributions list.
- **Dependencies**: Build-system docs snippets, module-use include file, attribution list (`attributions-qtgui`), link targets from overview pages.
- **Integration role**: Authoritative module metadata consumed by generated docs and user onboarding (how to link with CMake/qmake).
- **Risks**: Build instructions can drift from current toolchain norms; private API messaging must stay explicit to avoid misuse.
- **Study notes**: Distinguishes public vs private module consumption clearly; useful for packaging and dependency docs alignment.

## `sources/desktop/qtbase/src/gui/doc/src/richtext.qdoc`
- **Purpose**: Full rich-text documentation suite (overview + structure + cursor + layouts + common tasks + advanced processing + HTML subset/CSS support).
- **Important symbols/config**: `\group richtext-processing`; pages `richtext*.html`; core classes `QTextDocument`, `QTextCursor`, `QTextBlock`, `QTextFrame`, `QTextTable`, `QTextList`, `QTextEdit`, plus long normative tables for supported HTML tags/CSS/Qt-specific CSS properties.
- **Dependencies**: Extensive `\snippet` references across many example dirs (`textdocument-*`, `textblock-*`, `scribe-overview`, `plaintextlayout`); external link to HTML 4 spec.
- **Integration role**: Definitive behavior/reference source for Qt text engine semantics, editing workflows, import/export boundaries, and styling support contracts.
- **Risks**: Very high maintenance surface; compatibility tables (tags/CSS) are prone to omissions or duplicates (e.g., repeated border shorthand entries), which can create user-facing correctness issues.
- **Study notes**: Split study into two passes: conceptual document model/cursor editing first, then normative support matrices (HTML/CSS) for interoperability constraints.

