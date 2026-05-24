### `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/tst_qwidget.cpp` (chunk `...00002-of-00002`)
**Purpose**
- This chunk is the back half of `tst_QWidget`, focused on regression-heavy behavior tests for `QWidget` event delivery, rendering, native-window semantics, input synthesis, focus, masking, and close/show/hide lifecycle.
- It codifies many historical bug fixes (`QTBUG-*`) and platform-specific quirks so behavior stays stable across backends.

**Important symbols and configuration**
- Test helpers/classes: `ShowHideShowWidget`, `EventRecorder`, `RenderWidget`, `ASWidget`, `TestLayout`, `PaintOnScreenWidget`, `TouchMouseWidget`, `ChangeEventWidget`, `ChangeEventWindow`, `WinIdChangeSpy`, and others.
- Core APIs exercised: `QWidget::render/grab/setMask/setParent/setWindowFlags/show/hide/close`, `QWindowSystemInterface::*` synthetic events, `QApplication` global properties/events, and `QPainter` transform/clip state.
- Heavy use of Qt test macros: `QVERIFY`, `QCOMPARE`, `QTRY_COMPARE`, `QEXPECT_FAIL`, `QSKIP`.
- Build/platform gates: `#ifdef QT_BUILD_INTERNAL`, `#ifdef Q_OS_WIN`, `#ifdef Q_OS_ANDROID`, Wayland/X11/offscreen skips, and capability checks (`QPlatformIntegration::WindowActivation`).
- Data-driven test tables: `*_data()` pairs (for system clip, adjust size, reparenting, focus changes, context-menu trigger, etc.).

**Dependencies**
- Qt Widgets/Gui/Test stack: `QWidget`, `QWindow`, `QPainter`, `QImage/QPixmap`, layouts, input events, gestures, translators, style hints.
- Backend-facing hooks: `QWindowSystemInterface`, native event filters, X11/XCB event assumptions, and internal QWidget private APIs in internal-only tests.
- Deterministic rendering relies on controlled font/style choices (`NoAntialias`, custom deterministic style/palette).

**Integration role**
- Serves as a broad behavioral safety net for `qtbase` widget internals: repaint manager, clipping, opacity, masking, native/alien window creation, event propagation, and lifecycle invariants.
- Verifies interactions between high-level widget API and low-level windowing backends, including synthetic input and parent/child window-handle reparenting.

**Risks and fragility points**
- Platform divergence is explicit: many expected failures/skips for Wayland, X11, macOS, Android, GNOME Mutter, offscreen, high-DPI.
- Pixel-comparison tests are timing/render-path sensitive; flakiness risk from compositor effects, anti-aliasing, activation timing, and device pixel ratio.
- Tests using private/internal APIs (`qt_widget_private`, repaint manager) are tightly coupled to internals and can break on refactors.
- Asynchronous event ordering (`QTRY_*`, timers, posted events) can produce nondeterminism under load/CI variance.
- Input-synthesis tests depend on ability to move cursor / inject touch; backend security or policy changes can invalidate assumptions.

**Study notes**
- Read by concern area: rendering (`render_*`), masking/updates (`setClearAndResizeMask`, `maskedUpdate`), native windows (`alienWidgets`, `reparentWindowHandles`), input synthesis (`touch*`, `syntheticEnterLeave`, `grabMouse/Keyboard`), lifecycle/focus (`closeEvent`, `setParentChangesFocus`, `focusProxy`).
- Treat `QEXPECT_FAIL`/`QSKIP` lines as a map of known backend gaps and historical regressions worth cross-referencing first.
- For maintenance, prioritize semantic assertions (event counts, state flags, parent/transient relationships) over brittle pixel assertions unless rendering behavior is the target.
