# Research: sources/desktop/qtbase/tests/manual/windowtransparency/windowtransparency.cpp

Source group: `group-017398-e210003289fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/windowtransparency/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test binary named `windowtransparency` for interactive transparency behavior checks.

**Important symbols/configuration**
- `qt_internal_add_manual_test(windowtransparency ...)`
- Sources: `windowtransparency.cpp`
- Linked modules: `Qt::Gui`, `Qt::Widgets`, `Qt::OpenGL`

**Dependencies**
- Qt internal test build macros (qtbase build system).
- GUI + Widgets + OpenGL runtime availability.

**Integration role**
- CMake-side registration of the manual test in qtbase test tree.
- Complements the `.pro` file for qmake-based builds of the same test.

**Risks**
- Manual-only coverage; not exercised in automated CI by default.
- OpenGL dependency may fail on platforms/drivers lacking proper context support.

**Study notes**
- Compare with other manual tests using `qt_internal_add_manual_test` to understand expected packaging and install behavior.
- Useful as a minimal template for adding GUI/OpenGL manual repro apps.

---

### FILE: `sources/desktop/qtbase/tests/manual/windowtransparency/windowtransparency.cpp`

**Purpose**
- Interactive visual test for window transparency behavior across two rendering paths:
- `QWidget` + `QPainter` translucent painting.
- `QWindow` + OpenGL rendering with alpha channel.

**Important symbols/configuration**
- `GLWindow : QWindow`
- Sets `OpenGLSurface`, requests alpha buffer (`setAlphaBufferSize(8)`) and MSAA (`setSamples(16)`).
- Lazy-creates `QOpenGLContext` in `exposeEvent`, clears to transparent (`glClearColor(..., alpha=0)`), draws a colored strip with one fully transparent vertex.
- `Widget : QWidget`
- Uses `Qt::WA_TranslucentBackground`; paints steelblue background and a gradient path using `QPainter::CompositionMode_Source`.
- `main()`
- Iterates 4 combinations of flags: mask on/off, opacity on/off.
- Applies `QRegion::Ellipse` mask and 0.5 opacity (`setWindowOpacity` / `setOpacity`) conditionally.
- Uses `Qt::FramelessWindowHint`; exits on mouse press in either window type.

**Dependencies**
- Qt modules: Core (event loop/quit), Gui, Widgets, OpenGL.
- `QOpenGLShaderProgram`, `QOpenGLFunctions`, platform OpenGL context/surface stack.

**Integration role**
- Manual regression probe for compositor/window-manager/platform differences in:
- Per-pixel alpha (translucent background / GL alpha buffer).
- Region masking.
- Whole-window opacity.
- Helps validate parity between QWidget and QWindow transparency behavior.

**Risks**
- No error handling for shader compile/link or context creation (`create()` / shader adds unchecked).
- OpenGL resources (`QOpenGLContext *gl`) are heap-allocated and never freed; acceptable for short-lived manual test but not production style.
- Rendering only in `exposeEvent`; no resize-driven redraw loop/timer.
- Behavior can vary heavily by platform compositor, GPU driver, and backend (expected for this test, but limits deterministic outcomes).

**Study notes**
- Good compact example of testing transparency interactions between mask, opacity, and alpha-buffer rendering.
- The transparent clear + transparent vertex pattern is intentional to reveal blending/compositing correctness.
- Click-to-exit keeps test ergonomic for quick platform spot checks.

---

### FILE: `sources/desktop/qtbase/tests/manual/windowtransparency/windowtransparency.pro`

**Purpose**
- qmake project definition for the same manual test executable.

**Important symbols/configuration**
- `QT += widgets`
- `SOURCES += windowtransparency.cpp`
- `CONFIG += console`

**Dependencies**
- qmake toolchain and Widgets module.
- OpenGL usage is in source; this file does not explicitly add `opengl` module, implying reliance on transitive/project defaults in this tree.

**Integration role**
- Legacy/parallel build-system entry beside CMake file, enabling manual test builds in qmake workflows.

**Risks**
- Potential module declaration mismatch vs source usage (`QtOpenGL` include in code) if transitive linkage assumptions change.
- Dual build metadata (CMake + qmake) can drift over time.

**Study notes**
- Check nearby qtbase manual tests for whether `QT += opengl` is explicitly listed in `.pro` for consistency.
- Useful artifact for tracking migration status from qmake to CMake within qtbase tests.

