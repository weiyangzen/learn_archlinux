# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qopenglwindow/tst_qopenglwindow.cpp

Source group: `group-016216-f475ac8985ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/kernel/qopenglwindow/CMakeLists.txt`

- **Purpose:** Defines the `tst_qopenglwindow` auto-test target for Qt’s GUI/OpenGL window behavior.
- **Important symbols/configuration:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` enables local test-project bootstrapping (`cmake_minimum_required`, `project`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`).
  - `qt_internal_add_test(tst_qopenglwindow ...)` registers the test source `tst_qopenglwindow.cpp`.
  - Linked modules: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::OpenGL`.
- **Dependencies:** Relies on Qt internal test infra (`Qt6BuildInternals`) and private Qt libs, so this is not a purely public-API consumer test.
- **Integration role:** Build-system entrypoint that wires the test into Qt’s auto-test suite and supports both in-tree and standalone test builds.
- **Risks:** Private library coupling (`CorePrivate`, `GuiPrivate`) can break with internal refactors; standalone path depends on matching Qt build internals package.
- **Study notes:** Treat this file as test harness plumbing; behavioral coverage lives entirely in the `.cpp`.

## `sources/desktop/qtbase/tests/auto/gui/kernel/qopenglwindow/tst_qopenglwindow.cpp`

- **Purpose:** Verifies `QOpenGLWindow` lifecycle, rendering, resize behavior, mixed `QPainter` + GL usage, partial-update semantics, and `paintUnderGL/paintGL/paintOverGL` ordering/FBO targeting.
- **Important symbols/configuration:**
  - Test class: `tst_QOpenGLWindow` with slots `initTestCase`, `create`, `basic`, `resize`, `painter`, `partial_data`, `partial`, `underOver`.
  - Platform gating:
    - `initTestCase()` skips when platform lacks `QPlatformIntegration::OpenGL`.
    - `resize()` skips Wayland (`QTBUG-66848` driver crash note) and `eglfs` (no top-level resize).
  - Helper windows:
    - `Window`: checks `initializeGL/resizeGL/paintGL`, current context, viewport, and framebuffer pixel content.
    - `PainterWindow`: validates `QPainter` + native GL interop ordering.
    - `PartialPainterWindow`: exercises `PartialUpdateBlit` and `PartialUpdateBlend` persistence.
    - `PaintUnderOverWindow`: enforces under→paint→over state sequence and expected framebuffer binding transitions.
  - Uses `QTEST_MAIN`, `QTRY_VERIFY`, `qWaitForWindowExposed`, `grabFramebuffer`, DPI-aware pixel checks via `devicePixelRatio()`.
- **Dependencies:** `QOpenGLWindow`, `QOpenGLContext`, `QOpenGLFunctions`, `QPainter`, Qt Test, and private platform integration API (`qguiapplication_p.h`, `qplatformintegration.h`).
- **Integration role:** Regression/contract test for GUI kernel OpenGL window behavior across backends; guards rendering-path assumptions used by Qt internals and apps.
- **Risks:**
  - Backend/driver sensitivity can cause flaky behavior (explicit Wayland/Mesa skip already present).
  - Pixel-exact assertions may be brittle on unusual color/depth/compositor paths.
  - Timing/event-loop dependence (`QTRY_VERIFY`) can vary under slow CI or headless setups.
- **Study notes:**
  - This file encodes expected FBO ownership semantics for partial update modes.
  - The under/over test is especially useful for understanding where Qt binds default vs user FBO during different paint phases.
  - Good reference for high-DPI-safe framebuffer assertions (`size * devicePixelRatio`, scaled pixel probes).

