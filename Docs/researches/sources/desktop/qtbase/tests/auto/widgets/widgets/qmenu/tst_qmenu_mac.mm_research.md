# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qmenu/tst_qmenu_mac.mm

Source group: `group-016818-9794530e2512`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenu/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qmenu` for this test directory.
- **Important config/symbols:** Single entry `tst_qmenu`.
- **Dependencies:** Depends on Qt test build output naming convention.
- **Integration role:** Keeps repo clean when running the local `qmenu` autotest target.
- **Risks:** If build artifact name changes, ignore rule may become stale.
- **Study notes:** Minimal file; confirms this folder is intended to produce one primary test executable.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenu/BLACKLIST`
- **Purpose:** Declares platform/CI-specific expected failures or skips for unstable/known-broken test cases.
- **Important config/symbols:** Test-case sections like `[task258920_mouseBorder]`, `[tearOff]`, `[focus]`, with platform tags (`macos`, `android`, `wayland`, `windows-10 ci`) and QTBUG references.
- **Dependencies:** Qt test blacklist mechanism; platform plugins and CI environments.
- **Integration role:** Stabilizes CI by suppressing known nondeterministic or platform-limited failures while preserving test coverage elsewhere.
- **Risks:** Can hide regressions if entries are not revisited; comments suggest cursor/input simulation limits and Wayland popup constraints are recurring causes.
- **Study notes:** QTBUG IDs are the traceability anchors; useful entry point for triaging why a test is unreliable on specific backends.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenu/CMakeLists.txt`
- **Purpose:** Defines the `tst_qmenu` autotest target and platform-specific build behavior.
- **Important config/symbols:** `qt_internal_add_test(tst_qmenu ...)`; links `Qt::Gui`, `Qt::Widgets`, `Qt::GuiPrivate`, `Qt::WidgetsPrivate`, `Qt::TestPrivate`; conditionally adds `tst_qmenu_mac.mm` on macOS; adds `QTEST_QPA_MOUSE_HANDLING` on non-macOS.
- **Dependencies:** Qt internal test infrastructure (`Qt6BuildInternals`, `qt_internal_add_test`), private Qt modules, Objective-C runtime (`objc`) for macOS native-menu checks.
- **Integration role:** Connects cross-platform C++ test body with macOS-specific Objective-C++ verification.
- **Risks:** Private module linkage means internal API churn can break build/tests; conditional compile path differences can mask backend-specific issues.
- **Study notes:** Non-standalone and standalone test build modes are both handled.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenu/tst_qmenu.cpp`
- **Purpose:** Large regression and behavior test suite for `QMenu` (navigation, focus, geometry, tear-off menus, widget actions, shortcuts, multi-screen behavior, transient parenting, and many QTBUG repros).
- **Important symbols/configuration:**
- `tst_QMenu` test class with many `private slots` as test cases.
- Helpers: `MenuMetrics`, `getTornOffMenu()`, `isPlatformWayland()`, custom local subclasses (`SubMenuPositionExecMenu`, `Menu258920`, etc.) for targeted behavior checks.
- Uses `Q_DECLARE_METATYPE` and `_data()` patterns for data-driven tests.
- Frequent platform guards: `#ifdef Q_OS_MACOS`, `#ifdef Q_OS_ANDROID`, `QT_CONFIG(shortcut)`, and runtime capability checks via `QPlatformIntegration::WindowActivation`.
- Constructor disables UI effects (`UI_FadeTooltip`, `UI_AnimateMenu`, `UI_AnimateTooltip`) to reduce timing variance.
- **Dependencies:** `QtTest` + private helpers (`qtesthelpers_p.h`), Widgets/Gui private APIs (`qapplication_p.h`, `qmenu_p.h`, `qguiapplication_p.h`), platform theme/integration QPA headers.
- **Integration role:** Serves as the main safety net for `QMenu` behavior across platforms/backends and for historical bug regressions (many `QTBUG_*` named tests).
- **Risks:**
- High flakiness surface: real mouse movement, timing (`qWait`, `QTRY_*`, timers), window manager behavior, multi-screen assumptions.
- Backend-specific semantics (Wayland popup grabs, macOS native menu behavior, Android hangs) cause many skips/blacklist entries.
- Private API coupling can break with internal refactors.
- Some tests intentionally skip when environment capability is missing, reducing effective coverage in headless/minimal setups.
- **Study notes:**
- Named tests map directly to bug history; quickest way to understand intent is by QTBUG ID.
- Geometry assertions rely on style metrics (`PM_Menu*`, overlap, margins/padding) and are sensitive to style/plugin differences.
- Widget-action tests are particularly important for crash/lifecycle edge cases (trigger/close/delete ordering).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmenu/tst_qmenu_mac.mm`
- **Purpose:** macOS-specific check for ampersand/mnemonic stripping in native `NSMenu` titles (`QTBUG-37933` path).
- **Important symbols/configuration:** `tst_qmenu_QTBUG_37933_ampersands()`; uses `QFETCH` data from C++ file; `QMenu::toNSMenu()` then inspects `NSMenuItem` title.
- **Dependencies:** AppKit (`NSMenu`, `NSMenuItem`), Objective-C++ compilation, Qt macOS native menu bridge.
- **Integration role:** Complements cross-platform tests with direct native-menu assertion impossible in pure C++ cross-platform layer.
- **Risks:** Tightly tied to Cocoa bridge behavior; any changes in mnemonic handling or native conversion can break expectations.
- **Study notes:** Clean split: test data and invocation live in `tst_qmenu.cpp`, native validation lives here.

