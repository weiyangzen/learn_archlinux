# Research: sources/desktop/qtbase/tests/manual/qopenglwidget/openglwidget/openglwidget.pro

Source group: `group-017249-c5f9bb537f22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/openglwidget/CMakeLists.txt`
- **Purpose**: Defines the `openglwidget` manual test target using Qt’s internal CMake helper for manual test binaries.
- **Important symbols/config**: `qt_internal_add_manual_test(openglwidget ...)`, `NO_PCH_SOURCES main.cpp` (required because `main.cpp` undefines `QT_NO_FOREACH`), links both public and private Qt modules.
- **Dependencies**: `Qt::Gui`, `Qt::Widgets`, `Qt::OpenGL`, `Qt::OpenGLWidgets`, plus private APIs (`Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::WidgetsPrivate`).
- **Integration role**: Build-system entry for Qt6/CMake-based test execution; ensures this manual repro tool is compiled with private internals enabled.
- **Risks**: Private module linkage is unstable across Qt internals; portability/ABI expectations are weaker than public API-only targets.
- **Study notes**: Compare with `.pro` file to see dual build-system maintenance (qmake + CMake) during transition.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/openglwidget/main.cpp`
- **Purpose**: Manual scenario harness for stress-testing `QOpenGLWidget` behavior in complex widget hierarchies (MDI, tabs, scroll area, nested GL widgets, hide/show, native window promotion).
- **Important symbols/config**:  
  - `Tools` helper (`turnNative()`, `hideShowAllGL()`, `dumpWidget()`), emits `aboutToShowGLWidgets`.
  - `TabWidgetResetter` resets tab index before re-showing GL widgets.
  - CLI flags: `--sharecontext`, `--multisample`, `--coreprofile`.
  - Uses `QCoreApplication::setAttribute(Qt::AA_ShareOpenGLContexts)` before app construction.
- **Dependencies**: Broad Qt Widgets stack (`QMainWindow`, `QMdiArea`, `QScrollArea`, `QTabWidget`, etc.), `QSurfaceFormat`, private include `<private/qwindow_p.h>`, and the local `OpenGLWidget`.
- **Integration role**: Acts as interactive/manual diagnostic app to reproduce rendering/compositing/context issues not easily covered in automated tests.
- **Risks**:  
  - Legacy `Q_FOREACH` dependency (`#undef QT_NO_FOREACH`) indicates non-modernized iteration style.
  - Direct native promotion via `winId()` can alter backing-store/composition behavior and may mask issue root causes.
  - Manual-test nature means no assertion-based pass/fail safety.
- **Study notes**: Key behavior toggles are runtime menu actions and CLI flags; observe widget tree dumps and GL format logs to correlate platform-specific failures.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/openglwidget/openglwidget.cpp`
- **Purpose**: Implements a simple rotating-triangle `QOpenGLWidget` renderer used by the manual harness, with optional timer-driven or continuous repaint.
- **Important symbols/config**:  
  - `OpenGLWidgetPrivate` manages GL program state and render loop fields (`m_program`, `m_frame`, `m_interval`, `m_rotAxis`, `clearColor`).
  - Shader sources are inline GLSL strings (`vertexShaderSource`, `fragmentShaderSource`).
  - `render()` sets viewport using `devicePixelRatio()`, clears, applies perspective/rotation transform, draws one triangle.
  - `if (m_interval <= 0) q->update();` enables continuous rendering.
- **Dependencies**: `QOpenGLWidget`, `QOpenGLFunctions`, `QOpenGLShaderProgram`, `QMatrix4x4`, `QTimer`; includes some private/platform headers (`qwidget_p.h`, `qplatformwindow.h`) though not visibly used in core render path.
- **Integration role**: Provides deterministic, lightweight GL workload for embedding into different widget/container situations in `main.cpp`.
- **Risks**:  
  - Attribute array enable/disable uses hardcoded indices `0/1` while pointers use queried locations (`m_posAttr`, `m_colAttr`); mismatch risk if shader locations differ.
  - Shader compile/link status is not checked; failures may be silent until rendering anomalies.
  - Uses legacy attribute/varying GLSL style; compatibility may vary with strict core contexts.
- **Study notes**: Good file to inspect when diagnosing HiDPI viewport handling, repaint pacing differences (timer vs self-update), and context/profile sensitivity.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/openglwidget/openglwidget.h`
- **Purpose**: Declares `OpenGLWidget` test widget class and its minimal public API.
- **Important symbols/config**: `OpenGLWidget(int interval, const QVector3D &rotAxis, QWidget *parent)`, GL lifecycle overrides (`initializeGL`, `resizeGL`, `paintGL`), `setClearColor`, private d-pointer (`QScopedPointer<OpenGLWidgetPrivate>`).
- **Dependencies**: `QOpenGLWidget`, `QVector3D`, Qt object model (`Q_OBJECT`).
- **Integration role**: Interface consumed by `main.cpp` to instantiate varied render widgets with different timing/rotation/clear-color settings.
- **Risks**: Lifecycle override methods are not marked `override` (style/safety issue; compile-time signature mismatch protection reduced).
- **Study notes**: Header is intentionally thin; most behavior and potential defects are in `openglwidget.cpp`.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/openglwidget/openglwidget.pro`
- **Purpose**: qmake project definition for building the same manual test app in non-CMake flows.
- **Important symbols/config**: `QT += widgets widgets-private gui-private core-private`, `TARGET = openglwidget`, `TEMPLATE = app`, source/header lists.
- **Dependencies**: Public + private Qt modules mirroring CMake target intent.
- **Integration role**: Legacy/parallel build-system support, likely for developers still using qmake-based workflows.
- **Risks**: Dual build metadata (`.pro` + `CMakeLists.txt`) can drift, causing inconsistent dependency/link behavior between build systems.
- **Study notes**: Validate module parity with CMake when debugging “builds in one system but not the other” issues.

