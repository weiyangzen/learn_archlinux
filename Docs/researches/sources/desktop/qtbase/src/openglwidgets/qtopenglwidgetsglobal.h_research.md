# Research: sources/desktop/qtbase/src/openglwidgets/qtopenglwidgetsglobal.h

Source group: `group-014499-1f7f9e5c288d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/openglwidgets/CMakeLists.txt`

- **Purpose**: Declares the `OpenGLWidgets` Qt module build target and its compilation/linking contract.
- **Important symbols/config**:
  - `qt_internal_add_module(OpenGLWidgets NO_PRIVATE_MODULE ...)`
  - Sources: `qopenglwidget.cpp/.h`, `qtopenglwidgetsglobal.h`
  - Compile defines enforce stricter Qt API usage (`QT_NO_FOREACH`, `QT_NO_CONTEXTLESS_CONNECT`, etc.).
- **Dependencies**:
  - Private link: `Qt::OpenGLPrivate`, `Qt::WidgetsPrivate`
  - Public link: `Qt::OpenGL`, `Qt::Widgets`
- **Integration role**: Exposes `QOpenGLWidget` functionality as a public module while relying on private Qt internals for backing-store/composition integration.
- **Risks**:
  - Private library coupling (`*Private`) increases internal API fragility across refactors.
  - `NO_PRIVATE_MODULE` with private deps means public-facing module still tightly bound to Qt internals.
- **Study notes**: This file is the module boundary definition; useful for understanding ABI/API exposure and why implementation can access widget/OpenGL internals.

## `sources/desktop/qtbase/src/openglwidgets/qopenglwidget.cpp`

- **Purpose**: Full implementation of `QOpenGLWidget`, including lifecycle, FBO management, rendering/composition hooks, stereoscopic support, and QWidget integration.
- **Important symbols/config**:
  - Core classes: `QOpenGLWidgetPrivate`, `QOpenGLWidgetPaintDevicePrivate`, `QOpenGLWidgetPaintDevice`.
  - Resource state: `context`, `surface`, `fbos[2]`, `resolvedFbos[2]`, `wrapperTextures[2]`, `currentTargetBuffer`.
  - Key methods: `initialize()`, `recreateFbos()`, `render()`, `reset()`, `grabFramebuffer()`, `setCurrentTargetBuffer()`.
  - Update semantics: `UpdateBehavior` (`NoPartialUpdate` invalidates/discards buffers).
  - Stereo path: `TargetBuffer` (`LeftBuffer`/`RightBuffer`) and dual-pass `paintGL()`.
- **Dependencies**:
  - Qt GUI/OpenGL primitives (`QOpenGLContext`, `QOpenGLFramebufferObject`, `QOpenGLFunctions`, `QOffscreenSurface`).
  - Qt Widgets private machinery (`QWidgetPrivate`, repaint manager, texture/composition hooks).
  - RHI layer (`QRhi`, OpenGLES2 backend handles) for wrapper textures used in composition.
- **Integration role**:
  - Bridges user `paintGL()` rendering into offscreen FBOs and then into top-level widget composition.
  - Hooks QWidget event flow (`Show`, resize, DPR change, reparenting) to rebuild GL resources safely.
  - Emits synchronization signals (`aboutToCompose`, `frameSwapped`, resize signals) for threading/composition coordination.
- **Risks**:
  - Context/FBO lifetime is delicate during reparenting and destruction; incorrect cleanup in subclasses can leak or crash.
  - Hidden/offscreen and RHI/backend mismatch paths can degrade to warnings/non-display behavior.
  - `grabFramebuffer()` is expensive (`glReadPixels`) and can stall GPU.
  - Stereo support may report enabled-by-format while hardware support is incomplete; right-buffer path has guarded fallbacks.
- **Study notes**:
  - The critical mental model is: QWidget paint event -> `render()` into FBO -> top-level composition consumes texture.
  - `defaultFboRedirect` manipulation is central to making generic GL/QPainter paths target widget FBOs.
  - Reparenting and `Qt::AA_ShareOpenGLContexts` materially change context recreation behavior.

## `sources/desktop/qtbase/src/openglwidgets/qopenglwidget.h`

- **Purpose**: Public API for `QOpenGLWidget` as a `QWidget` subclass with OpenGL rendering hooks.
- **Important symbols/config**:
  - Enums: `UpdateBehavior`, `TargetBuffer`.
  - Rendering API: `initializeGL()`, `resizeGL()`, `paintGL()`, `makeCurrent()/doneCurrent()`.
  - Buffer/format API: `setFormat()`, `setTextureFormat()`, `defaultFramebufferObject(...)`, `currentTargetBuffer()`.
  - Signals: composition and resize lifecycle (`aboutToCompose`, `frameSwapped`, `aboutToResize`, `resized`).
- **Dependencies**:
  - Public Qt modules: `QtWidgets/QWidget`, `QtGui/QSurfaceFormat`, `QtGui/qopengl.h`.
  - Export macro from `QtOpenGLWidgets`.
- **Integration role**: Defines subclassing contract for app developers while delegating implementation to private d-pointer internals.
- **Risks**:
  - Misusing lifecycle (creating GL resources before `initializeGL()`, skipping `makeCurrent()` for out-of-band GL calls) causes undefined behavior.
  - Overriding `resizeEvent`/`paintEvent` incorrectly can break internal FBO/resource handling.
- **Study notes**: Header shows intended extension points; cross-check with `.cpp` to understand what is guaranteed before each virtual callback.

## `sources/desktop/qtbase/src/openglwidgets/qtopenglwidgetsglobal.h`

- **Purpose**: Module-global include wrapper for OpenGLWidgets export/global macros.
- **Important symbols/config**:
  - Includes `qglobal.h` and `qtopenglwidgetsexports.h`.
  - Include guard `QTOPENGLWIDGETSGLOBAL_H`.
- **Dependencies**: QtCore global definitions and generated/export macro header.
- **Integration role**: Centralizes symbol visibility/export setup for this module’s public headers.
- **Risks**: Minimal; mostly build/ABI plumbing. Breakage here would primarily affect symbol export/import.
- **Study notes**: Standard Qt module-global pattern; low logic content but important for shared library boundaries.

