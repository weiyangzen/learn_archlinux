# Research: sources/desktop/qtbase/examples/opengl/cube/geometryengine.cpp

Source group: `group-013542-e1aec7bdefa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/CMakeLists.txt`
- **Purpose:** CMake build/deploy definition for the Qt OpenGL cube example (`cube` executable).
- **Important symbols/configuration:** `find_package(Qt6 ... Core Gui OpenGL OpenGLWidgets Widgets)`, `qt_add_executable(...)`, platform app flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), embedded resources via `qt6_add_resources` for shaders and texture, deploy script via `qt_generate_deploy_app_script`.
- **Dependencies:** Qt6 modules above; shader files `fshader.glsl`, `vshader.glsl`; texture `cube.png`.
- **Integration role:** Entry point for Qt6/CMake workflow; wires code + resources + install/deploy.
- **Risks:** Resource registration duplicated conceptually with `.qrc` files (used by qmake flow), so edits must stay consistent across build systems; deploy behavior depends on platform support.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/cube.png`
- **Purpose:** Texture asset mapped onto cube faces.
- **Important symbols/configuration:** Binary PNG (content not human-readable in provided dump); referenced as `:/cube.png`.
- **Dependencies:** Loaded by `QOpenGLTexture(QImage(":/cube.png").flipped())`.
- **Integration role:** Visual appearance source for fragment shader sampling.
- **Risks:** If image layout changes, hardcoded UVs in `geometryengine.cpp` (0.0/0.33/0.66/1.0 grid) can produce incorrect face mapping.
- **Study notes:** Treat as texture-atlas-coupled data, not an interchangeable image.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/cube.pro`
- **Purpose:** qmake project file for same sample.
- **Important symbols/configuration:** `QT += core gui widgets opengl openglwidgets`, `TEMPLATE = app`, source/header/resource lists, install path `$$[QT_INSTALL_EXAMPLES]/opengl/cube`.
- **Dependencies:** Mirrors C++/resource files used by CMake flow.
- **Integration role:** Legacy/alternate build path (qmake) maintained alongside CMake.
- **Risks:** Dual build metadata (`.pro` + `CMakeLists.txt`) can drift if file lists or module requirements change in only one place.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/fshader.glsl`
- **Purpose:** Fragment shader that outputs textured color.
- **Important symbols/configuration:** `uniform sampler2D texture`, `varying vec2 v_texcoord`, `gl_FragColor = texture2D(texture, v_texcoord)`, ES precision qualifiers under `GL_ES`.
- **Dependencies:** Expects varying from vertex shader and texture bound to uniform `"texture"` by `MainWidget::paintGL`.
- **Integration role:** Final pixel color stage in shader pipeline.
- **Risks:** Uses legacy GLSL constructs (`varying`, `texture2D`, `gl_FragColor`) that may fail on strict modern core-profile contexts without compatibility translation.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/geometryengine.cpp`
- **Purpose:** Owns OpenGL buffers and uploads/draws cube mesh data.
- **Important symbols/configuration:** `VertexData { QVector3D position; QVector2D texCoord; }`; `arrayBuf` + `indexBuf`; 24 duplicated vertices for per-face UVs; 34 `GLushort` indices as connected triangle strips; attribute names `"a_position"` and `"a_texcoord"`; `glDrawElements(GL_TRIANGLE_STRIP, 34, ...)`.
- **Dependencies:** `QOpenGLFunctions`, `QOpenGLBuffer`, `QOpenGLShaderProgram`; attribute names must match `vshader.glsl`.
- **Integration role:** Geometry backend invoked from `MainWidget::paintGL`.
- **Risks:** Hardcoded counts/layout; any change to `VertexData` or shader attribute names must be synchronized; strip-degenerate index pattern is fragile to manual edits.
- **Study notes:** UVs imply atlas-based mapping, tightly coupled to `cube.png`.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/geometryengine.h`
- **Purpose:** Declares mesh helper class and GPU buffer members.
- **Important symbols/configuration:** `class GeometryEngine : protected QOpenGLFunctions`; public `drawCubeGeometry(QOpenGLShaderProgram*)`; private `initCubeGeometry()`; members `QOpenGLBuffer arrayBuf/indexBuf`.
- **Dependencies:** Qt OpenGL abstractions and shader program interface.
- **Integration role:** Contract used by `MainWidget` for rendering geometry.
- **Risks:** Raw ownership is external (caller allocates/deletes object), so lifecycle must stay context-safe.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/main.cpp`
- **Purpose:** Application bootstrap and OpenGL capability fallback.
- **Important symbols/configuration:** Creates `QApplication`; sets default `QSurfaceFormat` with `depthBufferSize=24`; `QT_NO_OPENGL` conditional path shows `QLabel` fallback.
- **Dependencies:** `MainWidget` (when OpenGL available), Qt Widgets app runtime.
- **Integration role:** Initializes global GL format before widget creation; launches event loop.
- **Risks:** Only depth format is configured; no explicit profile/version requests, so behavior depends on platform defaults.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/mainwidget.cpp`
- **Purpose:** Core rendering widget logic: input-driven rotation, GL init, shader/texture setup, per-frame draw.
- **Important symbols/configuration:**  
  - Interaction: `mousePressEvent` stores press point; `mouseReleaseEvent` derives rotation axis/speed from drag vector.  
  - Animation: `timerEvent` applies friction (`angularSpeed *= 0.99`) and updates quaternion.  
  - GL init: `initializeOpenGLFunctions`, `glClearColor`, `initShaders`, `initTextures`, `geometries = new GeometryEngine`, `timer.start(12, this)`.  
  - Draw: enables depth test + cull face, computes model-view-projection (`projection * matrix`), binds texture unit 0, calls `drawCubeGeometry`.
- **Dependencies:** `GeometryEngine`, shader files in resources, texture resource, `QOpenGLWidget` lifecycle callbacks.
- **Integration role:** Central orchestrator connecting user input, animation state, shader program, texture, and geometry.
- **Risks:** Manual `new/delete` for texture/geometry; shader compile/link failures call `close()` with minimal diagnostics; fixed timer cadence may vary visually across systems.
- **Study notes:** Destructor correctly uses `makeCurrent()/doneCurrent()` before GPU resource deletion, which is critical.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/mainwidget.h`
- **Purpose:** Declares OpenGL widget state and overrides.
- **Important symbols/configuration:** Overrides `initializeGL/resizeGL/paintGL`, mouse handlers, `timerEvent`; members for timer, shader program, geometry pointer, texture pointer, projection matrix, rotation state (`rotationAxis`, `angularSpeed`, `rotation`).
- **Dependencies:** `QOpenGLWidget`, `QOpenGLFunctions`, math/GL Qt types.
- **Integration role:** Defines runtime state container for rendering loop and interaction model.
- **Risks:** Pointer members require strict destruction discipline (implemented in `.cpp`).

## FILE: `sources/desktop/qtbase/examples/opengl/cube/shaders.qrc`
- **Purpose:** Qt resource manifest for shader files.
- **Important symbols/configuration:** Prefix `/`; includes `vshader.glsl`, `fshader.glsl`.
- **Dependencies:** qmake flow (`RESOURCES += shaders.qrc`) and runtime shader loading via `:/...` paths.
- **Integration role:** Ensures shaders are embedded and loadable without filesystem dependencies.
- **Risks:** Must stay aligned with shader filenames used in `initShaders()`.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/textures.qrc`
- **Purpose:** Qt resource manifest for texture file.
- **Important symbols/configuration:** Prefix `/`; includes `cube.png`.
- **Dependencies:** qmake flow and runtime texture load via `QImage(":/cube.png")`.
- **Integration role:** Embeds texture in application binary/resource system.
- **Risks:** Filename/prefix mismatch breaks runtime texture creation.

## FILE: `sources/desktop/qtbase/examples/opengl/cube/vshader.glsl`
- **Purpose:** Vertex shader transforming vertices and forwarding UVs.
- **Important symbols/configuration:** `uniform mat4 mvp_matrix`; attributes `a_position`, `a_texcoord`; varying `v_texcoord`; `gl_Position = mvp_matrix * a_position`.
- **Dependencies:** Attribute setup in `GeometryEngine::drawCubeGeometry`; uniform assignment in `MainWidget::paintGL`.
- **Integration role:** Front-end stage linking CPU-side matrix/vertex buffers to rasterization.
- **Risks:** Same legacy GLSL compatibility concern as fragment shader (`attribute`/`varying` syntax).

