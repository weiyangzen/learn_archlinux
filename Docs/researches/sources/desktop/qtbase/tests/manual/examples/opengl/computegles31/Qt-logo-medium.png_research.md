# Research: sources/desktop/qtbase/tests/manual/examples/opengl/computegles31/Qt-logo-medium.png

Source group: `group-017097-aded706f692d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/opengl/computegles31/CMakeLists.txt`
- **Purpose:** CMake build/install recipe for the `computegles31` manual OpenGL example.
- **Important symbols/configuration:** `find_package(Qt6 ... Core Gui OpenGL)`, `qt_add_executable`, `qt_add_resources`, `INSTALL_EXAMPLEDIR`.
- **Dependencies:** Qt 6 modules `Core`, `Gui`, `OpenGL`; CMake >= 3.16.
- **Integration role:** Defines modern Qt6 build path and packages the PNG as a Qt resource for runtime lookup via `:/`.
- **Risks:** No explicit platform/feature gating at build time for compute shader support; runtime checks must handle unsupported GPUs/drivers.
- **Study notes:** Coexists with legacy `.pro` file, showing dual build-system support.

### `sources/desktop/qtbase/tests/manual/examples/opengl/computegles31/Qt-logo-medium.png`
- **Purpose:** Input texture used by the compute blur demo.
- **Important symbols/configuration:** Binary PNG asset; referenced by resource system as `:/Qt-logo-medium.png`.
- **Dependencies:** Included via `.qrc`/`qt_add_resources`.
- **Integration role:** Source image for compute passes (`input -> tmp -> processed`).
- **Risks:** Opaque binary in repo; no textual provenance beyond embedded metadata.
- **Study notes:** Treat as immutable test media for reproducible visual output.

### `sources/desktop/qtbase/tests/manual/examples/opengl/computegles31/computegles31.pro`
- **Purpose:** Legacy qmake project file for the same example.
- **Important symbols/configuration:** `QT += opengl`, `SOURCES/HEADERS`, `RESOURCES += computegles31.qrc`, install target under `QT_INSTALL_EXAMPLES`.
- **Dependencies:** qmake toolchain + Qt OpenGL module.
- **Integration role:** Backward-compatible build path where CMake is not used.
- **Risks:** Parallel maintenance burden with CMake file.
- **Study notes:** Mirrors CMake intent closely; useful for older Qt workflows.

### `sources/desktop/qtbase/tests/manual/examples/opengl/computegles31/computegles31.qrc`
- **Purpose:** Qt resource manifest.
- **Important symbols/configuration:** `<qresource prefix="/">` with `Qt-logo-medium.png`.
- **Dependencies:** Qt resource compiler (`rcc`).
- **Integration role:** Enables runtime asset loading via resource URL rather than filesystem paths.
- **Risks:** Minimal; breakage only if file renamed/moved without updating qrc.
- **Study notes:** Single-asset resource pack keeps example self-contained.

### `sources/desktop/qtbase/tests/manual/examples/opengl/computegles31/glwindow.cpp`
- **Purpose:** Core rendering/compute implementation: animated Gaussian blur using compute shaders, then display pass.
- **Important symbols/configuration:**  
  - Shader sources: `vsDisplaySource`, `fsDisplaySource`, `csComputeSourceV`, `csComputeSourceH`.  
  - Helpers: `versionedShaderCode()`, `computeProjection()`, `getWorkGroups()`.  
  - GL pipeline methods: `initializeGL()`, `resizeGL()`, `paintGL()`.  
  - `COMPUTEPATCHSIZE=10` for GLES/OpenGL compatibility (`MAX_COMPUTE_WORK_GROUP_INVOCATIONS` constraint note).
- **Dependencies:** `QOpenGLWindow`, `QOpenGLTexture`, `QOpenGLShaderProgram`, `QOpenGLExtraFunctions`, VAO, Qt animation classes; GLSL compute/image load-store.
- **Integration role:** Implements two-pass separable blur (`input->tmp` vertical, `tmp->processed` horizontal), then textured quad presentation with aspect-correct projection.
- **Risks:**  
  - No explicit shader compile/link error handling.  
  - Potential ownership bug: animations are added to `QSequentialAnimationGroup` (group owns children) but also deleted manually in destructor.  
  - Uses `GL_READ_WRITE` bindings even for readonly/writeonly images (works, but looser than needed).  
  - Performance scales with blur radius and image size; full-frame compute each paint.
- **Study notes:** Good reference for cross-GLSL versioning (`#version 310 es` vs `430 core`) and compute-to-graphics synchronization via `glMemoryBarrier`.

### `sources/desktop/qtbase/tests/manual/examples/opengl/computegles31/glwindow.h`
- **Purpose:** Declares `GLWindow` OpenGL window class and state.
- **Important symbols/configuration:** `Q_PROPERTY(float blurRadius ...)`, overrides `initializeGL/resizeGL/paintGL`, animation/texture/shader members, `m_blurRadius`, `m_animate`.
- **Dependencies:** Qt GUI/OpenGL and Qt animation framework.
- **Integration role:** Public API surface for the example runtime (`main.cpp` creates/shows this window).
- **Risks:** Raw pointer ownership model increases lifetime/cleanup fragility.
- **Study notes:** Property-based animation cleanly drives compute shader uniform updates through `setBlurRadius()`.

### `sources/desktop/qtbase/tests/manual/examples/opengl/computegles31/main.cpp`
- **Purpose:** App entrypoint; probes GL/GLES capabilities and selects required context for compute shaders.
- **Important symbols/configuration:**  
  - `OGLSupports(...)` context probe helper.  
  - Preference order: GLES 3.1, else OpenGL 4.3 core, else exit with warning.  
  - `QSurfaceFormat::setDefaultFormat(fmt)`.
- **Dependencies:** `QGuiApplication`, `QSurfaceFormat`, `QOpenGLContext`, `GLWindow`.
- **Integration role:** Environment validation + context policy before constructing `GLWindow`.
- **Risks:**  
  - Many context probe calls (startup overhead).  
  - Probe logic depends on what `QOpenGLContext::create()` can provide on platform/driver; unsupported systems fail hard by design.
- **Study notes:** Useful diagnostic pattern for manual examples; logs broad version/profile support matrix before selecting runtime format.

