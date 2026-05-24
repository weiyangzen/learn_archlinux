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
