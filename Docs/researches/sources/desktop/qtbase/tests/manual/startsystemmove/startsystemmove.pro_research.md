# Research: sources/desktop/qtbase/tests/manual/startsystemmove/startsystemmove.pro

Source group: `group-017324-1e260f520dc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/startsystemmove/main.cpp`

**Purpose**
- Manual Qt GUI test app that exercises platform support for `QWindow::startSystemMove()` and `QWindow::startSystemResize(Qt::Edges)` via mouse and touch input.
- Visually indicates resize border zones and movable center area.

**Important symbols / configuration**
- `constexpr qreal border = 20;`: hit-test thickness for resize edges.
- `class Window : public QRasterWindow`: custom raster-painted top-level window.
- `Window::resizeOrMove(const QPointF &p)`: computes edge mask from pointer position and calls move/resize system APIs.
- `Window::event(QEvent *event)`: intercepts `MouseButtonPress`, `TouchBegin`, `TouchUpdate`, `TouchEnd`; triggers move/resize on press/update.
- `Window::paintEvent(...)`: paints outer/inner regions (`QGradient::WarmFlame` and `QGradient::NightFade`) and usage text.
- `main(...)`: minimal `QGuiApplication` bootstrap, shows window, enters event loop.

**Dependencies**
- Module include: `<QtGui>` (pulls GUI event/window/painting APIs).
- Runtime APIs: `QGuiApplication`, `QRasterWindow`, `QMouseEvent`, `QTouchEvent`, `QPainter`, `QMargins`, `QGradient`, `qDebug`.
- Relies on window-system backend support for system move/resize; behavior is platform/plugin dependent.

**Integration role**
- Located under `tests/manual`, so intended for developer/operator-driven verification, not automated CI assertions.
- Helps validate Qt platform plugin behavior for native move/resize initiation from client area interactions, including touch paths.

**Risks / caveats**
- `points().first()` assumes at least one touch point; likely valid for touch begin/update, but still a fragile pattern if event invariants change.
- Event handling returns `true` for handled touch/mouse events, potentially masking default behavior; acceptable for focused manual test.
- `startSystemMove/Resize` may return unsupported on some platforms/window managers, so output is diagnostic rather than pass/fail.
- Border heuristic is fixed pixels and not DPI-aware beyond Qt coordinate scaling semantics.

**Study notes**
- Good reference for edge-mask construction (`Qt::Edges`) from pointer hit-testing.
- Demonstrates practical manual probing of native window-management features from Qt.
- Useful starting point when debugging platform discrepancies between mouse and touch-initiated window operations.

## FILE: `sources/desktop/qtbase/tests/manual/startsystemmove/startsystemmove.pro`

**Purpose**
- qmake project file defining a small manual test executable.

**Important symbols / configuration**
- `TEMPLATE = app`: build as application binary.
- `QT = core gui`: links Qt Core + GUI modules.
- `SOURCES += main.cpp`: single-source test.
- `CONFIG += console`: enables console output (needed for `qDebug()` diagnostics).

**Dependencies**
- qmake-based Qt build environment.
- Depends directly on `main.cpp` implementation and Qt GUI stack.

**Integration role**
- Build metadata for the manual test target under QtBase test tree.
- Ensures debugging messages are visible during manual platform capability checks.

**Risks / caveats**
- qmake format is legacy relative to CMake in newer Qt workflows; integration depends on repository’s active build system path.
- No test harness metadata for automated verdicts; manual execution required.

**Study notes**
- Minimal `.pro` setup is intentionally small to isolate behavior to window-system API support, not framework scaffolding complexity.

