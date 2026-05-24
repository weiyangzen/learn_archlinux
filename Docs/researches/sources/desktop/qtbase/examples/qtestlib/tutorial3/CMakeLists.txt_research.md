# Research: sources/desktop/qtbase/examples/qtestlib/tutorial3/CMakeLists.txt

Source group: `group-013566-cd5fe3e0a84d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/qtestlib/tutorial3/CMakeLists.txt`

- **Purpose**
  - Defines the Qt 6 CMake build for the `qtestlib/tutorial3` example, producing a runnable GUI test executable named `tutorial3`.

- **Important symbols / configuration**
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Test Widgets)`: hard requirement on Qt6 modules needed by the example.
  - `qt_standard_project_setup()`: applies Qt’s standard CMake defaults/policies.
  - `qt_add_executable(tutorial3 testgui.cpp)`: single-source test target.
  - `set_target_properties(... WIN32_EXECUTABLE TRUE MACOSX_BUNDLE TRUE)`: platform packaging behavior (windowed app on Windows, bundle on macOS).
  - `target_link_libraries(... Qt6::Core Qt6::Gui Qt6::Test Qt6::Widgets)`: explicit module linkage.
  - `qt_generate_deploy_app_script(... NO_UNSUPPORTED_PLATFORM_ERROR)`: generates optional deployment script without failing on unsupported platforms.

- **Dependencies**
  - CMake `>=3.16`.
  - Qt 6 build system macros/functions and four Qt modules (`Core`, `Gui`, `Test`, `Widgets`).

- **Integration role**
  - Represents the modern Qt6/CMake path for this tutorial; likely coexists with qmake (`.pro`) for compatibility/documentation.

- **Risks / caveats**
  - Requires Qt6; won’t configure in Qt5-only environments.
  - Deployment script behavior varies by platform/toolchain.
  - Marking as GUI/bundle can affect CLI test execution expectations on some CI setups.

- **Study notes**
  - Good minimal reference for enabling Qt Test with Widgets in CMake.
  - Compare with `tutorial3.pro` to understand Qt’s dual build-system support.

---

## `sources/desktop/qtbase/examples/qtestlib/tutorial3/testgui.cpp`

- **Purpose**
  - Demonstrates a basic GUI unit test using Qt Test: simulate keyboard input into `QLineEdit` and assert resulting text.

- **Important symbols / configuration**
  - `class TestGui : public QObject` with `Q_OBJECT`: required meta-object support for test slots.
  - `private slots: void testGui();`: Qt Test discovers and runs slot as a test case.
  - `QTest::keyClicks(&lineEdit, "hello world");`: synthetic key event injection.
  - `QCOMPARE(lineEdit.text(), QString("hello world"));`: assertion macro.
  - `QTEST_MAIN(TestGui)`: generates `main()` and test harness bootstrap.
  - `#include "testgui.moc"`: ensures MOC output inclusion for single-file build pattern.

- **Dependencies**
  - `QtWidgets` for `QLineEdit`.
  - `QTest`/`QtTest` framework for event simulation and assertions.
  - Qt meta-object compiler (MOC) due to `Q_OBJECT`.

- **Integration role**
  - Core executable logic for both CMake and qmake project files; this is the tutorial’s substantive test example.

- **Risks / caveats**
  - Event simulation can be sensitive to focus/event-loop behavior in more complex widgets (not an issue in this minimal case).
  - Requires correct MOC handling; missing MOC integration breaks build/link.
  - GUI tests in headless environments may need platform plugins/virtual display setup.

- **Study notes**
  - Illustrates the canonical Qt Test pattern: arrange widget, simulate user input, assert state.
  - Minimal yet useful template for expanding into multi-test suites.

---

## `sources/desktop/qtbase/examples/qtestlib/tutorial3/tutorial3.pro`

- **Purpose**
  - qmake project definition for the same tutorial, providing legacy/alternate build-system support.

- **Important symbols / configuration**
  - `QT += widgets testlib`: imports required Qt modules for GUI testing.
  - `SOURCES = testgui.cpp`: single compilation unit.
  - Install stanza:
    - `target.path = $$[QT_INSTALL_EXAMPLES]/qtestlib/tutorial3`
    - `INSTALLS += target`

- **Dependencies**
  - qmake-based Qt build workflow.
  - Qt modules `widgets` and `testlib`.

- **Integration role**
  - Parallel build metadata to CMake file; supports users/workflows still using qmake and example installation conventions.

- **Risks / caveats**
  - Potential drift if CMake and qmake configs are not maintained consistently.
  - qmake is legacy relative to Qt6’s CMake-first direction.

- **Study notes**
  - Useful for understanding Qt example distribution/install layout variables (`QT_INSTALL_EXAMPLES`).
  - Good comparison point when migrating `.pro` projects to CMake.

