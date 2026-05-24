# Research: sources/desktop/qtbase/examples/opengl/stereoqopenglwidget/stereoqopenglwidget.pro

Source group: `group-013549-451013515e9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/opengl/stereoqopenglwidget/CMakeLists.txt`
- **Purpose**: Defines the CMake build/install/deploy pipeline for the `stereoqopenglwidget` Qt example executable.
- **Important symbols/config**:
  - `CMAKE_AUTOMOC ON`: enables Qt meta-object code generation automatically.
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui OpenGL OpenGLWidgets Widgets)`: hard dependency set for app, OpenGL, and widget stack.
  - `qt_add_executable(...)`: compiles `main`, `mainwindow`, `glwidget`.
  - Target properties `WIN32_EXECUTABLE` and `MACOSX_BUNDLE`: platform packaging behavior.
  - `qt_generate_deploy_app_script(... NO_UNSUPPORTED_PLATFORM_ERROR)`: generates deploy script without hard-failing unsupported platforms.
- **Dependencies**: Qt6 modules (`Core`, `Gui`, `OpenGL`, `OpenGLWidgets`, `Widgets`) and CMake >= 3.16.
- **Integration role**: Primary Qt6/CMake build entry; parallel to `.pro` for qmake compatibility.
- **Risks**:
  - Assumes Qt6 API/build system; not directly usable with Qt5.
  - Deploy script behavior can vary by platform/toolchain.
- **Study notes**: Good reference for minimal Qt OpenGLWidgets app packaging + deploy-script integration.

### `sources/desktop/qtbase/examples/opengl/stereoqopenglwidget/glwidget.cpp`
- **Purpose**: Implements stereoscopic OpenGL rendering, geometry generation, resource lifecycle, and framebuffer export.
- **Important symbols/config**:
  - `saveImage(TargetBuffer)`: captures left/right stereo framebuffer via `grabFramebuffer(targetBuffer)`.
  - `initializeGL()`: creates/compiles shaders, links `QOpenGLShaderProgram`, uploads interleaved vertex+normal data to `QOpenGLBuffer`.
  - Shader interface: attributes `vertex`, `normal`; uniform `matrix`; simple directional lighting.
  - `paintGL()`: per-buffer render path using `currentTargetBuffer()`; translates model left/right to show stereo disparity.
  - `createGeometry()/quad()/extrude()`: procedural mesh generation for extruded 2D shape and ring sectors.
  - `reset()`: explicit GL cleanup + disconnect `aboutToBeDestroyed` watcher.
- **Dependencies**: `QOpenGLWidget`, `QOpenGLFunctions`, shader and buffer classes, Qt math/container types, GL state calls (`glEnable`, `glDrawArrays`, etc.).
- **Integration role**: Core rendering engine used by `MainWindow`; demonstrates stereo buffer-aware drawing and screenshot capture.
- **Risks**:
  - Calls `update()` every frame in `paintGL()`, causing continuous redraw (high CPU/GPU usage by design).
  - No shader compile/link error checks in sample path.
  - Uses compatibility-style shader keywords (`attribute`, `varying`, `gl_FragColor`), which may constrain modern core-profile portability depending on Qt/driver mediation.
  - `qFatal` on failed framebuffer grab is abrupt for production UX.
- **Study notes**: Key example of stereo-specific branch logic inside a single `paintGL()` pass and context-destruction-safe GL resource teardown.

### `sources/desktop/qtbase/examples/opengl/stereoqopenglwidget/glwidget.h`
- **Purpose**: Declares `GLWidget`, the OpenGL widget responsible for rendering and capture.
- **Important symbols/config**:
  - Inheritance: `QOpenGLWidget` + `protected QOpenGLFunctions`.
  - Public API: constructor with background color; `saveImage(TargetBuffer)`.
  - Overridden hooks: `initializeGL()`, `paintGL()`.
  - Private helpers: geometry builders (`createGeometry`, `quad`, `extrude`) and `reset()`.
  - State members: shader pointers, `QOpenGLShaderProgram`, VBO, attribute/uniform locations, generated vertex/normal arrays, context watch connection.
- **Dependencies**: Qt GUI/OpenGL headers and forward declarations for shader/program/texture classes.
- **Integration role**: Interface boundary between window-level UI and rendering internals.
- **Risks**:
  - Raw owning pointers (`m_vshader`, `m_fshader`, `m_program`) rely on manual cleanup correctness.
  - Several includes appear unused here (`QElapsedTimer`, `QPushButton`), potentially historical residue.
- **Study notes**: Header clearly separates render lifecycle hooks from geometry construction utilities.

### `sources/desktop/qtbase/examples/opengl/stereoqopenglwidget/main.cpp`
- **Purpose**: Application bootstrap; configures global surface format and launches main window.
- **Important symbols/config**:
  - `QSurfaceFormat format` with depth/stencil sizes.
  - `format.setStereo(true)`: enables stereo buffers request.
  - `QSurfaceFormat::setDefaultFormat(format)`: applies before widget/context creation.
  - Sets app metadata (`name`, `organization`, `version`).
- **Dependencies**: `QApplication`, `QSurfaceFormat`, `MainWindow`.
- **Integration role**: Critical stereo enablement point; without this, `GLWidget` stereo buffer behavior won’t activate.
- **Risks**:
  - Stereo support is hardware/driver/platform dependent; request may be ignored silently by backend.
- **Study notes**: Ordering matters: default format must be set before constructing OpenGL widgets.

### `sources/desktop/qtbase/examples/opengl/stereoqopenglwidget/mainwindow.cpp`
- **Purpose**: Builds top-level UI shell around `GLWidget` and exposes screenshot actions.
- **Important symbols/config**:
  - Creates `GLWidget` as central widget with dark blue background (`qRgb(20,20,50)`).
  - `Screenshot` menu actions invoke `saveImage()` for `LeftBuffer` and `RightBuffer`.
  - `Help` menu includes `About Qt`.
- **Dependencies**: `QMainWindow`/menu system, `QApplication`, `GLWidget`.
- **Integration role**: Connects user actions to stereo capture API and hosts rendering surface.
- **Risks**:
  - Uses raw pointer local variable, but ownership is transferred to Qt parent (`setCentralWidget`), so lifecycle depends on QObject tree (acceptable in Qt idiom).
- **Study notes**: Minimal example of wiring `QOpenGLWidget::TargetBuffer` choices into UI actions.

### `sources/desktop/qtbase/examples/opengl/stereoqopenglwidget/mainwindow.h`
- **Purpose**: Declares minimal `MainWindow` class.
- **Important symbols/config**:
  - `MainWindow : public QMainWindow` with only constructor.
  - `Q_OBJECT` present for Qt meta-object support.
- **Dependencies**: `QMainWindow`; includes for `QTimer`/`QGridLayout` are present but not used in shown code.
- **Integration role**: UI container declaration consumed by `main.cpp`.
- **Risks**:
  - Extra unused includes may increase compile overhead slightly and indicate stale edits.
- **Study notes**: Intentionally lightweight wrapper around central OpenGL widget composition.

### `sources/desktop/qtbase/examples/opengl/stereoqopenglwidget/stereoqopenglwidget.pro`
- **Purpose**: qmake project definition for the same example (legacy/alternative to CMake).
- **Important symbols/config**:
  - `QT += widgets opengl openglwidgets`: module requirements.
  - `SOURCES`/`HEADERS`: mirrors file set from CMake target.
  - `target.path = $$[QT_INSTALL_EXAMPLES]/opengl/stereoqopenglwidget` and `INSTALLS += target`: install destination under Qt examples tree.
- **Dependencies**: qmake build system and corresponding Qt modules.
- **Integration role**: Maintains compatibility with qmake-based example builds/distribution.
- **Risks**:
  - Dual build-system files (`CMakeLists.txt` + `.pro`) can drift if one is updated without the other.
- **Study notes**: Useful for understanding Qt’s transitional period where examples support both CMake and qmake.

