# Research: sources/desktop/qtbase/examples/opengl/hellogles3/hellogles3.qrc

Source group: `group-013547-038488637a00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/opengl/hellogles3/CMakeLists.txt`
- **Purpose:** CMake build/deploy definition for the `hellogles3` Qt OpenGL ES 3 example.
- **Important symbols/configuration:**
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui OpenGL)`
  - `qt_add_executable(hellogles3 ...)` pulls shared geometry code from `../hellogl2/logo.cpp/.h`.
  - Bundle flags: `WIN32_EXECUTABLE TRUE`, `MACOSX_BUNDLE TRUE`.
  - Resource embedding via `qt_add_resources` with `qtlogo.png` at `:/qtlogo.png`.
  - Deploy helper: `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Qt6 Core/Gui/OpenGL modules, CMake >= 3.16, Qt deployment tooling.
- **Integration role:** Primary modern build path; wires code + resource packaging + install/deploy script for cross-platform example distribution.
- **Risks:** Dual build systems (`.pro` and CMake) can drift; deploy script behavior may vary by platform/toolchain.
- **Study notes:** Useful template for Qt OpenGL example packaging with resources and deployment script generation.

### `sources/desktop/qtbase/examples/opengl/hellogles3/glwindow.cpp`
- **Purpose:** Implements rendering, GL resource setup, shader logic, and animation-driven camera/object transforms.
- **Important symbols/configuration:**
  - `GLWindow` constructor sets initial world transform and animation timeline (`z`, `r`, `r2` via `QPropertyAnimation`/`QSequentialAnimationGroup`).
  - Shaders:
    - Vertex shader uses `gl_InstanceID` and `texelFetch` from a 32x36 texture to place/height/color instances.
    - Fragment shader does simple diffuse lighting from `lightPos`.
  - `versionedShaderCode(...)` prepends `#version 300 es` or `#version 330`.
  - `initializeGL()` creates texture (`:/qtlogo.png`), shader program, VAO/VBO, and vertex attributes (pos+normal interleaved, stride `6*sizeof(GLfloat)`).
  - `paintGL()` updates uniforms lazily via `m_uniformsDirty` and issues `glDrawArraysInstanced(..., 32 * 36)`.
- **Dependencies:** `QOpenGLWindow` lifecycle, `QOpenGLExtraFunctions`, `QOpenGLShaderProgram`, `QOpenGLTexture`, `Logo` geometry data from `hellogl2`.
- **Integration role:** Core runtime behavior of the example; demonstrates one codepath that works on desktop GL 3.3 and GLES 3.0 by changing context/version directive only.
- **Risks:**
  - Limited error handling for shader compile/link/uniform lookup failures.
  - `resizeGL` uses `w / h` without explicit zero-height guard.
  - Assumes resource and GL context creation succeed (`Q_ASSERT` for image only in debug builds).
- **Study notes:** Good reference for instanced rendering in Qt with texture-driven instance data and minimal API divergence between GL/GLES.

### `sources/desktop/qtbase/examples/opengl/hellogles3/glwindow.h`
- **Purpose:** Declares `GLWindow`, rendering lifecycle hooks, animation properties, and GL/state members.
- **Important symbols/configuration:**
  - `Q_PROPERTY(float z/r/r2 ...)` exposes animation targets for camera distance and rotations.
  - Overrides: `initializeGL`, `resizeGL`, `paintGL`.
  - Slot: `startSecondStage()` triggers delayed secondary rotation animation.
  - State: texture/program/VBO/VAO pointers, uniform locations, matrices/vectors, dirty flag.
- **Dependencies:** `QOpenGLWindow`, Qt math types, and `Logo` class from `../hellogl2/logo.h`.
- **Integration role:** Interface contract between Qt event/render lifecycle and implementation in `glwindow.cpp`.
- **Risks:** Manual raw-pointer GL object ownership increases lifetime/context-safety sensitivity.
- **Study notes:** Compact pattern for tying `QPropertyAnimation` to render updates via property setters.

### `sources/desktop/qtbase/examples/opengl/hellogles3/hellogles3.pro`
- **Purpose:** qmake project file for legacy/alternative build flow.
- **Important symbols/configuration:**
  - `QT += opengl`
  - Explicit `HEADERS`, `SOURCES`, shared `../hellogl2/logo.*`.
  - `RESOURCES += hellogles3.qrc`
  - Install target under `$$[QT_INSTALL_EXAMPLES]/opengl/hellogles3`.
- **Dependencies:** qmake + Qt OpenGL module.
- **Integration role:** Backward-compatible build path alongside CMake in Qt examples.
- **Risks:** Parallel maintenance burden with CMake file; potential source/resource list drift.
- **Study notes:** Shows equivalent build graph to CMake in qmake syntax.

### `sources/desktop/qtbase/examples/opengl/hellogles3/hellogles3.qrc`
- **Purpose:** Qt resource collection manifest.
- **Important symbols/configuration:** `<file>qtlogo.png</file>` under default `<qresource>` prefix (`:/`).
- **Dependencies:** Qt resource system (`RCC`).
- **Integration role:** Enables runtime load `QImage(":/qtlogo.png")` in `initializeGL()`.
- **Risks:** Resource path mismatch would break texture creation.
- **Study notes:** Minimal qrc, single-asset binding for shader-driven instancing input.

### `sources/desktop/qtbase/examples/opengl/hellogles3/main.cpp`
- **Purpose:** App entry point and GL context format negotiation.
- **Important symbols/configuration:**
  - Creates `QGuiApplication`.
  - Configures `QSurfaceFormat` depth buffer 24.
  - Chooses GL profile/version by `QOpenGLContext::openGLModuleType()`:
    - Desktop (`LibGL`): OpenGL 3.3 Core.
    - Otherwise: OpenGL ES 3.0.
  - Sets default format globally, shows `GLWindow` maximized, enters event loop.
- **Dependencies:** Qt GUI/OpenGL context APIs and `GLWindow`.
- **Integration role:** Ensures required feature baseline (instancing + GLSL version support) before window creation.
- **Risks:** Runtime failure on systems lacking requested GL/GLES capability; no fallback ladder beyond two target profiles.
- **Study notes:** Demonstrates clean bifurcation point for desktop GL vs GLES while keeping rendering code unified.

### `sources/desktop/qtbase/examples/opengl/hellogles3/qtlogo.png`
- **Purpose:** Texture asset sampled in vertex shader to derive per-instance height/color.
- **Important symbols/configuration:** PNG with IHDR indicating `64x64`, RGBA (`8-bit`, color type 6); includes Adobe XMP metadata.
- **Dependencies:** Loaded through Qt resource system (`:/qtlogo.png`), then scaled to `32x36` and flipped in code.
- **Integration role:** Acts as data map for instanced grid (`32 * 36`) as well as visual branding source.
- **Risks:** Binary asset corruption or resource omission causes texture load failure (assert in debug, undefined behavior risk in release path).
- **Study notes:** Not just decorative; texture content directly drives geometry displacement and color in shader logic.

