# Research: sources/desktop/qtbase/tests/auto/other/macgui/CMakeLists.txt

Source group: `group-016429-46d3ba8ea103`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/other/macgui/.gitignore`
- **Purpose:** Ignore local test binary output for this test directory.
- **Important symbols/configuration:** `tst_macgui` (the built test executable name).
- **Dependencies:** None at runtime; tied to build artifact naming from CMake.
- **Integration role:** Keeps repo clean when building/running `tst_macgui` locally.
- **Risks:** If executable name changes, ignore rule may go stale.
- **Study notes:** Confirms this folder is intended to produce a single test target named `tst_macgui`.

### `sources/desktop/qtbase/tests/auto/other/macgui/BLACKLIST`
- **Purpose:** Mark known-problematic test case/platform combinations.
- **Important symbols/configuration:** `[scrollbarPainting]` section with `macos`.
- **Dependencies:** Qt test blacklist mechanism used by CI/test runner.
- **Integration role:** Prevents `scrollbarPainting` from gating macOS runs.
- **Risks:** Reduces coverage on macOS for scrollbar rendering regressions.
- **Study notes:** Track linked bug/root cause before removing blacklist entry.

### `sources/desktop/qtbase/tests/auto/other/macgui/CMakeLists.txt`
- **Purpose:** Define and gate the `tst_macgui` test target.
- **Important symbols/configuration:**
- `if(NOT APPLE) return()` and `if(NOT TARGET Qt::Widgets) return()` hard-gate build.
- `qt_internal_add_test(tst_macgui ...)` with sources `guitest.cpp/.h`, `tst_macgui.cpp`.
- `NO_PCH_SOURCES guitest.cpp` because it undefines `QT_NO_FOREACH`.
- Links `Qt::CorePrivate`, `Qt::WidgetsPrivate`; on `MACOS`, also `${FWApplicationServices}`.
- **Dependencies:** Qt internal test infra (`Qt6BuildInternals` in standalone mode), Widgets module, macOS ApplicationServices framework.
- **Integration role:** Wires this as a Qt internal auto-test focused on macOS GUI behavior.
- **Risks:** Private Qt libs make it sensitive to internal API churn.
- **Study notes:** `APPLE` + `MACOS` scopes matter: build is Apple-only, extra framework linkage is macOS-specific.

### `sources/desktop/qtbase/tests/auto/other/macgui/guitest.cpp`
- **Purpose:** Shared helper implementation for GUI/accessibility-driven tests and native click simulation.
- **Important symbols/configuration:**
- `WidgetNavigator` searches accessibility tree (`recursiveSearch`, `find`, `printAll`).
- `NativeEvents::mouseClick` (macOS) posts down/up CGEvents via `ApplicationServices`.
- `GuiTester` action sequencing (`DelayedAction`, `ClickLaterAction`, `clickLater`, timer-driven chain).
- Pixel helpers: `checkPixel` (tolerance `allowedDiff = 20`), `isFilled`, `isContent`.
- **Dependencies:** Qt accessibility (`QAccessibleInterface`), widgets/event loop/timers, `QTestEventLoop`, macOS CoreGraphics event APIs.
- **Integration role:** Test utility layer used by `tst_macgui.cpp` to automate clicks and verify rendered output.
- **Risks:**
- macOS-only native click path; non-mac builds intentionally error for that symbol.
- Accessibility-name lookups are localization/style dependent.
- Pixel tests can be flaky across rendering/backing-scale/compositor differences.
- Raw pointers and legacy patterns (`Q_FOREACH`, `return 0`) increase maintenance fragility.
- **Study notes:** `recursiveSearch` is iterative DFS via `QStack`; click scheduling is asynchronous and assumes event-loop timing.

### `sources/desktop/qtbase/tests/auto/other/macgui/guitest.h`
- **Purpose:** Declarations for reusable GUI test helpers.
- **Important symbols/configuration:**
- `TestBase` predicate interface for accessibility node matching.
- `WidgetNavigator` API for traversal/search.
- `NativeEvents::mouseClick` declaration (platform-specific implementation).
- `ColorWidget` paints solid background, used as controlled visual surface.
- `DelayedAction`/`ClickLaterAction` and `GuiTester` orchestration API.
- `GuiTester::Directions` flags (`Horizontal`, `Vertical`, `HorizontalAndVertical`).
- **Dependencies:** Qt Widgets, Qt Accessibility, QObject slots/signals, QPainter.
- **Integration role:** Shared contract consumed by macgui tests.
- **Risks:** Header comments and API indicate legacy usage; direct pointer ownership needs careful lifecycle handling.
- **Study notes:** `GuiTester` intentionally exposes protected helpers for subclasses (`tst_MacGui`).

### `sources/desktop/qtbase/tests/auto/other/macgui/tst_macgui.cpp`
- **Purpose:** macOS GUI regression tests for widget painting, modality/z-order, and spinbox button behavior.
- **Important symbols/configuration:**
- Test class `tst_MacGui : GuiTester` with slots:
- `scrollbarPainting`
- `dummy`
- `splashScreenModality`
- `nonModalOrder`
- `spinBoxArrowButtons`
- `grabWindowContents()` checks `QPlatformIntegration::ScreenWindowGrabbing` before `QScreen::grabWindow`.
- Uses private API include `qguiapplication_p.h`.
- `QSKIP("QTBUG-35169")` disables `splashScreenModality`.
- `QEXPECT_FAIL("", "QTBUG-26372", Abort);` documents expected failure path in spinbox test.
- **Dependencies:** Qt Test, Widgets (`QSplashScreen`, `QMessageBox`, `QScrollBar`, `QSpinBox`, `QDialog`), QPA/private QtGui internals, helpers from `guitest.h`.
- **Integration role:** Concrete auto-tests running under Qt’s test harness (`QTEST_MAIN`), guarded/build-linked by the CMake file.
- **Risks:**
- Timing-sensitive waits (`qWait`, event-loop timeouts) can be flaky.
- Accessibility string `"OK"`/`"Less"` may vary by locale/platform behavior.
- One case blacklisted externally; one case skipped in-code; effective coverage is reduced.
- Expected-fail path may hide regressions if not revisited with bug fixes.
- **Study notes:** `dummy()` is a harness stabilization workaround (comment references flaky first event-loop test), indicating historical CI/environment sensitivity.

