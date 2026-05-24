# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qwindowcontainer/tst_qwindowcontainer.cpp

Source group: `group-016777-1ff19bf0e679`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qwindowcontainer/.gitignore`
- **Purpose:** Ignore local test binary artifact `tst_qwindowcontainer`.
- **Important symbols/config:** Single ignore entry: `tst_qwindowcontainer`.
- **Dependencies:** Git ignore mechanics only.
- **Integration role:** Keeps build outputs from polluting source control in this test directory.
- **Risks:** If build outputs use different names/paths, they may still appear as untracked files.
- **Study notes:** Minimal maintenance file; mostly relevant when adjusting test target naming.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qwindowcontainer/BLACKLIST`
- **Purpose:** Declare known failing/unstable test cases per platform.
- **Important symbols/config:**
  - `# QTBUG-87413` context marker.
  - `[testActivation]` blacklisted on `android`.
  - `[testAncestorChange]` blacklisted on `android`.
  - `[testFocus]` blacklisted on `wayland` with `QTBUG-129292`.
- **Dependencies:** Qt test blacklist mechanism and platform names (`android`, `wayland`).
- **Integration role:** Stabilizes CI by suppressing expected failures tied to tracked bugs.
- **Risks:** Long-lived blacklist entries can hide regressions/improvements if not revisited.
- **Study notes:** Cross-check bug IDs periodically; remove entries when upstream fixes land.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qwindowcontainer/CMakeLists.txt`
- **Purpose:** Build/register `tst_qwindowcontainer` as an auto test.
- **Important symbols/config:**
  - Standalone-test bootstrap path when not building full Qt.
  - `qt_internal_add_test(tst_qwindowcontainer ...)`.
  - Linked libraries: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies:** CMake (>=3.16 in standalone mode), Qt6 build internals, Qt test infrastructure.
- **Integration role:** Connects test source to Qt’s test build/runner pipeline.
- **Risks:** Internal Qt CMake APIs (`qt_internal_add_test`) may shift across Qt internals; standalone gating must match build environment.
- **Study notes:** If extending tests with extra modules (e.g., `Qt::Test` explicit linkage), update this target accordingly.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qwindowcontainer/tst_qwindowcontainer.cpp`
- **Purpose:** Functional regression suite for `QWidget::createWindowContainer` behavior with embedded `QWindow`s.
- **Important symbols/config:**
  - Helper classes:
    - `Window` tracks expose/obscure counts via `exposeEvent`.
    - `EventWindow` intercepts `QEvent::PlatformSurface` to verify `SurfaceAboutToBeDestroyed`.
    - `CreateDestroyWidget` exposes protected `create()/destroy()` for lifecycle test.
  - Test class `tst_QWindowContainer` with slots covering:
    - Visibility/exposure (`testShow`, `testExposeObscure`).
    - Geometry and size hints (`testPositionAndSize`, `testSizeHints`, `testAncestorChange`).
    - Ownership/lifetime semantics (`testOwnership`, `testBehindTheScenesDeletion`, `testUnparenting`, `testReparenting`, `parentDestroyed`, `embedWidgetWindow`).
    - Focus/activation flows (`testActivation`, `testFocus`, `testFocusMultipleContainers`).
    - Reparent/docking/native parenting (`testUnparentReparent`, `testDockWidget`, `testNativeContainerParent`).
    - Platform surface teardown callback (`testPlatformSurfaceEvent`).
  - Platform guards/skips:
    - Several Wayland skips (`testShow`, `testActivation`, `testUnparentReparent`).
    - `cleanup()` asserts `QGuiApplication::topLevelWindows().isEmpty()`.
- **Dependencies:**
  - Qt test framework (`QTest`, `QTRY_*`, wait helpers).
  - GUI/Widgets stack (`QWindow`, `QWidget`, `QMainWindow`, `QDockWidget`, `QLineEdit`, layouts, events).
  - Platform/window-manager behavior (Wayland/XCB specifics).
- **Integration role:** Acts as a regression safety net for containerized native/window embedding in Qt Widgets, including focus, parentage, and destruction edge cases.
- **Risks:**
  - Timing/event-order sensitivity (focus/expose waits, `qWait(100)` on xcb path).
  - Platform variance leads to skips/blacklist coverage gaps.
  - Assertions depend on compositor/window-manager behavior that may differ in CI environments.
- **Study notes:**
  - This file is a good map of expected ownership contracts between container widget and embedded window.
  - Focus tests encode subtle expectations: `QApplication::focusWidget()` should move to container while `QGuiApplication::focusWindow()` points to embedded `QWindow`.
  - Ancestor and docking tests are key for diagnosing geometry/parent propagation regressions.

