# Research: sources/desktop/qtbase/tests/manual/examples/widgets/scroller/graphicsview/graphicsview.pro

Source group: `group-017141-48c4934e8395`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/examples/widgets/scroller/graphicsview/CMakeLists.txt)
- **Purpose:** CMake build/install definition for the `graphicsview` manual Qt Widgets scroller example.
- **Important symbols/config:**
  - `cmake_minimum_required(VERSION 3.16)`, `project(graphicsview LANGUAGES CXX)`.
  - `INSTALL_EXAMPLESDIR` fallback to `"examples"`; final install path in `INSTALL_EXAMPLEDIR`.
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`.
  - `qt_add_executable(graphicsview main.cpp)`.
  - Target properties: `WIN32_EXECUTABLE TRUE`, `MACOSX_BUNDLE TRUE`.
  - Installs runtime/bundle/library outputs into example directory.
- **Dependencies:** Qt6 CMake API (`qt_standard_project_setup`, `qt_add_executable`) and Qt modules `Core`, `Gui`, `Widgets`.
- **Integration role:** Modern Qt6 build path for this example, parallel to legacy qmake metadata.
- **Risks/notes:** Assumes Qt6 + CMake workflow; install destination is example-style and not typical system app packaging.

### [graphicsview.pro](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/examples/widgets/scroller/graphicsview/graphicsview.pro)
- **Purpose:** Legacy qmake project file for the same example.
- **Important symbols/config:**
  - `QT += widgets`, `TEMPLATE = app`, `SOURCES = main.cpp`.
  - Install target path: `$$[QT_INSTALL_EXAMPLES]/widgets/scroller/graphicsview`.
- **Dependencies:** qmake toolchain + Qt Widgets module.
- **Integration role:** Backward-compatible build route where qmake is still used in Qt trees.
- **Risks/notes:** Dual build metadata (`CMakeLists.txt` + `.pro`) can drift if one is updated without the other.

### [main.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/examples/widgets/scroller/graphicsview/main.cpp)
- **Purpose:** Manual gesture-scrolling demo in `QGraphicsView` using nested scrollable lists.
- **Important symbols/config:**
  - `NUM_ITEMS=100`, `NUM_LISTS=10`.
  - `RectObject : QGraphicsObject` renders list cells; uses `ItemClipsToShape`.
  - `ViewObject : QGraphicsObject` computes aggregate `boundingRect()` from children.
  - `ListObject : QGraphicsObject` is scroll container.
  - `QScroller::grabGesture(this, TouchGesture|LeftMouseButtonGesture)` toggled by `--touch`.
  - Handles `QEvent::ScrollPrepare` and `QEvent::Scroll` to map scroller state to viewport position.
  - Overrides `sceneEvent` to return `true` on `TouchBegin`/`GraphicsSceneMousePress` so parent gestures work.
  - `MainWindow` builds one parent list and 10 child lists, each filled with colored `RectObject`s.
  - Includes `#include "main.moc"` for single-file QObject MOC generation.
- **Dependencies:** QtCore + QtWidgets classes (`QApplication`, `QGraphicsScene/View/Object`, `QScroller`, scroll events, painter APIs).
- **Integration role:** Serves as a manual regression/behavior example for gesture handling in graphics items, especially nested scrolling.
- **Risks:**
  - Gesture handling is fragile; comments indicate behavior breaks if top-level event acceptance or `QGraphicsObject` inheritance is changed.
  - `ViewObject::boundingRect()` unions child bounds each call; can be costly with many items.
  - Uses direct member access (`m_size`, `m_viewport`) across classes, coupling structure tightly.
  - No virtualization; creates 1000 painted items, which may hide performance issues on lower-end devices.
- **Study notes:**
  - Key pattern is separating container (`ListObject`) from movable content (`ViewObject`) and driving movement via scroller events.
  - `ScrollPrepare` computes content range as `content_size - viewport_size`; `Scroll` applies `-contentPos - overshootDistance`.
  - This file is a practical reference for nested scroller gesture propagation in `QGraphicsScene`.

