# Research: sources/desktop/qtbase/examples/widgets/touch/knobs/CMakeLists.txt

Source group: `group-013691-c3694a02fea8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/touch/knobs/CMakeLists.txt`

- **Purpose:** Defines CMake build/install/deploy for the `knobs` Qt Widgets touch example.
- **Important symbols/configuration:** `project(knobs LANGUAGES CXX)`, `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`, `qt_add_executable(knobs ...)`, bundle flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Qt6 `Core`, `Gui`, `Widgets`; CMake 3.16+; Qt CMake API helpers (`qt_standard_project_setup`, deploy script generation).
- **Integration role:** Primary modern build entry for Qt6; installs executable and runtime artifacts, and adds platform-aware deploy script execution.
- **Risks:** Dual build system exists (`CMakeLists.txt` + `knobs.pro`) which can drift; deploy script behavior is platform/toolchain-sensitive; unsupported platform deploy errors are suppressed (`NO_UNSUPPORTED_PLATFORM_ERROR`).
- **Study notes:** Good reference for minimal Qt6 example packaging pipeline (build + install + deployment script).

### FILE: `sources/desktop/qtbase/examples/widgets/touch/knobs/knob.cpp`

- **Purpose:** Implements `Knob` visual item and multi-touch rotation behavior.
- **Important symbols/configuration:** `Knob::Knob()` sets ellipse geometry, enables touch (`setAcceptTouchEvents(true)`), creates two child indicator ellipses; `sceneEvent(QEvent*)` handles `TouchBegin/Update/End`.
- **Dependencies:** `QGraphicsEllipseItem`, `QTouchEvent`, `QEventPoint`, `QLineF`, `QTransform`, Qt color/brush utilities.
- **Integration role:** Core interaction logic used by scene items in `main.cpp`; transforms knob based on two-finger gesture delta.
- **Risks:** Gesture logic only runs when exactly 2 touch points exist; ignores 1 or >2 point interactions. Rotation uses `line2.angleTo(line1)` and accumulative transform (`combine=true`), which may feel directionally inverted or drift depending on event cadence/device semantics.
- **Study notes:** Demonstrates low-level touch handling directly in `QGraphicsItem::sceneEvent` rather than high-level gesture framework.

### FILE: `sources/desktop/qtbase/examples/widgets/touch/knobs/knob.h`

- **Purpose:** Declares `Knob` graphics item class.
- **Important symbols/configuration:** `class Knob : public QGraphicsEllipseItem`, constructor, overridden `bool sceneEvent(QEvent *event)`.
- **Dependencies:** `#include <QGraphicsItem>` (base type availability for graphics item hierarchy).
- **Integration role:** Public interface boundary between UI setup (`main.cpp`) and touch behavior implementation (`knob.cpp`).
- **Risks:** No explicit copy/move control declaration; acceptable for example code but worth noting for reusable library code.
- **Study notes:** Minimal header intentionally keeps API surface tiny for sample clarity.

### FILE: `sources/desktop/qtbase/examples/widgets/touch/knobs/knobs.pro`

- **Purpose:** qmake project file for legacy/alternative build flow.
- **Important symbols/configuration:** `QT += widgets`, source/header lists, install target path under `QT_INSTALL_EXAMPLES`.
- **Dependencies:** qmake toolchain and Qt Widgets module.
- **Integration role:** Backward-compatible build metadata alongside CMake-based Qt6 setup.
- **Risks:** Potential divergence from CMake source lists/settings over time; install behavior differs from CMake deploy-script flow.
- **Study notes:** Useful when studying Qt’s transition period where examples support both qmake and CMake.

### FILE: `sources/desktop/qtbase/examples/widgets/touch/knobs/main.cpp`

- **Purpose:** Application entry point wiring scene/view and adding two `Knob` instances.
- **Important symbols/configuration:** `QApplication`, `QGraphicsScene`, `QGraphicsView`, antialiasing render hint, `showMaximized()`, `fitInView(..., Qt::KeepAspectRatio)`.
- **Dependencies:** Qt Widgets app runtime; `knob.h` class.
- **Integration role:** Hosts and displays interactive knob items; establishes rendering context where `Knob::sceneEvent` receives touch events.
- **Risks:** Touch behavior depends on platform/view event delivery and touch-capable hardware; `fitInView` called once at startup so later resize changes may not preserve intended framing.
- **Study notes:** Clean minimal scaffold for testing custom `QGraphicsItem` touch interaction in a full-screen view.

