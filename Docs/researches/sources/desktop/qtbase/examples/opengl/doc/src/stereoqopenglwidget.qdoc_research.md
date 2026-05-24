# Research: sources/desktop/qtbase/examples/opengl/doc/src/stereoqopenglwidget.qdoc

Source group: `group-013545-5736759ad9f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/opengl/doc/src/2dpainting.qdoc`
- Purpose: Documents a side-by-side comparison example of `QWidget` vs `QOpenGLWidget` using the same `QPainter`-driven 2D animation path.
- Important symbols/config: `Helper::paint(...)`, `Widget`/`GLWidget` `paintEvent()`, `animate()` slot, shared `Helper` in `Window`, timer at 50 ms (~20 FPS), anti-aliasing behavior dependent on GL support.
- Dependencies: `QPainter`, `QPaintEvent`, `QWidget`, `QOpenGLWidget`, timer/signal-slot wiring.
- Integration role: Teaching example for incremental migration to GL-accelerated 2D painting while keeping widget-era paint architecture.
- Risks: Performance/quality can diverge by driver; anti-aliasing and hardware acceleration are conditional; time-loop logic (`elapsed % 1000`) may hide frame pacing issues.
- Study notes: Compare snippet pairs (`widget.cpp` vs `glwidget.cpp`) to isolate exactly what changes when moving from native paint device to GL-backed one.

### FILE: `sources/desktop/qtbase/examples/opengl/doc/src/cube.qdoc`
- Purpose: Explains a textured rotating cube with manual input using programmable pipeline concepts (ES 2.0 style), also runnable on desktop GL.
- Important symbols/config: `MainWidget` (`QOpenGLWidget`), `GeometryEngine` (VBO setup/draw), vertex/fragment shaders, depth test + back-face culling, texture setup, `QMatrix4x4` projection, `QQuaternion` orientation, `QBasicTimer` animation.
- Dependencies: `QOpenGLShaderProgram`, `QOpenGLBuffer`, GL shader resources, mouse events, timer events.
- Integration role: Core teaching sample for modern Qt+OpenGL pipeline (shader/VBO/matrices/input) and separation of render orchestration vs geometry storage.
- Risks: Cross-platform differences still possible despite ES 2.0 framing; shader/resource loading failures are critical path; face winding/culling mistakes can silently break rendering.
- Study notes: Read in order: shader init -> texture load -> geometry buffers -> attribute binding -> quaternion update -> MVP uniform upload.

### FILE: `sources/desktop/qtbase/examples/opengl/doc/src/hellogl2.qdoc`
- Purpose: High-level entry doc for a basic OpenGL usage example in Qt via `QOpenGLWidget`.
- Important symbols/config: `QOpenGLWidget` subclassing and event-handler reimplementation are the central architectural points.
- Dependencies: Widget stack (`QWidget`-based UI) plus OpenGL-capable context through Qt abstractions.
- Integration role: Introductory anchor for later examples; referenced by `hellogles3` for logo shape reuse.
- Risks: This qdoc is intentionally brief; implementation details are elsewhere, so relying on this file alone can mislead on required setup.
- Study notes: Treat as conceptual index, not implementation guide.

### FILE: `sources/desktop/qtbase/examples/opengl/doc/src/hellogles3.qdoc`
- Purpose: Demonstrates cross-platform ES 3.0/GL 3.3 usage through `QOpenGLExtraFunctions` with `QOpenGLWindow` (no `QWidget` dependency).
- Important symbols/config: `QSurfaceFormat` version negotiation (GL 3.3 core vs ES 3.0), shader version-prefixing helper, `initializeGL`/`resizeGL`/`paintGL`, VAO usage, instanced draw (`glDrawArraysInstanced`), animation via Qt animation classes.
- Dependencies: `QGuiApplication`, `QOpenGLWindow`, `QOpenGLContext::extraFunctions()`, shader program, texture handling, context capability checks.
- Integration role: Shows the “window-level” GL path and ES3 feature access, complementing widget-based samples and low-level `openglwindow`.
- Risks: Version/capability mismatch is the main failure mode; shader `#version` handling and requested context must stay aligned.
- Study notes: Focus on context creation in `main.cpp` first, then verify how shader source is made version-aware before compile/link.

### FILE: `sources/desktop/qtbase/examples/opengl/doc/src/openglwindow.qdoc`
- Purpose: Documents a low-level `QWindow` + `QOpenGLContext` rendering framework (`OpenGLWindow`) and a rotating-triangle subclass example.
- Important symbols/config: `renderNow()` vs `renderLater()`, `exposeEvent()` gating with `isExposed()`, `initialize()` hook, `render()` and optional `render(QPainter*)`, `setAnimating(true)`, `initializeOpenGLFunctions()`, `swapBuffers()`, `QSurface::OpenGLSurface`.
- Dependencies: `QWindow`, `QSurfaceFormat`, `QOpenGLContext`, `QOpenGLFunctions`, optional `QOpenGLPaintDevice`/`QPainter`, shader program in subclass.
- Integration role: Foundation pattern for custom render loop/control without `QOpenGLWindow`; educational bridge to lifecycle correctness.
- Risks: Rendering before exposure/context readiness can fail; manual lifecycle management is easy to get wrong; v-sync assumptions affect animation cadence.
- Study notes: Lifecycle sequencing is the key learning target: expose -> context create/makeCurrent -> initialize once -> render -> swap -> schedule next frame.

### FILE: `sources/desktop/qtbase/examples/opengl/doc/src/stereoqopenglwidget.qdoc`
- Purpose: Shows stereoscopic rendering with `QOpenGLWidget`, rendering separate left/right buffer images for 3D-glasses output.
- Important symbols/config: Global `QSurfaceFormat::StereoBuffers` requirement via `QSurfaceFormat::setDefaultFormat(...)`; `paintGL()` invoked twice; `currentTargetBuffer()` branch logic.
- Dependencies: Stereo-capable GPU/monitor/glasses stack and driver support; OpenGL widget pipeline.
- Integration role: Specialized capability demo extending standard `QOpenGLWidget` rendering model to stereo buffers.
- Risks: Hardware-dependent behavior; setting stereo only per-widget is documented as insufficient; runtime may silently fall back if unsupported.
- Study notes: Validate startup format configuration timing first; then inspect per-buffer transform differences in `glwidget.cpp`.

### FILE: `sources/desktop/qtbase/examples/opengl/doc/src/textures.qdoc`
- Purpose: Brief descriptor for a textures example using Qt image classes with OpenGL rendering.
- Important symbols/config: No concrete symbols listed in this qdoc beyond thematic use of textures and image classes.
- Dependencies: Implied dependency on Qt image APIs + OpenGL texture upload/render path.
- Integration role: Catalog/landing doc for a texture-focused sample in the OpenGL examples set.
- Risks: Documentation is minimal; technical details must be recovered from referenced source files, not this qdoc.
- Study notes: Use as a pointer only; follow into the example’s C++/shader code for actual texture pipeline mechanics.

