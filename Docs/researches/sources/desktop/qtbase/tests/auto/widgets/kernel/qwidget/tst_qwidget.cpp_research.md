# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/tst_qwidget.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/tst_qwidget.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/tst_qwidget.cpp/chunk-3ff1a7d79e37-00001-of-00002_research.md` |
| 2 | 262144-498263 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/tst_qwidget.cpp/chunk-3ff1a7d79e37-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3ff1a7d79e37-00001-of-00002`

## `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget/tst_qwidget.cpp` (chunk `0-262144`, partial)

### Purpose
Large Qt Widgets auto-test suite for `QWidget` behavior across lifecycle, geometry, focus chain/tab order, propagation (font/palette/locale/enabled), painting/update invalidation, native window IDs, and platform state transitions (min/max/fullscreen, z-order, visibility).  
This chunk covers setup plus many core behavioral tests; file is truncated mid-`setToolTip()` test.

### Important Symbols / Configuration
- **Main test class**: `tst_QWidget : QObject` with extensive `private slots` test cases.
- **Global/platform helpers**:
  - `Q_CHECK_PAINTEVENTS` (Windows desktop visibility guard).
  - `setWindowsAnimationsEnabled()/windowsAnimationsEnabled()` (Windows flake mitigation).
  - `winHandleOf()` to fetch native `HWND`.
- **Stateful test fixture fields**:
  - `m_platform`, `m_testWidgetSize`, `m_availableTopLeft`, `m_safeCursorPos`, `m_windowsAnimationsEnabled`, `m_touchScreen`, `m_fuzz`.
- **Deterministic style control**:
  - `deterministicStyle()` uses `QStyleFactory::create("Windows")` to reduce style-dependent variance.
- **Reusable test helpers/classes**:
  - `EventSpy<T>`, `WindowStateChangeWatcher`, `HideWaitWidget`.
  - Focus/compound widget scaffolding: `Container`, `Composite`, `getFocusChain()`, `isFocusChainConsistent()`.
  - Paint/update probes: `UpdateWidget`, `StaticWidget`, `ColorWidget`.
  - WinId/create-destroy probes: `WinIdChangeWidget`, `CreateDestroyWidget`.
  - Propagation target type: `QPropagationTestWidget`.
- **Conditional compile surfaces**:
  - `Q_OS_WIN`, `Q_OS_MACOS`, `Q_OS_ANDROID`, `QT_CONFIG(draganddrop)`, `QT_NO_CURSOR`, `QT_BUILD_INTERNAL`, etc.

### Dependencies
- Public Qt modules: `QtWidgets`, `QtGui`, `QtCore`, `QtTest`.
- **Private/internal APIs** used heavily:
  - `qwidget_p.h`, `qwidgetrepaintmanager_p.h`, `qapplication_p.h`, `qhighdpiscaling_p.h`, `qguiapplication_p.h`.
- QPA/platform interfaces:
  - `QPlatformIntegration`, `QPlatformNativeInterface`, `QPlatformWindow`, optional `QPlatformDrag`.
- OS-native APIs on Windows (`qt_windows.h`, `SystemParametersInfo`, `GetWindowLongPtr`, `MoveWindow`, etc.).

### Integration Role
- Acts as a regression/net test matrix for `QWidget` internals and public contract.
- Encodes many historical bug regressions (`QTBUG-*`) and platform capability checks/skips.
- Exercises both API-level semantics and private focus/paint chain consistency, so it guards behavior across Qt platform plugins (xcb, wayland, windows, macOS, offscreen, android).

### Risks / Fragility
- **High flake risk** from async window manager behavior, activation timing, compositor differences, HiDPI rounding, and minimized/fullscreen semantics.
- **Global side effects**:
  - Constructor mutates app font/palette for class name.
  - Wayland env var `QT_WAYLAND_DISABLE_WINDOWDECORATION=1`.
  - Some tests toggle app attribute (`AA_DontCreateNativeWidgetSiblings`) and style.
- **Private API coupling** means internal refactors can break tests even if public behavior is unchanged.
- Many `QSKIP`/platform branches indicate known non-portable edges.

### Study Notes
- Best read by theme, not file order:
  1. **Propagation** (`font*`, `palette*`, `setLocale/propagateLocale`, `enabled*`, `acceptDrops*`).
  2. **Focus/tab chain** (`focusChain*`, `tabOrder*`, proxy/compound cases, consistency helpers).
  3. **Window state/geometry** (`windowState`, `show*`, `normalGeometry`, `setGeometry*`, `save/restoreGeometry*`).
  4. **Paint/update/z-order** (`update`, `raise/lower/stackUnder`, `scroll*`, `optimizedResize*`).
  5. **Native lifecycle** (`createAndDestroy`, `winIdChangeEvent`, `persistentWinId`, native child tests).
- Treat this chunk as **partial**: the `setToolTip()` test body is cut off, and later file content is not included here.

### Chunk 2: `chunk-3ff1a7d79e37-00002-of-00002`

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
