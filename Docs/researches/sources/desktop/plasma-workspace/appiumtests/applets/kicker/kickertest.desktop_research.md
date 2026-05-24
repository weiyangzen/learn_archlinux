# Research: sources/desktop/plasma-workspace/appiumtests/applets/kicker/kickertest.desktop

Source group: `group-012412-d44e126cd9a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/appiumtests/applets/kicker/CMakeLists.txt`
- Purpose: Registers and configures the `kicker_favoritetest` automated test run for the Kicker applet using `selenium-webdriver-at-spi-run` + Python harness.
- Important symbols/configuration: `add_test(...)` defines command; `execute_process(gcc -print-file-name=libasan.so)` resolves ASan runtime path; `set_tests_properties` sets `TIMEOUT 120` and injects env vars.
- Dependencies: `gcc` (for `libasan.so` lookup), `selenium-webdriver-at-spi-run`, `kactivitymanagerd` path via `${KDE_INSTALL_FULL_LIBEXECDIR}`, Qt `qmltestrunner` target.
- Integration role: Bridges CTest to the Python+QML test pipeline and ensures runtime env (`LD_PRELOAD`, `USE_CUSTOM_BUS`, `QMLTEST_EXEC`) is consistent.
- Risks: Hard dependency on GCC layout for `libasan.so`; env string is dense and brittle; test timeout may be tight on slow CI.
- Study notes: `USE_CUSTOM_BUS=1` is a contract with `favoritetest.py` (`assert` in `__main__`).

## `sources/desktop/plasma-workspace/appiumtests/applets/kicker/applications.menu`
- Purpose: Supplies a deterministic freedesktop menu definition used by tests to control app categorization and visibility behavior.
- Important symbols/configuration: Root `<Menu>` with `<DefaultAppDirs/>`, `<DefaultMergeDirs/>`, explicit category trees (`Development`, `Games`, `Utilities`, etc.), exclusion rules (`<Not>` blocks), and `<MergeFile>applications-kmenuedit.menu</MergeFile>`.
- Dependencies: XDG menu spec (`menu.dtd`), `.directory` metadata files (`kf5-*.directory`), desktop entry category tags.
- Integration role: Copied by `favoritetest.py` into `~/.config/menus` before rebuilding sycoca so Kicker sees known menu structure during tests.
- Risks: Category filters are complex and easy to regress; distro-specific categories (e.g., `X-SuSE-YaST`) may not generalize; missing `.directory` files can alter display.
- Study notes: Critical for reproducing “invalid favorite entry” behavior since DB rebuild validity depends on menu/app resolution.

## `sources/desktop/plasma-workspace/appiumtests/applets/kicker/favoritetest.py`
- Purpose: End-to-end unittest harness that prepares desktop entries, starts `kactivitymanagerd`, exposes DBus hooks, and runs `favoritetest.qml`.
- Important symbols/configuration: `KDE_VERSION=6`; `KACTIVITYMANAGERD_PATH`/`QMLTEST_EXEC` env overrides; `name_has_owner`; `build_ksycoca`; `start_kactivitymanagerd`; `TestDBusInterface` methods `DeleteAndRebuildDatabase1/2`; `KickerTest.test_qml`.
- Dependencies: `gi.repository` (`Gio`, `GLib`), external binaries (`kbuildsycoca6`, `kactivitymanagerd`, `qmltestrunner6`), helper `GLibMainLoopThread`, session D-Bus.
- Integration role: Orchestrator between filesystem fixture setup, DBus-driven mutation events, and QtTest assertions executed in QML.
- Risks: Uses `assert` for control flow (can be stripped with Python `-O`); direct `os.remove` assumes files exist; `XDG_DATA_DIRS` append assumes variable pre-set; fixed startup polling window for `kactivitymanagerd`.
- Study notes: Two duplicate desktop entries (user data + temp dir) intentionally test de-dup/invalid handling when one then both are removed and sycoca rebuilt.

## `sources/desktop/plasma-workspace/appiumtests/applets/kicker/favoritetest.qml`
- Purpose: QtTest test logic validating Kicker favorites add/remove behavior and resilience when desktop entries become invalid.
- Important symbols/configuration: `TestCase` with `init/cleanup`; test methods `test_add_remove_favorite`, `test_hide_invalid_entries`; DBus async calls to `org.kde.kickertest`; `Kicker.RootModel` with `favoritesModel.initForClient(...)`.
- Dependencies: `QtQuick`, `QtTest`, `org.kde.plasma.workspace.dbus`, `org.kde.plasma.private.kicker`, running DBus service from Python harness.
- Integration role: Consumes DBus methods exposed by `favoritetest.py` to trigger controlled backend state changes while asserting UI model behavior.
- Risks: Timing sensitivity (`wait(3000)`); async second DBus call does not wait on reply object; depends on name rendering fallback chain in delegate text expression.
- Study notes: `autoPopulate: false` and explicit `favoritesModel` client id isolate this test from user state.

## `sources/desktop/plasma-workspace/appiumtests/applets/kicker/kickertest.desktop`
- Purpose: Fixture desktop entry used as the favorite target (`applications:kickertest.desktop`) in tests.
- Important symbols/configuration: Stable `Name`/`Comment` values (`DONT TRANSLATE TEST ONLY`), `Exec=xterm`, `Type=Application`, `Categories=Game;`, many locale variants including `x-test`.
- Dependencies: XDG desktop entry parser and sycoca indexing; category mapping in `applications.menu`.
- Integration role: Primary artifact inserted into two application directories, then deleted in phases to test invalid favorite pruning.
- Risks: Locale entries with blank values (`sv`) could expose localization edge behavior; `Exec=xterm` assumes availability if launch path were ever exercised.
- Study notes: Intentional anti-translation text helps assertions remain stable across locales (`LC_ALL` forced to `en_US.UTF-8` in harness).

