# Research: sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/geometryengine.cpp

Source group: `group-017248-b95fe2c310ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test executable `dockedopenglwidget` and bundles shader/texture assets.
- **Important symbols/configuration:** `CMAKE_AUTOUIC ON`; `qt_internal_add_manual_test(...)`; links both public and private Qt modules; `qt_add_resources(... PREFIX "/")` exposes assets as `:/vshader.glsl`, `:/fshader.glsl`, `:/cube.png`.
- **Dependencies:** Qt Core/Gui/OpenGL/Widgets plus private APIs (`Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::WidgetsPrivate`).
- **Integration role:** Build-system entrypoint that wires C++ sources + `.ui` + runtime resources.
- **Risks:** Private Qt libs can break across Qt versions; manual test won’t be exercised by normal automated CI unless explicitly invoked.
- **Study notes:** Confirms this is a compatibility/manual validation target, not production app code.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/cube.png`
- **Purpose:** Texture atlas/image used on cube faces.
- **Important symbols/configuration:** PNG binary resource loaded via Qt resource system.
- **Dependencies:** Consumed by `QOpenGLTexture(QImage(":/cube.png").flipped())`.
- **Integration role:** Visual input for fragment sampling in the OpenGL pipeline.
- **Risks:** Binary-only here; no source metadata/comments; texture quality/layout assumptions are hardcoded in UVs in `geometryengine.cpp`.
- **Study notes:** Treat as opaque asset; UV mapping logic indicates atlas-style coordinate regions.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/fshader.glsl`
- **Purpose:** Fragment shader that samples the bound 2D texture and outputs color.
- **Important symbols/configuration:** `uniform sampler2D texture;`, `varying vec2 v_texcoord;`, `gl_FragColor = texture2D(texture, v_texcoord);`.
- **Dependencies:** Expects matching varying from vertex shader and uniform set from C++ (`program->setUniformValue("texture", 0)`).
- **Integration role:** Final pixel stage for textured cube rendering.
- **Risks:** Uses legacy GLSL constructs (`varying`, `texture2D`, `gl_FragColor`), implying compatibility profile requirements.
- **Study notes:** Shader naming must match C++ attribute/uniform lookups exactly.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/geometryengine.cpp`
- **Purpose:** Owns cube vertex/index buffers and issues indexed draw calls.
- **Important symbols/configuration:** `VertexData { QVector3D position; QVector2D texCoord; }`; 24 vertices (per-face duplication for UVs); 34 `GLushort` indices for one connected `GL_TRIANGLE_STRIP`; attribute names `a_position`, `a_texcoord`.
- **Dependencies:** `QOpenGLBuffer`, `QOpenGLFunctions`, `QOpenGLShaderProgram`; OpenGL context must be current during construction/use.
- **Integration role:** Geometry provider used by `MainWidget::paintGL()`.
- **Risks:** No checks for invalid attribute locations (`-1`); hardcoded counts/offsets rely on shader/struct consistency.
- **Study notes:** Degenerate-strip index pattern is intentional for face stitching without separate draw calls.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/geometryengine.h`
- **Purpose:** Declares geometry helper class for cube VBO/IBO lifecycle and draw.
- **Important symbols/configuration:** `GeometryEngine : protected QOpenGLFunctions`; `arrayBuf`, `indexBuf`; `drawCubeGeometry(QOpenGLShaderProgram*)`.
- **Dependencies:** Qt OpenGL module types.
- **Integration role:** Abstraction boundary between widget rendering flow and raw buffer setup.
- **Risks:** Assumes caller manages GL context validity.
- **Study notes:** Minimal API surface keeps rendering contract simple: bind program + call draw.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/main.cpp`
- **Purpose:** Qt app bootstrap.
- **Important symbols/configuration:** `QApplication`, `MainWindow`, `a.exec()`.
- **Dependencies:** Widgets event loop.
- **Integration role:** Launches manual test UI.
- **Risks:** None notable.
- **Study notes:** Standard Qt Widgets entrypoint.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/mainwidget.cpp`
- **Purpose:** Implements OpenGL widget lifecycle, interaction-driven rotation, and rendering.
- **Important symbols/configuration:** `cleanup()` tied to `QOpenGLContext::aboutToBeDestroyed`; inertia model via `QBasicTimer` (12 ms), `angularSpeed *= 0.99`; shader resource loads from `:/...`; projection via `perspective(45°, aspect, 3..7)`; enables depth test + cull face.
- **Dependencies:** `QOpenGLWidget`, `QOpenGLShaderProgram`, `QOpenGLTexture`, `GeometryEngine`, Qt input/timer APIs.
- **Integration role:** Core rendering component instantiated twice (central and docked) to exercise multi-widget/docked behavior.
- **Risks:** Shader/texture init failures only call `close()` (limited diagnostics); frame update is timer-based not delta-time-based; relies on legacy shader syntax compatibility.
- **Study notes:** Good example of explicit GL resource teardown pattern for context destruction safety.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/mainwidget.h`
- **Purpose:** Declares `MainWidget` OpenGL UI component.
- **Important symbols/configuration:** Overrides mouse/timer/GL virtuals; private slot `cleanup`; state for projection, rotation quaternion/axis, angular speed; raw owning pointers for GL resources.
- **Dependencies:** Qt OpenGL/math/event classes.
- **Integration role:** Public interface used by `MainWindow` to embed rendering surfaces.
- **Risks:** Raw pointers require strict lifecycle discipline (handled in `cleanup`, but still error-prone pattern).
- **Study notes:** `using QOpenGLWidget::QOpenGLWidget;` exposes base constructors directly.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/mainwindow.cpp`
- **Purpose:** Builds window layout with two `MainWidget` instances: one central, one docked.
- **Important symbols/configuration:** Creates `QDockWidget("OpenGL Dock")`; fixed sizes (`300x300`) on dock and docked widget; docked in `Qt::RightDockWidgetArea`.
- **Dependencies:** Ui file-generated class, `QDockWidget`, `MainWidget`.
- **Integration role:** Test harness for docked `QOpenGLWidget` behavior alongside central widget rendering.
- **Risks:** Fixed sizing reduces layout flexibility and may hide resize-related issues.
- **Study notes:** Dual-instance setup is likely the key manual-test scenario (context/resource behavior across docked widgets).

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/mainwindow.h`
- **Purpose:** Declares `MainWindow` wrapper around generated UI.
- **Important symbols/configuration:** `Ui::MainWindow *ui;` ownership.
- **Dependencies:** Qt Widgets + uic-generated header.
- **Integration role:** Connects Designer UI structure with runtime widget insertion logic.
- **Risks:** None notable beyond conventional raw `ui` pointer management.
- **Study notes:** Thin shell; most behavior is in `.cpp`.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/mainwindow.ui`
- **Purpose:** Designer-defined base `QMainWindow` layout.
- **Important symbols/configuration:** `centralwidget` with `QHBoxLayout` named `horizontalLayout`; includes menubar/statusbar.
- **Dependencies:** `CMAKE_AUTOUIC ON` generates matching `ui_mainwindow.h`.
- **Integration role:** Provides container where code inserts central `MainWidget`.
- **Risks:** Minimal static UI; runtime behavior depends on code-side widget insertion.
- **Study notes:** Empty layout in UI is intentional scaffold for programmatic OpenGL widget placement.

### `sources/desktop/qtbase/tests/manual/qopenglwidget/dockedopenglwidget/vshader.glsl`
- **Purpose:** Vertex shader applying MVP transform and forwarding texture coordinates.
- **Important symbols/configuration:** `uniform mat4 mvp_matrix;`, `attribute vec4 a_position;`, `attribute vec2 a_texcoord;`, `varying vec2 v_texcoord;`.
- **Dependencies:** C++ sets `mvp_matrix`; geometry code binds attributes by these exact names.
- **Integration role:** First stage of textured cube pipeline used by `MainWidget`.
- **Risks:** Legacy GLSL attribute/varying style may not run under strict core-profile shader expectations.
- **Study notes:** Attribute naming contract is tightly coupled to `GeometryEngine::drawCubeGeometry()`.

