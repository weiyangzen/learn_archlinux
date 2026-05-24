# Research: sources/desktop/qtbase/tests/auto/gui/qopengl/tst_qopengl.cpp

Source group: `group-016260-62b2ffd1eb07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/qopengl/BLACKLIST`

**Purpose**
- Per-test platform skip list for `tst_qopengl`; avoids known failing/unsupported cases in CI.

**Important entries**
- `[wglContextWrap]` → `windows`
- `[fboMRT_differentFormats]` → `android`

**Integration role**
- Consumed by Qt test infrastructure to conditionally suppress specific test functions by name.

**Risks**
- Can hide regressions if stale (especially if upstream bugs are fixed but blacklist remains).
- Name coupling: if test function names change, blacklist entry silently stops matching.

**Study notes**
- Correlate these entries with in-test `QSKIP(...)` logic to distinguish runtime capability skips vs. policy blacklist skips.


### FILE: `sources/desktop/qtbase/tests/auto/gui/qopengl/CMakeLists.txt`

**Purpose**
- Defines and configures the `tst_qopengl` auto test target.

**Important symbols/config**
- `qt_internal_add_test(tst_qopengl ...)` with source `tst_qopengl.cpp`.
- Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::OpenGL`.
- Linux/X11 conditional define:
  - `qt_internal_extend_target(... CONDITION LINUX AND QT_FEATURE_xcb AND QT_FEATURE_xcb_glx_plugin DEFINES USE_GLX)`
  - Gates compilation of GLX-specific test (`glxContextWrap`).

**Dependencies**
- Qt internal test macros and private Qt modules (not just public API).

**Integration role**
- Build-system bridge from Qt’s test harness to this OpenGL coverage suite; ensures platform-feature-specific code paths compile only when available.

**Risks**
- Private module dependency can break with internal refactors.
- `USE_GLX` path only compiled on specific Linux/XCB+GLX setups, so coverage is fragmented across CI environments.

**Study notes**
- For portability analysis, track where tests rely on `Qt::GuiPrivate`/`CorePrivate` and native interface wrappers.


### FILE: `sources/desktop/qtbase/tests/auto/gui/qopengl/tst_qopengl.cpp`

**Purpose**
- Comprehensive regression and capability test suite for Qt OpenGL integration: contexts, FBOs, painting pipeline, texture blitting transforms, native context wrapping, buffer/VAO behavior, and platform-specific crash regressions.

**Important symbols/configuration**
- Test class: `tst_QOpenGL` (`QTEST_MAIN`).
- Shared-resource lifecycle helpers:
  - `SharedResourceTracker`, `SharedResource : QOpenGLSharedResource`.
  - Exercises `invalidateResource()` vs `freeResource()` semantics across context-group teardown.
- Surface factory:
  - `createSurface(int surfaceClass)` creates either `QWindow` or `QOffscreenSurface`, with explicit format propagation workaround for EGL config mismatch.
- Image comparison infra:
  - `fuzzyComparePixels`, `fuzzyCompareImages`, macros `QFUZZY_COMPARE_*`.
  - Dynamic fuzz threshold increases on low-depth displays.
- Format capability probing:
  - `supportsInternalFboFormat()` uses GL 4.2 `glGetInternalformativ` when applicable.
- Native interface wrappers:
  - `QGLXContext::fromNative` (`USE_GLX`).
  - `QWGLContext::fromNative` (Windows, non-ES).
- Platform/feature guards:
  - Frequent `QSKIP` for missing FBO/MRT/extensions, Android SDK >= 31 issue, VMware vendor, known Linux/GCC 32-bit issue, Wayland/offscreen GLX caveats.

**Dependencies**
- Public Qt OpenGL/Gui APIs (`QOpenGLContext`, `QOpenGLFramebufferObject`, `QOpenGLPaintDevice`, `QOpenGLTextureBlitter`, `QPainter`, etc.).
- Qt private APIs (`qopenglcontext_p.h`, `qguiapplication_p.h`, `qopenglextensions_p.h`) and QPA native interfaces.
- OpenGL/GLES runtime capabilities and driver behavior.
- Testlib (`QTest`, `QSignalSpy`).

**Integration role**
- Acts as a cross-platform confidence suite for Qt’s GL abstraction layer and painter-on-GL stack.
- Covers historical bug regressions (`QTBUG-*`) and driver/platform compatibility edge cases.
- Verifies both API contracts (e.g., `aboutToBeDestroyed`, default format propagation) and rendering correctness.

**Risks**
- High flakiness surface due to driver/vendor/platform differences; many skips reduce uniform coverage.
- Vendor-specific assertions (e.g., NVIDIA MRT correctness assumption) can mask broader correctness issues.
- Uses private internals (`QOpenGLContextPrivate::qgl_current_fbo`), which are brittle to internal redesign.
- Pixel tests rely on fuzzing and format conversions; precision/rounding differences can cause intermittent failures.
- Native context adoption tests (`GLX/WGL`) are backend-dependent and sensitive to window-system setup.

**Study notes**
- Useful map of Qt OpenGL pain points: context lifetime, shared resource cleanup ordering, non-default FBO interactions, and format-specific rendering.
- The `openGLPaintDeviceWithChangingContext` and `makeCurrentAfterResizeWithNonDefaultFBOBound` tests are key for understanding thread-local engine reuse and lazy context/FBO reinitialization behavior.
- `fboMRT_differentFormats` plus blacklist indicates practical instability on Android despite feature checks.

