# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsproxywidget/tst_qgraphicsproxywidget.cpp

Source group: `group-016728-b884d66fdce3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsproxywidget/.gitignore`
- **Purpose:** Keeps local test binary output (`tst_qgraphicsproxywidget`) out of version control.
- **Important symbols/config:** Single ignore entry matching the built test executable name.
- **Dependencies:** None at runtime; tied to build artifact naming from CMake target.
- **Integration role:** Prevents noise/accidental commits during local test runs.
- **Risks:** If executable naming changes, stale artifacts may stop being ignored.
- **Study notes:** Confirm consistency with target name in `CMakeLists.txt`.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsproxywidget/BLACKLIST`
- **Purpose:** Declares platform-specific expected failures/skips for this test suite.
- **Important symbols/config:**
  - `[scrollUpdate]`: `android`, `b2qt`
  - `[wheelEventPropagation]`: `android`
  - `[forwardTouchEvent]`: `android`
  - `[touchEventPropagation]`: `android`
  - `[windowOpacity]`: `macos` (`QTBUG-139950`)
  - `[bypassGraphicsProxyWidget]`: `wayland`
- **Dependencies:** Qt test blacklisting mechanism in CI/test runners.
- **Integration role:** Stabilizes CI by acknowledging known platform regressions/capability gaps.
- **Risks:** Blacklist can mask fixes if not revisited; platform tags may grow stale as bugs are resolved.
- **Study notes:** Track linked bug IDs and periodically validate whether entries can be removed.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsproxywidget/CMakeLists.txt`
- **Purpose:** Defines build for `tst_qgraphicsproxywidget` auto-test.
- **Important symbols/config:**
  - `qt_internal_add_test(tst_qgraphicsproxywidget ...)`
  - Source: `tst_qgraphicsproxywidget.cpp`
  - Defines: `QTEST_QPA_MOUSE_HANDLING`, `QT_NO_CAST_FROM_ASCII`
  - Links private and public libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`
  - Standalone bootstrap path via `Qt6BuildInternals` when outside full Qt build.
- **Dependencies:** Qt internal test infrastructure and private modules.
- **Integration role:** Hooks this test into Qt’s internal test matrix and standalone mode.
- **Risks:** Private API linkage increases fragility across internal refactors.
- **Study notes:** The private deps are intentional because tests probe internal behavior/event plumbing.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsproxywidget/tst_qgraphicsproxywidget.cpp`
- **Purpose:** Comprehensive regression/behavior suite for `QGraphicsProxyWidget` embedding, event translation, focus handling, geometry/property synchronization, popup behavior, and input propagation.
- **Important symbols/config:**
  - Test class: `tst_QGraphicsProxyWidget` (`QTEST_MAIN`).
  - Helper classes:
    - `EventSpy` (generic event counting),
    - `SubQGraphicsProxyWidget` (exposes/probes protected behavior),
    - `WheelWidget`, `View`, `ScrollWidget`, `EventLogger`, `TouchWidget`,
    - scenario-specific widgets (`MainWidget`, `ContextMenuWidget`, etc.).
  - Uses private headers/APIs: `qapplication_p.h`, `qgraphicsproxywidget_p.h`, `qlayoutengine_p.h`, `QGuiApplicationPrivate::platformIntegration()`.
  - Global setup:
    - disables menu/combo animations,
    - `Qt::AA_DontUseNativeDialogs` to reduce platform-native variance.
  - Large data-driven coverage via `*_data()` + `QFETCH`.
  - Frequent platform/capability gates: `QSKIP`, `QEXPECT_FAIL`, `QT_CONFIG(wheelevent)`, `QT_NO_CONTEXTMENU`, OS-specific branches.
- **Dependencies:**
  - Qt Test (`QTest`, `QSignalSpy`, event synthesis for mouse/key/wheel/touch),
  - Widgets/Graphics View stack (`QGraphicsScene`, `QGraphicsView`, `QGraphicsProxyWidget`),
  - style/input/window-system internals.
- **Integration role:**
  - Guards correctness of proxy-widget symmetry (size/pos/visibility/enabled/style/font/palette/focus).
  - Validates complex event routing between scene/view/proxy/embedded widgets (mouse, key, wheel, touch, IME, drag-drop, context menu).
  - Tracks regressions tied to historical bugs (`QTBUG-*` tests).
- **Risks:**
  - **Flakiness risk:** timing-sensitive `QTRY_*`, `qWait`, focus/activation dependencies.
  - **Platform divergence:** many conditional skips/fails indicate non-uniform backend behavior.
  - **Private API coupling:** internal changes can break tests without public API regressions.
  - **Known brittle tests:** explicit comments mark some tests as broken or unstable on certain platforms.
- **Study notes:**
  - Read by behavior clusters: construction/basic API, `setWidget` ownership, focus/tab chains, popup embedding, propagation (wheel/touch/input method), geometry/global mapping, repaint/update semantics.
  - `QEXPECT_FAIL` blocks document current behavioral gaps; treat as active technical debt map.
  - For debugging failures, first check platform capability gates and blacklist alignment before assuming core logic regression.

