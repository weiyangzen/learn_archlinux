# Research: sources/desktop/qtbase/tests/auto/widgets/util/qsystemtrayicon/tst_qsystemtrayicon.cpp

Source group: `group-016787-bb6c0c4413f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/util/qsystemtrayicon/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qsystemtrayicon` in this test directory.
- **Important symbols/config**: Single entry `tst_qsystemtrayicon`.
- **Dependencies**: Build system output naming convention (test target name matches ignored file).
- **Integration role**: Keeps local build artifacts from polluting source control for this specific auto test.
- **Risks**: If executable naming changes (suffix/prefix/config-specific names), artifacts may stop being ignored.
- **Study notes**: Confirms target naming consistency with `qt_internal_add_test(tst_qsystemtrayicon)` in CMake.

### `sources/desktop/qtbase/tests/auto/widgets/util/qsystemtrayicon/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qsystemtrayicon` Qt auto-test target.
- **Important symbols/configuration**:
  - Standalone bootstrap path:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Resource test data list: `resources_resource_files` includes `icons/icon.png`.
  - Test target via `qt_internal_add_test`:
    - `SOURCES tst_qsystemtrayicon.cpp`
    - `LIBRARIES Qt::Gui Qt::Widgets`
    - `TESTDATA` + `BUILTIN_TESTDATA` (resource inclusion behavior for test data).
- **Dependencies**:
  - CMake >= 3.16 in standalone mode.
  - Qt build internals and modules `Gui`/`Widgets`.
  - Runtime test asset `icons/icon.png`.
- **Integration role**: Connects test source and required icon data into Qt’s test infrastructure, enabling CI/local execution.
- **Risks**:
  - Missing or mispackaged `icons/icon.png` can invalidate icon-related checks.
  - Internal macro usage (`qt_internal_add_test`) ties this to Qt’s internal build conventions.
- **Study notes**: `BUILTIN_TESTDATA` suggests icon is embedded/available via resource path (`:/icons/icon.png`) used in the test code.

### `sources/desktop/qtbase/tests/auto/widgets/util/qsystemtrayicon/tst_qsystemtrayicon.cpp`
- **Purpose**: Functional smoke/regression tests for `QSystemTrayIcon` behavior across visibility, properties, notifications, and app lifecycle interaction.
- **Important symbols/configuration**:
  - Test class: `tst_QSystemTrayIcon : QObject` with slots:
    - `getSetCheck()`: verifies tooltip/icon/context menu getters/setters.
    - `showHide()`: basic show/hide operations.
    - `showMessage()`: notification calls with multiple icon types before/after `show()`.
    - `supportsMessages()`: platform-gated expectation of `QSystemTrayIcon::supportsMessages()`.
    - `lastWindowClosed()`: asserts `lastWindowClosed` signal count while tray icon exists.
  - Platform guards:
    - `QSKIP` on Wayland and `offscreen`.
    - `QEXPECT_FAIL` for platforms other than `xcb/windows/cocoa` with QTBUG reference.
  - Event-loop control:
    - `QSignalSpy` on `qApp->lastWindowClosed`.
    - `QTimer::singleShot` to close window (2.5s) and force quit timeout (20s).
  - Test entrypoint: `QTEST_MAIN(tst_QSystemTrayIcon)`.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QCOMPARE`, `QSKIP`, `QEXPECT_FAIL`).
  - GUI stack (`QGuiApplication`, `QWidget`, `QSystemTrayIcon`, `QMenu`, `QIcon`).
  - Resource path `:/icons/icon.png` (from CMake test data packaging).
- **Integration role**: Validates tray icon API behavior against platform backends and ensures lifecycle semantics (`lastWindowClosed`) remain stable in Qt Widgets.
- **Risks**:
  - Platform fragility: hard-coded backend assumptions, explicit known failure path for unimplemented platforms.
  - Timing-based test (`singleShot` delays + real event loop) can be flaky under slow/loaded CI.
  - `showMessage()` mostly checks non-crash behavior, not delivery/OS notification rendering.
- **Study notes**:
  - This is a pragmatic compatibility test suite, not deep behavioral verification.
  - Useful anchor for backend support matrix work (notably Wayland/offscreen handling and QTBUG-20978 context).


