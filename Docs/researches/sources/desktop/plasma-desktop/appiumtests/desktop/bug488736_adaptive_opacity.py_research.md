# Research: sources/desktop/plasma-desktop/appiumtests/desktop/bug488736_adaptive_opacity.py

Source group: `group-011734-6fbcaa91f4e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/plasma-desktop/appiumtests/desktop/CMakeLists.txt
- **Purpose**: Registers desktop Appium/AT-SPI regression tests with CTest and sets per-test runtime environment/timeouts.
- **Important symbols/config**:
  - `add_test(...)` entries: `desktoptest`, `folderviewtest`, `bug472909test_wayland`, `bug476968test`, `bug482267test`, `panel_focus_test`.
  - `selenium-webdriver-at-spi-run` wrapper used for most Python tests; `bug482267.py` runs directly.
  - Environment knobs: `KACTIVITYMANAGERD_PATH`, `CMAKE_BINARY_DIR`, `GDK_BACKEND=wayland`, `GSK_RENDERER=cairo`, `USE_CUSTOM_BUS=1`, `TEST_WITHOUT_GLOBAL_SHORTCUT=0`.
  - Timeouts: mostly `300s`, bug regressions up to `600s`.
- **Dependencies**: CMake/CTest, Appium AT-SPI runner, Python test scripts, KDE runtime binaries (`kactivitymanagerd`).
- **Integration role**: Entry point that wires Python integration tests into CI.
- **Risks**: Hardcoded env assumptions (Wayland/cairo/custom bus) can cause platform-specific flakes.
- **Study notes**: Start here to understand which tests run in CI and under what environment.

## sources/desktop/plasma-desktop/appiumtests/desktop/applications.menu
- **Purpose**: Test menu definition (freedesktop `.menu` XML) used to build deterministic application menu layout/categories during tests.
- **Important symbols/config**:
  - Root `<Menu><Name>Applications</Name>...`.
  - Extensive category-based `<Include>/<Not>/<And>/<Or>` rules.
  - Explicit submenus (`Development`, `Science`, `Education`, `Games`, `Internet`, etc.).
  - Merge hooks: `<DefaultMergeDirs/>` and `<MergeFile>applications-kmenuedit.menu</MergeFile>`.
- **Dependencies**: freedesktop menu spec, `.directory` metadata files, desktop entry category taxonomy.
- **Integration role**: Copied by test harness into user config, then consumed by `kactivitymanagerd`/sycoca rebuild to control launcher/menu behavior.
- **Risks**: Category filters are complex; small edits can silently hide/show apps and break UI assertions.
- **Study notes**: Compare category logic with failing launcher/menu tests before touching runtime code.

## sources/desktop/plasma-desktop/appiumtests/desktop/bug472909.py
- **Purpose**: Regression test for focus restoration when Kickoff/application launcher is toggled via Meta shortcut.
- **Important symbols/config**:
  - `Bug472909Test` with `setUpClass/tearDownClass`.
  - Uses `start_plasmashell()` from `desktoptest`.
  - Queries global shortcuts via D-Bus `org.kde.kglobalaccel.Component.allShortcutInfos`.
  - Invokes launcher shortcut via `invokeShortcut`.
  - Launches helper GTK window script `bug472909_activewindow.py` and asserts label transitions (`Active Window`/`Inactive Window`).
- **Dependencies**: Appium, Selenium waits, Gio/GLib D-Bus, plasmashell + kglobalaccel, Wayland environment.
- **Integration role**: End-to-end UI + global shortcut behavior validation.
- **Risks**: Timing-sensitive focus assertions; depends on naming/localization and D-Bus response format.
- **Study notes**: Shows pattern used across suite for “global shortcut via D-Bus because Appium cannot send global combos”.

## sources/desktop/plasma-desktop/appiumtests/desktop/bug472909_activewindow.py
- **Purpose**: Minimal GTK4 test window used by `bug472909.py` to expose active/inactive focus state.
- **Important symbols/config**:
  - `TestWindow` with button label updated on `notify::is-active`.
  - Auto-close timeout `60s`.
- **Dependencies**: PyGObject GTK4/GLib.
- **Integration role**: Controlled foreground window for focus-stealing/focus-restoration checks.
- **Risks**: UI text labels are test assertions; renaming breaks upstream test.
- **Study notes**: Keep helper app behavior deterministic and simple to reduce flaky focus tests.

## sources/desktop/plasma-desktop/appiumtests/desktop/bug476968.py
- **Purpose**: Regression test for plasmashell crash path in System Tray settings configure flow.
- **Important symbols/config**:
  - Starts `kactivitymanagerd`/`kded`, then launches `plasmashell -p org.kde.plasma.desktop --no-respawn`.
  - UI path: `Show hidden icons` → `Configure System Tray...` → `Entries` → `Configure Camera Indicator...`.
  - Validates old window closes and `Camera Indicator Settings` appears.
- **Dependencies**: Appium/Selenium, desktop service startup helpers.
- **Integration role**: Guards against crash/regression in applet config action handling.
- **Risks**: String-based element lookup and UI flow may vary with component renames.
- **Study notes**: Good example of crash regression encoded as “navigation completes + new dialog exists”.

## sources/desktop/plasma-desktop/appiumtests/desktop/bug482267.py
- **Purpose**: Regression for slow startup/Picture-of-the-day path; verifies desktop readiness signaling to KSplash.
- **Important symbols/config**:
  - Isolated XDG dirs via `TemporaryDirectory` to avoid host contamination.
  - `GLibMainLoopThread` for async D-Bus serving.
  - `OrgKdeKSplash` mock D-Bus service implementing `org.kde.KSplash.setStage`.
  - Uses `setWallpaper(org.kde.color)` then image matching (OpenCV + NumPy) to confirm red wallpaper.
  - Restarts plasmashell and asserts KSplash stage becomes `"desktop"`.
  - Guard: runs only when `KDECI_BUILD` is set.
- **Dependencies**: Gio/GLib D-Bus, OpenCV, NumPy, external `import` screenshot tool (ImageMagick), KDE binaries.
- **Integration role**: Cross-component startup contract test (ShellCorona ↔ KSplash) plus wallpaper readiness behavior.
- **Risks**: Heavy timing/external-tool dependencies; screenshot matching can be environment-sensitive.
- **Study notes**: Contains advanced local D-Bus mock pattern reusable for protocol-level tests.

## sources/desktop/plasma-desktop/appiumtests/desktop/bug488736_adaptive_opacity.py
- **Purpose**: Helper GTK4 app that opens a maximized tiny window for adaptive panel opacity testing.
- **Important symbols/config**:
  - Window title `Bug488736Test`, `set_default_size(10,10)`, `maximize()`, auto-quit after `60s`.
- **Dependencies**: GTK4/GLib.
- **Integration role**: Foreground maximized-window fixture for screenshot-based opacity assertions in `desktoptest.py`.
- **Risks**: Relies on compositor/window manager behavior for maximize timing.
- **Study notes**: Keep as a minimal fixture to isolate panel translucency behavior.

## sources/desktop/plasma-desktop/appiumtests/desktop/desktoptest.py
- **Purpose**: Main desktop integration test suite plus shared process/bootstrap utilities.
- **Important symbols/config**:
  - Helpers: `name_has_owner`, `build_ksycoca`, `start_kactivitymanagerd`, `start_kded`, `start_plasmashell`.
  - Constants: `KACTIVITYMANAGERD_PATH`, `KACTIVITYMANAGERD_SERVICE_NAME`, `PLASMASHELL_SERVICE_NAME`, `KDE_VERSION`.
  - Tests cover panel readiness, wallpaper config dialog flows, task manager shortcut activation, accent-color query loop, touch long-press edit mode, adaptive panel opacity (bug488736), etc.
  - Uses D-Bus script evaluation (`evaluateScript`) for direct shell manipulation in tests.
- **Dependencies**: Appium/Selenium, GI (Gtk/Gio/GLib/GdkPixbuf), OpenCV, subprocess-launched KDE daemons, helper scripts.
- **Integration role**: Core E2E regression harness for plasmashell desktop behavior.
- **Risks**: High flake surface from UI timing, localized labels, compositor state, and hard sleeps.
- **Study notes**: This file defines reusable startup patterns and most test idioms used by sibling regression files.

## sources/desktop/plasma-desktop/appiumtests/desktop/desktoptest_testwindow.py
- **Purpose**: Provides test fixture app and temporary `.desktop` entry generator for launcher/task-manager tests.
- **Important symbols/config**:
  - `DesktopFileWrapper`: creates/removes desktop entry and icon under XDG data dirs.
  - Sets `APPLICATION_ID=org.kde.testwindow`, `APPLICATION_NAME=Software Center`.
  - Calls `kbuildsycoca6` after creation.
  - GTK app window button label `Install Software`.
- **Dependencies**: GLib/GdkPixbuf/GTK4, filesystem ops, `kbuildsycoca`.
- **Integration role**: Enables deterministic launcher item creation for tests like Meta+number activation.
- **Risks**: Direct file removal in `__exit__` assumes files still exist; leftover artifacts can affect later runs.
- **Study notes**: Useful utility for crafting synthetic launch targets without external app dependencies.

## sources/desktop/plasma-desktop/appiumtests/desktop/folderviewtest.py
- **Purpose**: Tests folder view desktop layout behavior and icon preview/update responsiveness.
- **Important symbols/config**:
  - Creates `test.png` in desktop dir and asserts it appears.
  - Screenshot + image occurrence check (`find_image_occurrence`) using generated red image.
  - Creates `test.txt` and asserts immediate visibility (bug469260 regression).
- **Dependencies**: Appium/Selenium, GI (Gdk/GdkPixbuf/GLib), NumPy, plasmashell/kded/kactivitymanagerd startup.
- **Integration role**: Validates file-system-to-UI synchronization and preview rendering.
- **Risks**: Desktop path/environment differences; image matching can be brittle.
- **Study notes**: Combines accessibility-name checks with visual verification for stronger coverage.

## sources/desktop/plasma-desktop/appiumtests/desktop/panelfocustest.py
- **Purpose**: Verifies panel keyboard focus behavior and focus shortcut setup/invocation.
- **Important symbols/config**:
  - `test_0`: clicking “Peek at Desktop” should not show panel focus indicator.
  - `test_1`: configures focus shortcut via context menu, detects new shortcut ID by diffing `allShortcutInfos`, invokes via D-Bus, expects `Panel Focus Indicator`.
  - Uses `start_plasmashell()` but teardown only quits WebDriver (does not explicitly stop spawned processes).
- **Dependencies**: Appium/Selenium, Gio/GLib D-Bus, ActionChains keyboard/context interactions.
- **Integration role**: Regression guard for panel focus and shortcut plumbing.
- **Risks**: Context-menu keyboard navigation is timing fragile; teardown asymmetry may leak processes across runs.
- **Study notes**: Shortcut-ID diffing strategy is a practical pattern when direct key injection is unreliable.

