# Research: sources/desktop/plasma-desktop/appiumtests/applets/taskmanager_visiblelabel.py

Source group: `group-011732-6569da2b4f36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/appiumtests/applets/CMakeLists.txt`

**Purpose**
- Registers Appium/AT-SPI UI tests for Plasma applets in CTest.

**Important Symbols / Configuration**
- `add_test(NAME kickofftest ...)` runs `kickofftest/kickofftest.py` via `selenium-webdriver-at-spi-run --failfast`.
- `add_test(NAME taskmanagertest ...)` runs `taskmanagertest.py --failfast`.
- `add_test(NAME taskmanager_visiblelabeltest ...)` runs `taskmanager_visiblelabel.py`.
- `set_tests_properties(... TIMEOUT 120 ...)` sets a 120s timeout for all three.
- `ENVIRONMENT` for `kickofftest` and `taskmanagertest`:
  - `USE_CUSTOM_BUS=1`
  - `KACTIVITYMANAGERD_PATH=${KDE_INSTALL_FULL_LIBEXECDIR}/kactivitymanagerd`

**Dependencies**
- CTest/CMake test infrastructure.
- `selenium-webdriver-at-spi-run` runner.
- KDE install layout variable `KDE_INSTALL_FULL_LIBEXECDIR`.

**Integration Role**
- Connects Python UI tests into repo-wide CI/test execution.
- Ensures tests requiring activity manager can find/use a controlled `kactivitymanagerd`.

**Risks**
- Fixed timeout (120s) may be flaky on slow CI.
- `taskmanager_visiblelabeltest` lacks custom bus/activity-manager env, so behavior differs from the other taskmanager test path.

**Study Notes**
- This file is orchestration-only: no assertions, only execution wiring and env isolation choices.


## FILE: `sources/desktop/plasma-desktop/appiumtests/applets/taskmanager_visiblelabel.py`

**Purpose**
- Verifies task manager label rendering stays visible and within panel bounds (regression test around grouped-dialog/label behavior).

**Important Symbols / Configuration**
- `WIDGET_ID = "org.kde.plasma.taskmanager"`.
- App launch capability:
  - `plasmoidviewer -a org.kde.plasma.taskmanager -c org.kde.panel -f vertical --size 120x500`
- Appium capability `timeouts={'implicit': 10000}` and `LC_ALL=en_US.UTF-8`.
- Test method `test_1_bug487023_group_dialog`:
  - launches helper window script from `../desktop/desktoptest_testwindow.py`
  - sets env: `GDK_BACKEND=wayland`, `GSK_RENDERER=cairo`, `AT_SPI_BUS_ADDRESS=org:foo=bar` (disables AT-SPI for helper window)
  - asserts `0 < x + width < 120` for `"Test Window-labelhint"` element rect.

**Dependencies**
- Python `unittest`, `subprocess`, `os`.
- Appium Python client + Selenium waits/conditions.
- External Appium server on `http://127.0.0.1:4723`.
- `plasmoidviewer`.
- Helper desktop test window script.
- `pyatspi` is imported but unused in this file body.

**Integration Role**
- Focused geometry/visibility regression guard for the task manager in a narrow vertical panel context.
- Complements broader behavior tests in `taskmanagertest.py`.

**Risks**
- Hardcoded panel width (`120`) and locale can make assertions brittle across scaling/theme/font differences.
- Uses implicit wait + explicit waits; mixed strategy can hide timing issues.
- Unused imports (`time`, `WebElement`, `pyatspi`) suggest drift and possible maintenance noise.

**Study Notes**
- Key behavioral check is geometric (`x + width`) rather than only “is displayed”, which catches clipping/out-of-bounds regressions.


## FILE: `sources/desktop/plasma-desktop/appiumtests/applets/taskmanagertest.py`

**Purpose**
- End-to-end Appium test suite for task manager widget behavior: launch, badge count updates, and grouped-task dialog interaction.

**Important Symbols / Configuration**
- `WIDGET_ID = "org.kde.plasma.taskmanager"`, `KDE_VERSION = 6`.
- Helper imports from sibling desktop test tooling:
  - `DesktopFileWrapper` (creates app metadata/executable wrapper)
  - `start_kactivitymanagerd` (controlled activity manager process)
- `setUpClass`:
  - starts wrapper + `kactivitymanagerd`
  - launches app with `plasmawindowed -p org.kde.plasma.desktop org.kde.plasma.taskmanager`
  - sets env capabilities including extensive `QT_LOGGING_RULES` and `QT_FATAL_WARNINGS=0`.
- `tearDownClass`:
  - `kquitapp6 plasmawindowed`, loop-check exit with `pidof`, then `driver.quit()`
  - terminates `kactivitymanagerd` if started.
- Tests:
  - `test_0_open`: verifies widget presence (`"Icons-and-Text Task Manager"`).
  - `test_1_badge_count`: spawns test window, emits Unity LauncherEntry DBus `Update` signal with `count` / `count-visible` via `Gio/GLib.Variant`, asserts badge appears/hides.
  - `test_2_bug487023_group_dialog`: opens widget config, changes grouped-click behavior to textual list, enables grouping option, spawns two windows, asserts group dialog shows two `"Test Window"` entries.

**Dependencies**
- Appium + Selenium wait stack.
- `gi.repository` (`Gio`, `GLib`) for DBus signaling.
- KDE runtime tools: `plasmawindowed`, `kquitapp6`, `pidof`.
- Session DBus and canonical launcher-entry signal contract.
- Local desktop test utilities in `../desktop`.

**Integration Role**
- Primary behavioral regression suite for task manager applet interactions and DBus-driven badge logic.
- Exercises both config UI workflow and runtime grouping behavior.

**Risks**
- Heavy reliance on accessible names (`"Behavior"`, `"Cycles through tasks"`, `"Shows textual list"`, etc.) makes tests fragile under UI text/i18n changes.
- Multiple repeated `combobox_element.click()` calls imply timing/workaround behavior that may be flaky.
- Global `os.environ` mutation in `setUpClass` can leak state if tests are extended in-process.
- Process cleanup is best-effort; if `plasmawindowed` shutdown lags beyond loop, residual state may affect subsequent tests.

**Study Notes**
- This suite mixes UI automation and protocol-level stimulus (DBus), giving stronger coverage than UI-only tests.
- `DesktopFileWrapper` is central for predictable application identity (`APPLICATION_ID`) used in launcher-entry badge routing.

