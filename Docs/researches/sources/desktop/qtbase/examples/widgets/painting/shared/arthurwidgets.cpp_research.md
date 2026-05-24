# Research: sources/desktop/qtbase/examples/widgets/painting/shared/arthurwidgets.cpp

Source group: `group-013665-1b1a1dddb0f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/widgets/painting/shared/CMakeLists.txt`
- **Purpose:** Defines a reusable `painting_shared` OBJECT library for Qt Widgets painting examples.
- **Important symbols/configuration:** `add_library(painting_shared OBJECT)`, alias target `painting_shared::painting_shared`, manual `qt6_wrap_cpp(...)` for `arthurwidgets.h` and `hoverpoints.h`, `UNITY_BUILD OFF`, public include dir set to current source dir.
- **Dependencies:** `Qt6::Widgets`; relies on MOC output because OBJECT libs are not using automoc here.
- **Integration role:** Central CMake entrypoint for consumers (typically via `use_lib.cmake`) to share style/widgets helpers across multiple examples.
- **Risks:** Manual MOC list can drift if new `Q_OBJECT` headers are added; missing one causes link/metaobject failures.
- **Study notes:** OBJECT library choice avoids standalone installable artifact and lets examples statically absorb compiled objects.

## `sources/desktop/qtbase/examples/widgets/painting/shared/arthurstyle.cpp`
- **Purpose:** Implements a custom `QCommonStyle` subclass that skins radio buttons, push buttons, sliders, and group boxes using pixmap assets.
- **Important symbols/configuration:** `cached(...)` image cache helper using `QPixmapCache`; `Q_INIT_RESOURCE(shared)` for `.qrc`; overrides `drawPrimitive`, `drawComplexControl`, `drawControl`, `subControlRect`, `subElementRect`, `sizeFromContents`, `pixelMetric`, `polish/unpolish`.
- **Dependencies:** Qt Widgets painting stack (`QPainter`, `QPainterPath`, style option types), resource images under `:/res/images/...`.
- **Integration role:** Provides consistent “Arthur” theme behavior and geometry rules used by example widgets; enables hover visuals by setting `WA_Hover` in `polish(QWidget*)`.
- **Risks:** Heavy dependence on specific pixel assets/sizes; geometry math is tightly coupled to image dimensions, so asset changes can break alignment; many `qobject_cast` assumptions depend on widget type matching style path.
- **Study notes:** Good reference for how to combine style painting hooks with subcontrol geometry overrides and runtime palette/layout adjustments.

## `sources/desktop/qtbase/examples/widgets/painting/shared/arthurstyle.h`
- **Purpose:** Declares `ArthurStyle` API and all style override points.
- **Important symbols/configuration:** Inheritance from `QCommonStyle`; exposes `drawHoverRect`; declares widget/palette polish hooks and major paint/metric overrides.
- **Dependencies:** `QCommonStyle` and Qt style enums/types.
- **Integration role:** Public contract consumed by painting examples to install a custom app/widget style.
- **Risks:** Interface is broad; behavioral consistency depends on implementation covering all related metrics/rects in sync.
- **Study notes:** Header cleanly maps to standard Qt style extension points, useful for learning where customization is expected.

## `sources/desktop/qtbase/examples/widgets/painting/shared/arthurwidgets.cpp`
- **Purpose:** Implements `ArthurFrame`, a demo container widget with rounded clipped painting, optional HTML description overlay, and source-view popup.
- **Important symbols/configuration:** `paintEvent` optionally paints via static `QImage` backbuffer when `preferImage()`; `paintDescription` renders `QTextDocument` with gradient text fade; `showSource` loads file and applies regex-based syntax coloring into `QTextBrowser`.
- **Dependencies:** Qt GUI/text classes (`QPainter`, `QTextDocument`, `QAbstractTextDocumentLayout`, `QTextBrowser`, `QRegularExpression`, `QFile`), plus external `cached(...)` declaration.
- **Integration role:** Base frame used by examples to host custom painting demos and in-app explanatory/source inspection UX.
- **Risks:** `setDescription` allocates a new `QTextDocument` each call without explicit old-document deletion path (parent ownership mitigates lifetime but can accumulate during runtime); regex highlighter is simplistic and can mis-highlight strings/comments.
- **Study notes:** Demonstrates layered painting pipeline: background tile, client `paint()`, optional doc overlay, and border compositing.

## `sources/desktop/qtbase/examples/widgets/painting/shared/arthurwidgets.h`
- **Purpose:** Declares `ArthurFrame` widget base class for painting demos.
- **Important symbols/configuration:** `Q_OBJECT`; virtual `paint(QPainter*)` extension point; slots for `setPreferImage`, `setDescriptionEnabled`, `showSource`; signal `descriptionEnabledChanged`.
- **Dependencies:** Qt Widgets core types and `arthurstyle.h`.
- **Integration role:** Shared abstraction so individual examples can implement only custom drawing while inheriting framing/description/source tooling.
- **Risks:** Virtual `paint` default is empty; subclasses must remember to implement meaningful drawing; `m_document` pointer management relies on QObject parenting behavior.
- **Study notes:** Key reusable class in this directory; read with `.cpp` to understand expected subclassing pattern.

## `sources/desktop/qtbase/examples/widgets/painting/shared/hoverpoints.cpp`
- **Purpose:** Implements interactive control-point editing/painting overlay (`HoverPoints`) for mouse and touch input.
- **Important symbols/configuration:** Event-filter driven state machine for press/move/release/touch; supports insertion/removal, per-point lock flags, optional X/Y sorting, curve/line/no connection rendering, resize-based point scaling, `pointsChanged` emission via `firePointChange`.
- **Dependencies:** Qt event system (`QMouseEvent`, `QTouchEvent`, `QEventPoint`), painting (`QPainter`, `QPainterPath`), containers/algorithms (`QPolygonF`, `QHash`, `std::sort`).
- **Integration role:** Generic helper attached to a widget to provide draggable anchors used by painting demos (e.g., curves/gradients).
- **Risks:** Uses sentinel `-1` with `qsizetype` in several paths; logic is careful but easy to regress if refactored; paint interception (`QEvent::Paint` forwarding) is subtle and can cause recursion bugs if altered incorrectly.
- **Study notes:** Strong example of combining event filtering with custom overlay painting and multi-touch point ownership mapping.

## `sources/desktop/qtbase/examples/widgets/painting/shared/hoverpoints.h`
- **Purpose:** Declares `HoverPoints` behavior and customization API.
- **Important symbols/configuration:** Enums for `PointShape`, `LockType`, `SortType`, `ConnectionType`; setters for bounds, size, pens/brushes, editability; inline `boundingRect()` and `pointBoundingRect()`.
- **Dependencies:** Broad Qt Widgets include (`<QtWidgets>`), QObject signaling/slots.
- **Integration role:** Public reusable helper contract for any widget needing draggable point editing.
- **Risks:** API exposes mutable behaviors with minimal invariants (e.g., `setPointLock` index trust); caller must ensure valid indices and coherent point sets.
- **Study notes:** Pair with `.cpp` for lifecycle: construct with target widget, then configure points/sorting/connection style.

## `sources/desktop/qtbase/examples/widgets/painting/shared/shared.pri`
- **Purpose:** qmake-era project include listing shared sources/headers/resources.
- **Important symbols/configuration:** `INCLUDEPATH += $$PWD`, `SOURCES`, `HEADERS`, `RESOURCES += $$PWD/shared.qrc`.
- **Dependencies:** qmake build system conventions.
- **Integration role:** Legacy build integration equivalent to CMake target definition, keeping shared module consumable by qmake examples.
- **Risks:** Dual build metadata (`.pri` and CMake) can drift if files change in one but not the other.
- **Study notes:** Useful for tracking backward compatibility of Qt examples across build systems.

## `sources/desktop/qtbase/examples/widgets/painting/shared/shared.qrc`
- **Purpose:** Registers image assets under `/res` prefix for style/frame rendering.
- **Important symbols/configuration:** `<qresource prefix="/res">` with button/radio/slider/group/frame/title/line style PNG files.
- **Dependencies:** Qt resource system (`Q_INIT_RESOURCE(shared)` in style code).
- **Integration role:** Supplies runtime pixmaps used by `ArthurStyle::cached(...)` and other shared painting code.
- **Risks:** Missing/renamed files break visual elements silently via null pixmaps; duplicate-looking names (`radiobutton-on.png` vs `radiobutton_on.png`) are easy to confuse.
- **Study notes:** Asset naming convention maps directly to style states (normal/pressed/on/off), helpful when tracing rendered output.

## `sources/desktop/qtbase/examples/widgets/painting/shared/use_lib.cmake`
- **Purpose:** Consumer helper to include this shared library from sibling example projects.
- **Important symbols/configuration:** Conditional `find_package(Qt6 REQUIRED COMPONENTS Widgets)` if `Qt::Widgets` target absent; `add_subdirectory(... painting_shared)`.
- **Dependencies:** CMake target visibility and Qt package config.
- **Integration role:** Prevents repeated package lookup boilerplate and keeps find/add_subdirectory in same directory-scope pattern recommended by comment.
- **Risks:** Assumes caller wants local subdirectory build of shared code; naming collisions possible if same binary dir label reused unusually.
- **Study notes:** Small but important glue file for multi-example composition in the Qt examples tree.

