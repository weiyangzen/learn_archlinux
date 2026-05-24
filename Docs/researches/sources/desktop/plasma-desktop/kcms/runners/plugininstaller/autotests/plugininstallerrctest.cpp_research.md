# Research: sources/desktop/plasma-desktop/kcms/runners/plugininstaller/autotests/plugininstallerrctest.cpp

Source group: `group-011910-c0ce547ada97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/autotests/CMakeLists.txt`

**Purpose**
- Defines the autotest target for the plugin installer RC test.

**Important symbols/configuration**
- `ecm_add_test(plugininstallerrctest.cpp)`: creates a Qt/KF test executable from the source.
- `target_link_libraries(plugininstallerrctest Qt::Test)`: links Qt Test framework only (minimal unit/integration test deps).

**Dependencies**
- KDE ECM CMake macros (`ecm_add_test`).
- Qt Test module (`Qt::Test`).

**Integration role**
- Hooks the test into the build/test pipeline so CI can execute plugin installer behavior checks.

**Risks**
- Very lean linkage: if test source starts using more Qt/KF modules without updating link libs, build/link failures can occur.
- Relies on ECM macro availability in the parent project configuration.

**Study notes**
- This file is intentionally minimal; most behavior is in the C++ test.
- Useful as a pattern for single-source Qt autotests in Plasma components.

---

### FILE: `sources/desktop/plasma-desktop/kcms/runners/plugininstaller/autotests/plugininstallerrctest.cpp`

**Purpose**
- End-to-end style autotest validating `krunner-plugininstaller` install/uninstall flow for a DBus runner plugin payload.

**Important symbols/configuration**
- `fileContainsLine(...)`: helper to assert exact-line presence in generated files.
- `PluginInstallerRcTest::initTestCase()`:
  - `QStandardPaths::setTestModeEnabled(true)` isolates writable paths for test mode.
  - `qputenv("PLUGININSTALLER_TEST_MODE", "true")` toggles application-side test behavior.
- `testInstall()`:
  - Runs executable from `QFINDTESTDATA("krunner-plugininstaller")`.
  - Installs test plugin (`install ... --no-confirm`), expects `exitCode() == 0`.
  - Verifies generated files under test `GenericDataLocation`:
    - `krunner/dbusplugins/org.kde.testplugin.desktop`
    - `dbus-1/services/org.kde.testplugin.service`
  - Verifies key lines:
    - desktop entry service mapping (`X-Plasma-DBusRunner-Service=org.kde.testplugin`)
    - service exec line (`Exec=python3 <testplugin>/main.py`)
  - Runs uninstall and verifies both files are removed.
- `QTEST_MAIN(PluginInstallerRcTest)`: standard Qt test entrypoint.

**Dependencies**
- QtCore/QtTest classes: `QProcess`, `QStandardPaths`, `QFileInfo`, `QTextStream`, `QTest`.
- External runtime artifact: `krunner-plugininstaller` must be available as test data.
- Test payload directory: `testplugin` expected to contain `main.py`.
- Runtime `python3` assumed by expected service `Exec=` line.

**Integration role**
- Acts as a regression guard for plugin installer side effects on data/service registration files used by KRunner DBus plugin discovery.
- Verifies both creation and cleanup, not just command success.

**Risks**
- Uses `waitForFinished()` without timeout: potential hang if subprocess stalls.
- Checks `exitCode()` but not explicitly `exitStatus()`; abnormal termination might be under-specified.
- Exact string equality for line checks can be brittle if formatting/whitespace/order changes.
- Environment sensitivity:
  - Requires `python3` path expectation to remain exactly `python3`.
  - Depends on `QFINDTESTDATA` layout and executable availability.
- Logs stderr via `qDebug()` but does not assert stderr content for diagnostics quality.

**Study notes**
- This is closer to an integration test than a pure unit test (spawns real process, checks filesystem outputs).
- `QStandardPaths` test mode is key to avoiding pollution of real user data paths.
- Good reference for validating installer-generated `.desktop` and DBus `.service` metadata in Plasma tests.

