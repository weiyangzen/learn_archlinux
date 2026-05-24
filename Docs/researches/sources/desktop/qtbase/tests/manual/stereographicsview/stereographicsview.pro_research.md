# Research: sources/desktop/qtbase/tests/manual/stereographicsview/stereographicsview.pro

Source group: `group-017325-bf92a4e8f62d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/stereographicsview/CMakeLists.txt`
- **Purpose**: Defines the `stereographicsview` manual test executable in Qt’s CMake flow.
- **Important symbols/config**: `set(CMAKE_AUTOUIC ON)`, `qt_internal_add_manual_test(stereographicsview ...)`, module tags `GUI`, source list, and private/public Qt library linkage.
- **Dependencies**: `Qt::OpenGL`, `Qt::OpenGLWidgets`, `Qt::Widgets`, plus private APIs (`CorePrivate`, `GuiPrivate`, `WidgetsPrivate`).
- **Integration role**: Build-system entrypoint for this test app under `qtbase/tests/manual`.
- **Risks**: Private Qt modules can break across Qt internal refactors; this test is not a stable public-API example.
- **Study notes**: Compare with the `.pro` file for parity; this CMake target is likely the canonical path in Qt 6 builds.

### `sources/desktop/qtbase/tests/manual/stereographicsview/main.cpp`
- **Purpose**: App bootstrap; configures default OpenGL surface format and launches `MainWindow`.
- **Important symbols/config**: `QSurfaceFormat` depth=24, stencil=8, samples=16, `setStereo(true)`, `QSurfaceFormat::setDefaultFormat(format)`.
- **Dependencies**: `QApplication`, `QSurfaceFormat`, `MainWindow`.
- **Integration role**: Ensures stereo-capable context request is global before any GL widget creation.
- **Risks**: Stereo and 16x MSAA may be unsupported on some drivers/hardware, causing fallback behavior or context creation issues.
- **Study notes**: `#include "main.moc"` is unusual here (no local `Q_OBJECT` type); likely harmless in Qt’s build system but worth verifying in non-Qt-internal builds.

### `sources/desktop/qtbase/tests/manual/stereographicsview/mainwindow.cpp`
- **Purpose**: Constructs UI behavior: stereo-enabled `QGraphicsView` scene, interactive ellipse controls, and screenshot actions for left/right buffers.
- **Important symbols/config**: `setViewport(new QOpenGLWidget)`, `FullViewportUpdate`, scene creation, `m_ellipse`, slider-driven resize, menu actions calling `graphicsView->saveImage(...)`.
- **Dependencies**: UI form (`ui_mainwindow.h`), `MyGraphicsView`, Qt Widgets (`QPushButton`, `QSlider`, `QLabel`), `QRandomGenerator`, `QOpenGLWidget`.
- **Integration role**: Bridges 2D `QGraphicsScene` UI content with custom GL stereo rendering in the view background.
- **Risks**: Uses lambda captures by reference (`[&]`) in constructor scope; safe in this case because used members outlive callbacks, but fragile style if locals are later added/captured unintentionally.
- **Study notes**: Good place to observe interaction between QWidget-based scene items and GL background drawing in a stereo context.

### `sources/desktop/qtbase/tests/manual/stereographicsview/mainwindow.h`
- **Purpose**: Declares `MainWindow` owner of generated UI and a small set of runtime scene controls.
- **Important symbols/config**: `Q_OBJECT`, members `QGraphicsEllipseItem *m_ellipse`, `QLabel *m_label`, `Ui::MainWindow *ui`.
- **Dependencies**: `QMainWindow`, forward-declared Qt graphics/widget types, generated `Ui::MainWindow`.
- **Integration role**: Interface boundary between `.ui`-generated structure and imperative setup logic in `mainwindow.cpp`.
- **Risks**: Raw pointers rely on Qt parent/scene ownership conventions; correctness depends on those lifetimes.
- **Study notes**: Minimal stateful controller; most widgets are scene-owned rather than member-owned.

### `sources/desktop/qtbase/tests/manual/stereographicsview/mainwindow.ui`
- **Purpose**: Designer-defined layout: main `MyGraphicsView` area plus side frame with descriptive label.
- **Important symbols/config**: Custom widget registration (`MyGraphicsView` extends `QGraphicsView`, header `mygraphicsview.h`), horizontal split layout, menu/status bar scaffolding.
- **Dependencies**: Qt Designer XML schema (`ui version 4.0`), runtime `uic` generation, custom class availability at compile time.
- **Integration role**: Supplies structural UI that `mainwindow.cpp` enriches with scene items and menu actions.
- **Risks**: Geometry assumptions in code (e.g., centering by `rect.width()/2`) may not adapt ideally to dynamic resizing/layout changes.
- **Study notes**: The right-side frame is mostly static instructional chrome; interactive controls are injected into the scene, not this frame.

### `sources/desktop/qtbase/tests/manual/stereographicsview/mygraphicsview.cpp`
- **Purpose**: Implements custom `QGraphicsView` background rendering using raw OpenGL, including stereo left/right offset rendering and framebuffer capture.
- **Important symbols/config**:
  - External symbol: `qt_gl_read_framebuffer(...)` (`Q_OPENGL_EXPORT`).
  - Lifecycle: `init()`, `initShaders()`, `initCube()`, `draw(...)`, `resize(...)`.
  - Rendering: simple shader (`a_position`, `u_mvp`), cube vertex/index buffers, `glDrawElements(GL_TRIANGLE_STRIP, 34, ...)`.
  - Stereo behavior: X-translation differs by `TargetBuffer` (left `-2.0`, right `2.0`), menu-triggered save to PNG.
- **Dependencies**: `QOpenGLFunctions`, `QOpenGLWidget`, `QOpenGLShaderProgram`, `QOpenGLBuffer`, `QMatrix4x4`, Qt dialog and painting APIs.
- **Integration role**: Core technical test surface validating stereo buffer rendering path inside a `QGraphicsView` + `QOpenGLWidget` viewport setup.
- **Risks**:
  - Calls internal Qt GL helper (`qt_gl_read_framebuffer`) rather than public API.
  - `zNear = 0.0` in perspective projection is mathematically problematic for depth precision and atypical for perspective matrices.
  - Uses `static_cast<QOpenGLWidget*>(viewport())`; assumes viewport type is always as configured by `MainWindow`.
- **Study notes**: This file is the key for understanding Qt’s mixed painter/native GL flow (`beginNativePainting`/`endNativePainting`) in stereo scenarios.

### `sources/desktop/qtbase/tests/manual/stereographicsview/mygraphicsview.h`
- **Purpose**: Declares GL-capable custom `QGraphicsView` with stereo capture entrypoint.
- **Important symbols/config**: Inheritance from `QGraphicsView` + protected `QOpenGLFunctions`; methods `saveImage`, `drawBackground` override, internal GL init/render helpers; members for shader, projection, VBO/IBO, and yaw animation state.
- **Dependencies**: OpenGL-related Qt headers and `QOpenGLWidget::TargetBuffer`.
- **Integration role**: API consumed by UI (`mainwindow.ui` custom widget + `mainwindow.cpp` screenshot actions).
- **Risks**: No explicit destructor for GL resource teardown; relies on Qt object/member destruction behavior and active context assumptions.
- **Study notes**: Encapsulation is clean: external callers only need `saveImage(...)`; rendering internals remain private.

### `sources/desktop/qtbase/tests/manual/stereographicsview/stereographicsview.pro`
- **Purpose**: qmake build definition for the same manual test (legacy/alternate build system).
- **Important symbols/config**: `QT += widgets widgets-private gui-private core-private`, `TARGET`, `TEMPLATE = app`, and source list.
- **Dependencies**: qmake toolchain plus same Qt private modules as CMake path.
- **Integration role**: Maintains compatibility for qmake-based builds/tests.
- **Risks**:
  - `HEADERS += openglwidget.h` appears inconsistent with provided sources (file not listed elsewhere), suggesting stale or mismatched project metadata.
  - Source list includes headers/UI under `SOURCES`, which is atypical style though often tolerated in qmake projects.
- **Study notes**: Check divergence between `.pro` and CMake when diagnosing build issues; CMake likely reflects current intended configuration.

