# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qdockwidget/tst_qdockwidget.cpp

Source group: `group-016802-b5e4bd04dcaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qdockwidget/.gitignore`
- **Purpose:** Ignores local test binary `tst_qdockwidget` from this test directory.
- **Important symbols/config:** Single ignore entry, no patterns or wildcards.
- **Dependencies:** None.
- **Integration role:** Keeps build artifacts out of source control for this one auto-test target.
- **Risks:** If target name changes, ignore rule can become stale and produce accidental untracked binaries.
- **Study notes:** Verify naming alignment with CMake target (`tst_qdockwidget`).

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qdockwidget/BLACKLIST`
- **Purpose:** Declares platform-specific expected skips/failures for flaky or known-bug test functions.
- **Important symbols/config:** Sections keyed by test slot names like `[task169808_setFloating]`, `[floatingTabs]`, `[closeAndDelete]`; linked bug tags (for example `QTBUG-87415`, `QTBUG-103091`).
- **Dependencies:** Qt test blacklist mechanism (consumed by Qt’s test runner/CI infra).
- **Integration role:** Stabilizes CI by suppressing known unreliable scenarios on `android`, `arm`, `qnx`, `macos`, `b2qt`.
- **Risks:** Can hide real regressions if entries are not pruned after bug fixes; broad platform masks reduce signal.
- **Study notes:** Track each bug ID closure and remove corresponding blacklist entries quickly; compare with in-code `QSKIP` logic to avoid duplication.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qdockwidget/CMakeLists.txt`
- **Purpose:** Defines build of the `tst_qdockwidget` auto-test.
- **Important symbols/config:** `qt_internal_add_test(tst_qdockwidget ...)`; standalone-test bootstrap path when not building inside full Qt (`find_package(Qt6BuildInternals ... STANDALONE_TEST)`).
- **Dependencies:** Links public and private Qt libs: `Qt::Core`, `Qt::Gui`, `Qt::Widgets` and `*Private` variants.
- **Integration role:** Registers this test in QtBase’s test suite with access to private internals required by advanced dock-layout scenarios.
- **Risks:** Private library linkage means tighter coupling to internal API changes; standalone/internal build mode differences may diverge behavior.
- **Study notes:** If porting externally, private module availability is the first blocker.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qdockwidget/tst_qdockwidget.cpp`
- **Purpose:** Comprehensive behavioral/regression suite for `QDockWidget` and `QMainWindow` docking, floating, tabbing, visibility, close/delete, and state serialization paths.
- **Important symbols/config:**
- `tst_QDockWidget` test class with many slots, including historical bug regressions (`task*`, `taskQTBUG_*`).
- Helper utilities: `hasFeature`, `setFeature`, `dockLocation`, `createTestDock`.
- Internal-only helpers under `QT_BUILD_INTERNAL`: `createTestWidgets`, `unplugAndResize`, `createFloatingTabs`, `moveDockWidget`, `checkFloatingTabs`, xcb warning handler.
- Platform gates: many `QSKIP` branches for `Wayland`, `Windows`, `macOS`, `Android`, `QNX`; macro `qCreateFloatingTabs` centralizes skip/guard behavior.
- Timing/debug tunables: `waitingTime`, `waitBeforeClose`, `dockWidgetLog`.
- **Dependencies:**
- Qt Test framework (`QTest`, `QSignalSpy`, `QTRY_*`).
- Qt Widgets internals (`qdockwidget_p.h`, `qmainwindowlayout_p.h`, `qapplication_p.h`) and private layout/window machinery.
- Event-loop and GUI backend behavior (`QPlatformWindow`, message handler for xcb warnings).
- **Integration role:**
- Protects ABI/behavioral compatibility for user-visible docking interactions and persistence (`saveState`/`restoreState` format and semantics).
- Validates signal contracts (`featuresChanged`, `allowedAreasChanged`, `visibilityChanged`, `dockLocationChanged`, `topLevelChanged`) and non-regression around destruction/lifecycle edge cases.
- Exercises floating-tab group windows (`QDockWidgetGroupWindow`) and parent/child consistency in complex drag workflows.
- **Risks:**
- High flakiness sensitivity due to synthetic mouse drag/raise/expose timing and window-manager differences.
- Private API coupling means refactors in dock layout internals can break tests even when public API seems unchanged.
- Blacklist + `QSKIP` layering can obscure true pass/fail coverage.
- Serialization byte-array checks are brittle to intentional format evolution if not versioned/migrated carefully.
- **Study notes:**
- Focus first on `saveAndRestore()`, `floatingTabs()`, `closeAndDelete()` as highest integration complexity.
- Distinguish public-API assertions from internal-structure assertions when triaging failures.
- For platform failures, inspect skip conditions, `platformSupportingRaise`, and xcb warning path before debugging dock logic.

