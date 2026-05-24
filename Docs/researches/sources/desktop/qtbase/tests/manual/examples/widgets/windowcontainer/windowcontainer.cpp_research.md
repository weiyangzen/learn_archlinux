# Research: sources/desktop/qtbase/tests/manual/examples/widgets/windowcontainer/windowcontainer.cpp

Source group: `group-017182-3a85026e6fd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/windowcontainer/CMakeLists.txt`

**Purpose**
Build/install definition for the manual Qt Widgets example `windowcontainer`, demonstrating embedding a `QWindow`-based OpenGL surface inside a `QWidget` hierarchy.

**Important symbols/configuration**
- `project(windowcontainer LANGUAGES CXX)`: C++-only example target.
- `INSTALL_EXAMPLESDIR` / `INSTALL_EXAMPLEDIR`: install path defaults to `examples/widgets/windowcontainer`.
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui OpenGL Widgets)`: hard dependency set.
- `qt_standard_project_setup()`: applies Qt’s standard CMake defaults (moc/uic/rcc behaviors, policies).
- `qt_add_executable(windowcontainer ...)`: compiles:
  - shared OpenGL sample source (`../../opengl/openglwindow/openglwindow.cpp/.h`)
  - local `windowcontainer.cpp`.
- Target properties:
  - `WIN32_EXECUTABLE TRUE`
  - `MACOSX_BUNDLE TRUE`
- Explicit include path for reused OpenGL example header.
- Install rules for runtime/bundle/library outputs.

**Dependencies**
- Qt 6 modules: `Core`, `Gui`, `OpenGL`, `Widgets`.
- Local cross-example dependency on `openglwindow` source directory.

**Integration role**
- Bridges this widget example with reusable OpenGL window code from another example folder.
- Coexists with qmake build (`.pro`) for dual build-system support in Qt examples/tests.

**Risks**
- Relative-path coupling (`../../opengl/openglwindow/...`) is fragile to directory refactors.
- Manual examples may be less CI-enforced than autotests; build breakage can slip in during tree moves.

**Study notes**
- Compare with `.pro` to understand Qt’s migration/compat pattern (qmake + CMake side-by-side).
- Note that OpenGL window logic is intentionally shared rather than duplicated.

---

### FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/windowcontainer/windowcontainer.cpp`

**Purpose**
Manual interactive demo of `QWidget::createWindowContainer()` embedding a custom `OpenGLWindow` (`QWindow`-derived) into a widgets layout, while testing focus, keyboard, and mouse-event behavior across widget/window boundaries.

**Important symbols/configuration**
- `class Window : public OpenGLWindow`:
  - Overrides `render(QPainter*)` to draw:
    - gradient background,
    - descriptive text,
    - magnified pressed key glyph (`m_key`),
    - focus status text,
    - mouse-drawn polyline (`m_polygon`).
  - Input handlers:
    - `mousePress/Move/ReleaseEvent` collect polygon points while dragging.
    - `focusIn/OutEvent` toggle `m_focus`; clear drawing on focus loss.
    - `keyPress/ReleaseEvent` show currently pressed key.
  - Uses `renderLater()` after state changes (asynchronous redraw trigger from base class).
- `main(...)`:
  - Creates `QApplication`, root `QWidget`, and `QHBoxLayout`.
  - Instantiates `Window` and wraps it with `QWidget::createWindowContainer(window)`.
  - Container tuning: min/max size, expanding policy, `Qt::StrongFocus`.
  - Layout: `QLineEdit` + container + `QLineEdit` (label text says “A QLabel” but widget is `QLineEdit`).

**Dependencies**
- Local header `openglwindow.h` (from sibling example).
- Qt types from Widgets/Gui/Core (`QApplication`, `QWidget`, `QPainter`, events, layout, etc.).
- MOC required due to `Q_OBJECT` (`#include "windowcontainer.moc"`).

**Integration role**
- Serves as a manual regression/probing sample for:
  - input routing into embedded `QWindow`,
  - focus handoff between classic widgets and window container,
  - rendering behavior in mixed widget/window scene.

**Risks**
- It is a manual example, not an automated assertion-based test; behavioral regressions may go unnoticed.
- Event-order/focus behavior can vary by platform/windowing backend.
- Lifetime is heap-based without explicit deletes; relies on Qt object ownership and process teardown.
- Minor demo inconsistency: `"A QLabel"` text in a `QLineEdit` could confuse readers.

**Study notes**
- Track `renderLater()` semantics in `OpenGLWindow` implementation to understand redraw timing.
- Useful file for debugging focus/input bugs involving `createWindowContainer()`.
- Observe how strong focus policy on the container affects keyboard capture.

---

### FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/windowcontainer/windowcontainer.pro`

**Purpose**
qmake build file for the same manual `windowcontainer` example (legacy/compat build path).

**Important symbols/configuration**
- `SOURCES = windowcontainer.cpp`
- `QT += widgets`
- Install target:
  - `target.path = $$[QT_INSTALL_EXAMPLES]/widgets/windowcontainer`
  - `INSTALLS += target`
- `include(../../opengl/openglwindow/openglwindow.pri)` pulls shared OpenGL window source/config.

**Dependencies**
- qmake project infrastructure.
- Qt Widgets module.
- Shared `openglwindow.pri` from neighboring example.

**Integration role**
- Mirrors CMake target behavior for environments/tooling still using qmake.
- Keeps example consumable across Qt build ecosystems.

**Risks**
- Dual build-system files can drift (CMake vs qmake module/source mismatch).
- Same relative-path fragility as CMake variant.

**Study notes**
- Compare included `.pri` with CMake source list to verify parity.
- Good reference for how Qt examples historically modularized shared example code in qmake.

