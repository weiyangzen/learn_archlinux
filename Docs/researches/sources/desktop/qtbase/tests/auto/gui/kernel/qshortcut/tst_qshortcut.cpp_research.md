# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qshortcut/tst_qshortcut.cpp

Source group: `group-016221-6a792712b764`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qshortcut/BLACKLIST`

- **Purpose:** Declares a known test exclusion for specific environments.
- **Important symbols/configuration:** `[windowShortcut]` section marks the `windowShortcut` test function; `wayland` indicates the platform/backend where it is expected to be problematic.
- **Dependencies:** Consumed by Qt test infrastructure that reads blacklist files for conditional skips/expected failures.
- **Integration role:** Acts as CI/test-stability metadata paired with `tst_qshortcut.cpp`, preventing hard failures on known-broken backend behavior.
- **Risks:** Can hide regressions if left stale after backend fixes; mismatch risk with in-test `QEXPECT_FAIL` logic (duplicated suppression paths).
- **Study notes:** Cross-check with QTBUG-120334 status and whether blacklist + runtime expect-fail are both still necessary.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qshortcut/CMakeLists.txt`

- **Purpose:** Build definition for the `tst_qshortcut_kernel` auto test target.
- **Important symbols/configuration:** `qt_internal_add_test(tst_qshortcut_kernel ...)`; source `tst_qshortcut.cpp`; links `Qt::Gui` and `Qt::GuiPrivate`.
- **Dependencies:** Requires Qt test build macros; for standalone mode, requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- **Integration role:** Registers and compiles this test into Qt’s auto-test suite under GUI/kernel shortcut coverage.
- **Risks:** Dependency on `Qt::GuiPrivate` and private headers increases sensitivity to internal API churn.
- **Study notes:** The standalone guard (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`) is standard for tests reused both in-tree and standalone.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qshortcut/tst_qshortcut.cpp`

- **Purpose:** Verifies `QShortcut` behavior for application-wide and window-scoped shortcut contexts in Qt Gui (non-Widgets) windows.
- **Important symbols/configuration:**  
  - Test class `tst_QShortcut` with slots `applicationShortcut()` and `windowShortcut()`.  
  - `QShortcut(Qt::CTRL | Qt::Key_A, this)` + `setContext(Qt::ApplicationShortcut)` + `QSignalSpy` on `activated`.  
  - Platform capability gate via `QGuiApplicationPrivate::platformIntegration()->hasCapability(QPlatformIntegration::WindowActivation)`.  
  - Wayland-specific expected failure: `QEXPECT_FAIL(..., "It failed on Wayland, QTBUG-120334", Abort)`.  
  - Event injection via `QTest::sendKeyEvent(...)`; state checks with `QTRY_VERIFY` / `QTRY_COMPARE`.
- **Dependencies:** Public Qt GUI/Test APIs (`QGuiApplication`, `QShortcut`, `QWindow`, `QTest`, `QSignalSpy`) plus private/internal APIs (`qguiapplication_p.h`, `qplatformintegration.h`).
- **Integration role:** Regression/behavior test guarding shortcut activation semantics across app/window contexts and backend activation behavior.
- **Risks:**  
  - Backend/window-system timing flakiness (`qWaitForWindowActive`, `QTRY_VERIFY` loops).  
  - Private API usage can break with internal refactors.  
  - Wayland behavior is currently known-broken and partially suppressed both here and in blacklist metadata.  
  - Comment notes Qt Gui vs Qt Widgets discrepancy for `Qt::ApplicationShortcut` activation semantics.
- **Study notes:**  
  - `applicationShortcut()` explicitly creates/activates a window despite application context, documenting current practical requirement in Qt Gui.  
  - `windowShortcut()` uses `CTRL+Q` bound to `close()` and verifies visibility transition, making it a direct end-to-end functional check.

