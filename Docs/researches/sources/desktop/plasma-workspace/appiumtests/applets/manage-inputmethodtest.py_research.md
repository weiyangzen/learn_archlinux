# Research: sources/desktop/plasma-workspace/appiumtests/applets/manage-inputmethodtest.py

Source group: `group-012409-eca8f00e9746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/CMakeLists.txt`
- **Purpose:** Registers Appium/AT-SPI GUI tests for Plasma applets in CTest.
- **Important symbols/configuration:** `add_test(...)` per script; targeted env overrides via `set_tests_properties(...)`; per-test `TIMEOUT` for slower cases (`digitalclocktest`, `logoutgreetertest`).
- **Dependencies:** `selenium-webdriver-at-spi-run`, Python test scripts, KDE runtime paths (`KDE_INSTALL_FULL_LIBEXECDIR`, `CMAKE_RUNTIME_OUTPUT_DIRECTORY`).
- **Integration role:** Central test manifest tying individual applet tests into build/CI execution.
- **Risks:** Environment-sensitive tests (Wayland vars, custom bus, runtime dir) can fail non-deterministically if infra differs.
- **Study notes:** Good entry point for understanding execution order, special env assumptions, and long-running tests.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/analogclocktest.py`
- **Purpose:** Smoke test for Analog Clock applet visibility.
- **Important symbols/configuration:** `WIDGET_ID="org.kde.plasma.analogclock"`; inherits `PlasmaAppletTest`; `extra_environ` suppresses noisy Qt warnings.
- **Dependencies:** `utils.base_test.PlasmaAppletTest`, Appium locator by accessible name.
- **Integration role:** Minimal regression check that applet launches and exposes expected accessibility label.
- **Risks:** String-based assertion (`"Analog Clock"`) is locale/UI-text fragile.
- **Study notes:** Representative template for simple applet smoke tests.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/appmenutest.py`
- **Purpose:** Validates Global Menu applet behavior, including dynamic menu appearance from a test app.
- **Important symbols/configuration:** `name_has_owner()` D-Bus helper; `KDE_VERSION=6`; runtime dir fallback; conditional startup of `kded6` and `loadModule("appmenu")`.
- **Dependencies:** Appium, Selenium waits, GI (`Gio`, `GLib`), subprocessed helper window.
- **Integration role:** Bridges applet UI checks with session D-Bus service/module state.
- **Risks:** D-Bus timing/startup races; module load assumptions; text-label dependence.
- **Study notes:** Useful example of test-owned session service bootstrap and cleanup discipline.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/appmenutest_window.py`
- **Purpose:** Helper Qt app that exports hidden menu entries (`foo`, `bar`) for appmenu integration testing.
- **Important symbols/configuration:** `QMainWindow` with invisible menu bar; auto-close via `QTimer.singleShot(60000, self.close)`.
- **Dependencies:** PySide6 widgets/core.
- **Integration role:** Synthetic target window used by `appmenutest.py` to drive menu discovery/removal assertions.
- **Risks:** Hidden-menu behavior may vary with platform/theme/Qt changes.
- **Study notes:** Keep aligned with main test’s expected menu names.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/calendartest.py`
- **Purpose:** Smoke test for Calendar applet main tabs/views.
- **Important symbols/configuration:** `WIDGET_ID="org.kde.plasma.calendar"`; checks `"Today"`, `"Days"`, `"Months"`, `"Years"`.
- **Dependencies:** `PlasmaAppletTest`, Appium accessibility names.
- **Integration role:** Basic accessibility/UI-presence sanity for calendar widget.
- **Risks:** Locale-dependent labels; no deeper interaction coverage.
- **Study notes:** Fast validity check; complements deeper digital clock calendar navigation tests.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/cameraindicatortest.py`
- **Purpose:** Tests camera indicator states: unavailable, connected to PipeWire, active streams, multi-camera UI.
- **Important symbols/configuration:** `WIDGET_ID="org.kde.plasma.cameraindicator"`; tracks spawned processes in `process_list`; uses `CMAKE_RUNTIME_OUTPUT_DIRECTORY` for mock binaries.
- **Dependencies:** Appium/Selenium waits, PipeWire/WirePlumber binaries, test tools `pipewiremockcamera` and `pipewirecameraplay`.
- **Integration role:** End-to-end applet verification against media-session runtime behavior.
- **Risks:** Heavy runtime dependence (pipewire state, timing, binary availability); `tearDownClass` asserts non-empty `process_list` (can fail if earlier steps skipped).
- **Study notes:** Good case for process orchestration + UI state assertions over async backend changes.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/clipboarddeadlocktest.py`
- **Purpose:** Regression test for clipboard deadlock/synchronization behavior between normal/system clipboards.
- **Important symbols/configuration:** Launches helper window app; sets `QT_QPA_PLATFORM` dynamically and `LD_PRELOAD` to ASan via `gcc -print-file-name=libasan.so`.
- **Dependencies:** Appium, Selenium `WebDriverWait`, helper script under `clipboardtest/deadlocktestwindow.py`.
- **Integration role:** Targets concurrency/stability bug class rather than only UI rendering.
- **Risks:** ASan preload and platform backend requirements may break in constrained CI images.
- **Study notes:** Useful model for reproducing low-level clipboard races through high-level UI automation.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/clipboardtest.py`
- **Purpose:** Comprehensive functional/regression suite for Klipper/clipboard applet (UI features + D-Bus + MIME/history persistence).
- **Important symbols/configuration:** `TestApplication` (Gtk app) controls clipboard and Appium driver; `klipper_proxy` D-Bus interface; config mutations via `kwriteconfig6`; broad bug-regression coverage (multiple referenced bug scenarios).
- **Dependencies:** Appium/Selenium, Gtk/Gdk/Gio/GLib, sqlite3, OpenCV-like image matching via Appium image APIs, KDE tools (`kquitapp6`, `kwriteconfig6`), optional PySide helpers.
- **Integration role:** Deep integration test spanning UI, D-Bus API, clipboard MIME semantics, persistent storage, and configuration behavior.
- **Risks:** Very timing-sensitive and environment-sensitive (Wayland-only assertions, optional modules, animation waits, flaky retries). Large scope increases maintenance cost.
- **Study notes:** Most critical file for clipboard subsystem behavior; map test blocks to specific bug IDs and MIME/persistence invariants.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/devicenotifiertest.py`
- **Purpose:** Validates Device Notifier applet against mocked UDisks2 devices and actions.
- **Important symbols/configuration:** Inherits `dbusmock.DBusTestCase`; `UDISKS2_TEMPLATE_PATH`; injects `DBUS_SYSTEM_BUS_ADDRESS` into applet process env.
- **Dependencies:** `dbus`, `dbusmock`, Appium, Selenium keys; custom mock template script.
- **Integration role:** Deterministic system-bus simulation for device add/remove/mount/unmount/check/fix workflows.
- **Risks:** Depends on template fidelity vs real UDisks2; assertions use exact English strings.
- **Study notes:** Strong example of isolating hardware-dependent UI with mock system bus.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/digitalclocktest.py`
- **Purpose:** Tests digital clock applet calendar navigation and config dialog pages.
- **Important symbols/configuration:** Inherits `PlasmaAppletTest`; uses current-time XPath for initial readiness; `compareMonthLabel()` handles year/no-year header formatting.
- **Dependencies:** Appium/Selenium waits/keys, `dateutil.relativedelta`, subprocess call to `plasmawindowed --config`.
- **Integration role:** Covers both compact/full representation and settings UI for calendar/time zones/plugins.
- **Risks:** Time-dependent logic and locale-sensitive labels can cause flakiness; short waits in time-zone selector path.
- **Study notes:** Good functional coverage of user flows beyond smoke checks.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/icontest.py`
- **Purpose:** Smoke test for Icon applet launch and visibility.
- **Important symbols/configuration:** `WIDGET_ID="org.kde.plasma.icon"`; simple name lookup `"Icon"`.
- **Dependencies:** `PlasmaAppletTest`, Appium accessibility lookup.
- **Integration role:** Minimal presence check for icon plasmoid.
- **Risks:** Localization/text changes.
- **Study notes:** Same lightweight pattern as analog/lock/inputmethod tests.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/lock_logouttest.py`
- **Purpose:** Smoke test for lock/logout applet action availability.
- **Important symbols/configuration:** `WIDGET_ID="org.kde.plasma.lock_logout"`; checks `"Lock"` and `"Shut down"`.
- **Dependencies:** `PlasmaAppletTest`, Appium.
- **Integration role:** Confirms applet loads and exposes expected primary actions.
- **Risks:** Locale/string drift; doesn’t validate action side effects.
- **Study notes:** Baseline UI availability test only.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/logoutgreetertest.py`
- **Purpose:** Verifies logout greeter button actions emit expected stdout commands.
- **Important symbols/configuration:** Launches `ksmserver-logout-greeter --windowed`; Appium attaches by PID (`app` capability set to process ID); `assertStdOutLine()` inspects final output line.
- **Dependencies:** Appium, subprocess, `KDE_INSTALL_FULL_LIBEXECDIR` env.
- **Integration role:** Behavioral test for action wiring (sleep/hibernate/restart/shutdown).
- **Risks:** `tearDown` ordering is brittle (uses driver after `quit()` for failure screenshot); reliance on exact button labels and stdout protocol.
- **Study notes:** Unique PID-attach pattern, unlike most tests that launch command strings.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/manage-inputmethodtest.py`
- **Purpose:** Smoke test for Input Method applet launch.
- **Important symbols/configuration:** `WIDGET_ID="org.kde.plasma.manage-inputmethod"`; checks `"Input Method"`.
- **Dependencies:** `PlasmaAppletTest`, Appium.
- **Integration role:** Ensures applet is openable and accessible.
- **Risks:** Locale-sensitive label.
- **Study notes:** Minimal regression guard.

## FILE: `sources/desktop/plasma-workspace/appiumtests/applets/systemtraytest.py`
- **Purpose:** Extensive system tray integration suite for XEmbed, StatusNotifierItem, keyboard navigation, and D-Bus-activated plasmoids.
- **Important symbols/configuration:** `XEmbedTrayIcon` thread (Gtk StatusIcon event capture), `StreamReaderThread` for non-blocking proxy logs, `generate_color_block()` image-matching helper, runtime dir for `xembedsniproxy`.
- **Dependencies:** Appium/Selenium advanced pointer/wheel actions, GI Gtk3/Gdk/Gio, OpenCV+NumPy, KDE daemons/tools (`kded6`, `kquitapp6`, `xembedsniproxy`), optional PySide helpers.
- **Integration role:** High-value cross-stack test: tray UI + event routing + D-Bus modules + icon rendering/state transitions.
- **Risks:** High flake surface (timing, rendering delays, screenshot/image matching, compositor/backend differences); conditional paths for Wayland/X11 complicate determinism.
- **Study notes:** Central reference for tray interaction simulation and event-verification strategy; prioritize when investigating tray regressions.

