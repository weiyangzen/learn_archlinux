# Research: sources/desktop/qtbase/examples/opengl/textures/CMakeLists.txt

Source group: `group-013550-0e0e7973c120`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/opengl/textures/CMakeLists.txt`
- **Purpose**: CMake build/deploy definition for the Qt OpenGL `textures` example.
- **Important symbols/config**: `find_package(Qt6 ... Core Gui OpenGL OpenGLWidgets Widgets)`, `qt_add_executable(textures ...)`, `qt6_add_resources(... PREFIX "/")`, `qt_generate_deploy_app_script(...)`.
- **Dependencies**: Qt 6 modules above; CMake >= 3.16; image assets `images/side1.png` ... `side6.png`.
- **Integration role**: Wires source files + embedded resources into runnable desktop app and install/deploy targets.
- **Risks**: Resource list must stay in sync with runtime `:/images/side%1.png`; deploy script behavior varies by platform (`NO_UNSUPPORTED_PLATFORM_ERROR` suppresses hard failure).
- **Study notes**: Shows modern Qt6 CMake flow and coexists with legacy qmake (`textures.pro`) for compatibility.

### `sources/desktop/qtbase/examples/opengl/textures/glwidget.cpp`
- **Purpose**: Implements OpenGL rendering widget: textured cube faces, interaction, and GL lifecycle.
- **Important symbols/config**: `initializeGL`, `paintGL`, `resizeGL`, `makeObject`, shader source strings, `PROGRAM_VERTEX_ATTRIBUTE=0`, `PROGRAM_TEXCOORD_ATTRIBUTE=1`, `QOpenGLBuffer vbo`, `QOpenGLTexture* textures[6]`.
- **Dependencies**: `QOpenGLWidget` context lifecycle, `QOpenGLFunctions`, `QOpenGLShaderProgram`, `QOpenGLTexture`, Qt resource system (`:/images/...`), mouse events.
- **Integration role**: Core renderer used by `Window`; emits `clicked()` to drive focus/rotation target selection.
- **Risks**: No shader compile/link error checks; raw pointer ownership/manual delete; legacy GLSL (`attribute/varying`, `texture2D`) may be profile-sensitive on stricter core contexts.
- **Study notes**: Vertex data packs position+UV (stride 5 floats); each face drawn as `GL_TRIANGLE_FAN` with per-face texture bind.

### `sources/desktop/qtbase/examples/opengl/textures/glwidget.h`
- **Purpose**: Declares rendering widget API/state and GL/event overrides.
- **Important symbols/config**: `class GLWidget : public QOpenGLWidget, protected QOpenGLFunctions`, signal `clicked()`, slots via methods `rotateBy`, `setClearColor`, state `xRot/yRot/zRot`, `textures[6]`, `program`, `vbo`.
- **Dependencies**: Qt Widgets/OpenGL classes and event system.
- **Integration role**: Contract consumed by `Window` for creating grid, setting colors, rotating, and click selection.
- **Risks**: Copy/move disabled implicitly by QObject, but raw members mean lifecycle correctness depends on GL context availability in destructor.
- **Study notes**: Uses `QT_FORWARD_DECLARE_CLASS` to keep header light.

### `sources/desktop/qtbase/examples/opengl/textures/main.cpp`
- **Purpose**: App entry point and default surface format setup.
- **Important symbols/config**: `QApplication`, `QSurfaceFormat format; format.setDepthBufferSize(24); QSurfaceFormat::setDefaultFormat(format);`.
- **Dependencies**: Qt Widgets application runtime.
- **Integration role**: Ensures depth buffer availability before creating `Window`/`GLWidget`, then runs event loop.
- **Risks**: Minimal format config only; no explicit GL version/profile request may yield backend-specific behavior.
- **Study notes**: Correct ordering: set default format before widget creation.

### `sources/desktop/qtbase/examples/opengl/textures/textures.pro`
- **Purpose**: Legacy qmake project file for same example.
- **Important symbols/config**: `HEADERS`, `SOURCES`, `RESOURCES = textures.qrc`, `QT += widgets opengl openglwidgets`, install target path under Qt examples.
- **Dependencies**: qmake + Qt modules/resources.
- **Integration role**: Alternative build system path parallel to CMake.
- **Risks**: Duplication with CMake can drift (file/module/resource mismatches).
- **Study notes**: Useful for historical Qt build compatibility and older toolchains.

### `sources/desktop/qtbase/examples/opengl/textures/textures.qrc`
- **Purpose**: Qt resource collection embedding six texture images.
- **Important symbols/config**: `<qresource>` entries `images/side1.png` ... `side6.png`.
- **Dependencies**: Qt resource compiler; consumers using `:/images/...` paths.
- **Integration role**: Provides runtime texture assets without filesystem dependency.
- **Risks**: Missing/renamed files break texture loading silently unless checked elsewhere.
- **Study notes**: Default prefix maps files to `:/images/...`, matching `glwidget.cpp` lookup.

### `sources/desktop/qtbase/examples/opengl/textures/window.cpp`
- **Purpose**: Builds UI container with multiple GL widgets and animation timer.
- **Important symbols/config**: 2x3 grid loop, HSV-derived `clearColor`, initial `rotateBy(+42*16, +42*16, -21*16)`, `QTimer` at 20 ms, slots `setCurrentGlWidget`, `rotateOneStep`.
- **Dependencies**: Qt Widgets (`QGridLayout`, `QTimer`, signal/slot), `GLWidget`.
- **Integration role**: Orchestrates multiple render views; click chooses active widget for continuous rotation.
- **Risks**: `sender()` cast assumes signal origin is `GLWidget`; timer-driven updates may consume CPU/GPU continuously.
- **Study notes**: Demonstrates Qt signal-slot pattern with per-widget interaction state.

### `sources/desktop/qtbase/examples/opengl/textures/window.h`
- **Purpose**: Declares top-level window managing GL widget grid and rotation control.
- **Important symbols/config**: `enum { NumRows = 2, NumColumns = 3 }`, `GLWidget *glWidgets[NumRows][NumColumns]`, `GLWidget *currentGlWidget`, private slots.
- **Dependencies**: `QWidget`, forward-declared `GLWidget`.
- **Integration role**: Structural owner/controller for the demo’s multi-widget behavior.
- **Risks**: Raw pointers rely on Qt parent-child ownership from layout insertion; `currentGlWidget` must track valid object lifetime.
- **Study notes**: Small controller class; behavior mostly implemented in constructor + two slots.

