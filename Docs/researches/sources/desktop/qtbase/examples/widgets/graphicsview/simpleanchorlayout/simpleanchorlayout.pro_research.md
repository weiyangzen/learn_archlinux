# Research: sources/desktop/qtbase/examples/widgets/graphicsview/simpleanchorlayout/simpleanchorlayout.pro

Source group: `group-013635-1add0d8ea5e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/widgets/graphicsview/simpleanchorlayout/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the `simpleanchorlayout` Qt Widgets example.
- **Important symbols/configuration:**
  - `project(simpleanchorlayout LANGUAGES CXX)`
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(simpleanchorlayout main.cpp)`
  - Target properties: `WIN32_EXECUTABLE TRUE`, `MACOSX_BUNDLE TRUE`
  - Deploy helper: `qt_generate_deploy_app_script(... NO_UNSUPPORTED_PLATFORM_ERROR)`
- **Dependencies:** Qt6 modules `Core`, `Gui`, `Widgets`; Qt CMake API (`qt_standard_project_setup`, deploy script generation).
- **Integration role:** Canonical Qt6 example build path; also installs runtime/bundle/library artifacts and install-time deploy script for packaged runs.
- **Risks/quirks:**
  - Deploy script behavior varies by platform/toolchain; `NO_UNSUPPORTED_PLATFORM_ERROR` suppresses hard failure on unsupported platforms.
  - Assumes Qt6 CMake functions are available (won’t work with pure generic CMake or Qt5 without adaptation).
- **Study notes:** Good reference for dual-purpose example packaging: local run + install/deploy workflow in one file.

### `sources/desktop/qtbase/examples/widgets/graphicsview/simpleanchorlayout/main.cpp`
- **Purpose:** Demonstrates `QGraphicsAnchorLayout` by anchoring three `QGraphicsWidget` items (`a`, `b`, `c`) in a resizable window.
- **Important symbols/configuration:**
  - `class Widget : public QGraphicsWidget` with custom `paint(...)` to draw colored block + centered caption.
  - Size hints via `setPreferredSize(100, 100)` on `a/b/c`.
  - Anchor APIs demonstrated:
    - `addCornerAnchors(...)` for corner-to-corner constraints.
    - `addAnchor(...)` for edge relationships.
    - `addAnchors(b, c, Qt::Horizontal)` to match horizontal span/width.
  - Top-level item: `QGraphicsWidget` created with window flags and assigned `QGraphicsAnchorLayout`.
  - Display path: `QGraphicsScene` + `QGraphicsView`.
- **Dependencies:** Qt Widgets/Graphics View stack (`QApplication`, `QGraphicsScene`, `QGraphicsView`, `QGraphicsWidget`, `QGraphicsAnchorLayout`, `QPainter`).
- **Integration role:** Self-contained pedagogical sample for anchor-based layout constraints inside Graphics View, used by both qmake and CMake project files.
- **Risks/quirks:**
  - No explicit ownership deletion in source, but Qt scene/item parentage manages lifetime in normal example usage.
  - Font pixel size is derived from current bounding rect; extreme resize can make text too small/large.
  - Layout constraints can become hard to reason about if expanded beyond this minimal graph.
- **Study notes:** Key learning is mapping relational constraints (left/right/top/bottom/corners) to adaptive geometry without manual resize code.

### `sources/desktop/qtbase/examples/widgets/graphicsview/simpleanchorlayout/simpleanchorlayout.pro`
- **Purpose:** qmake project definition for the same example.
- **Important symbols/configuration:**
  - `TARGET = simpleanchorlayout`
  - `QT += widgets`
  - `SOURCES = main.cpp`
  - Install target path under `$$[QT_INSTALL_EXAMPLES]/widgets/graphicsview/simpleanchorlayout`
- **Dependencies:** qmake toolchain + Qt Widgets module.
- **Integration role:** Legacy/parallel build system support alongside CMake, ensuring example remains buildable in qmake-based workflows.
- **Risks/quirks:**
  - Duplicated build metadata with CMake can drift over time if one side changes and the other is not updated.
  - `QT += widgets` implies transitive needs (Gui/Core); concise but less explicit than CMake target links.
- **Study notes:** Useful for comparing Qt6-era CMake-first setup with still-maintained qmake compatibility in example sources.

