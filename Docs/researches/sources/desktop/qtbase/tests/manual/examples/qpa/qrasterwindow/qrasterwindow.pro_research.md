# Research: sources/desktop/qtbase/tests/manual/examples/qpa/qrasterwindow/qrasterwindow.pro

Source group: `group-017104-ef01b8a72af8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/examples/qpa/qrasterwindow/CMakeLists.txt`

**Purpose**
Defines the Qt 6 CMake build/install setup for the `qrasterwindow` manual example.

**Important symbols/configuration**
- `project(qrasterwindow LANGUAGES CXX)`: standalone example target.
- `INSTALL_EXAMPLESDIR` defaulting to `"examples"` and `INSTALL_EXAMPLEDIR` to `examples/qpa/qrasterwindow`.
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui)`: hard dependency on Qt Core + Gui.
- `qt_standard_project_setup()`: applies Qt-recommended defaults.
- `qt_add_executable(qrasterwindow main.cpp)`.
- Target properties:
  - `WIN32_EXECUTABLE TRUE`
  - `MACOSX_BUNDLE TRUE`
- Install rules route runtime/bundle/library artifacts to the example directory.

**Dependencies**
- CMake >= 3.16
- Qt6 CMake API and modules: `Qt6::Core`, `Qt6::Gui`

**Integration role**
This is the modern CMake path for building/running the manual QPA raster-window example in QtBase test examples.

**Risks**
- Example install location depends on external `INSTALL_EXAMPLESDIR`; packaging scripts must align.
- No optional feature guards; build fails if Qt6 Core/Gui not present.

**Study notes**
- Compare with `.pro` file to understand dual build-system support (qmake legacy + CMake current).
- Useful reference for minimal Qt GUI example target wiring with install layout.

---

## FILE: `sources/desktop/qtbase/tests/manual/examples/qpa/qrasterwindow/main.cpp`

**Purpose**
Implements a manual rendering demo using `QRasterWindow` + `QPainter`, showing animated transformed triangle drawing with a timer-driven repaint loop.

**Important symbols/configuration**
- `painterPathForTriangle()`: returns a normalized triangle `QPainterPath` in NDC-like coordinates (`[-1,1]`).
- `class PaintedWindow : public QRasterWindow`:
  - `m_view.lookAt(...)`: camera setup.
  - `m_timer.setInterval(16)` + `timeout -> update()`: ~60 FPS redraw trigger.
  - `paintEvent(...)`:
    - clears background gray.
    - applies `m_window_matrix` (viewport mapping).
    - computes `mvp = m_projection * m_view * m_model`.
    - `p.fillPath(..., m_brush)` then rotates model by 1 degree/frame about Y.
  - `resizeEvent(...)`:
    - rebuilds window transform (center + Y flip).
    - rebuilds perspective projection (`45°`, aspect `width/height`, near/far `0.1/100`).
    - rebuilds red->green gradient brush.
- `main(...)`: `QGuiApplication`, create/show window, enter event loop.
- `#include "main.moc"`: required for `Q_OBJECT` in single TU.

**Dependencies**
- Qt GUI classes: `QRasterWindow`, `QPainter`, `QPainterPath`, `QMatrix4x4`, `QBrush`, `QLinearGradient`, `QTimer`
- Qt Core/event system for signal-slot and app loop.

**Integration role**
Acts as a manual visual test/example under `tests/manual/examples/qpa`, demonstrating raster-window painting and transform composition behavior.

**Risks**
- Aspect ratio uses `width()/height()` without explicit zero-height guard; resize edge cases could produce invalid ratio.
- Continuous timer redraw can consume CPU/GPU in unattended runs.
- `QMatrix4x4 -> QTransform` conversion may lose intent if matrix becomes non-representable in 2D transform expectations.

**Study notes**
- Good reference for combining 3D-style matrix math with 2D painter pipeline.
- Shows canonical `QRasterWindow` lifecycle: `create()`, `show()`, `paintEvent`, `resizeEvent`.
- Demonstrates timer-driven animation without Qt Quick/OpenGL.

---

## FILE: `sources/desktop/qtbase/tests/manual/examples/qpa/qrasterwindow/qrasterwindow.pro`

**Purpose**
Legacy qmake project definition for the same example.

**Important symbols/configuration**
- `SOURCES += main.cpp`
- `target.path = $$[QT_INSTALL_EXAMPLES]/qpa/qrasterwindow`
- `INSTALLS += target`

**Dependencies**
- qmake build system and Qt installation exposing `QT_INSTALL_EXAMPLES`.

**Integration role**
Provides backward-compatible build/install path for environments still using qmake, parallel to the CMake definition.

**Risks**
- Possible drift versus CMake config over time (install paths/features can diverge if only one file is maintained).
- Minimal metadata; relies on qmake defaults and existing Qt mkspec behavior.

**Study notes**
- Useful for migration comparison: qmake install vars vs CMake `INSTALL_EXAMPLESDIR` flow.
- Confirms this example intentionally supports both build systems.

