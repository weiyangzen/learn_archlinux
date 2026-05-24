# Research: sources/desktop/qtbase/examples/qtestlib/tutorial4/CMakeLists.txt

Source group: `group-013567-1cbcc91087c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/qtestlib/tutorial4/CMakeLists.txt`

**Purpose**
- Defines a Qt 6 example test executable (`tutorial4`) for qtestlib tutorial 4, built from `testgui.cpp`.
- Adds install and deploy-script steps so the example can be packaged/run after installation.

**Important symbols / configuration**
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui Test Widgets)`: hard requirement on four Qt modules.
- `qt_standard_project_setup()`: applies Qt-recommended CMake defaults for the project.
- `qt_add_executable(tutorial4 testgui.cpp)`: creates the runnable test binary.
- `set_target_properties(... WIN32_EXECUTABLE TRUE MACOSX_BUNDLE TRUE)`: platform-specific app packaging behavior.
- `qt_generate_deploy_app_script(... NO_UNSUPPORTED_PLATFORM_ERROR)`: generates deployment script without failing on unsupported platforms.
- `install(TARGETS ...)` and `install(SCRIPT ${deploy_script})`: install binary + deployment actions.

**Dependencies**
- Build-time: CMake `>=3.16`, Qt6 CMake API.
- Link-time/runtime: `Qt6::Core`, `Qt6::Gui`, `Qt6::Test`, `Qt6::Widgets`.

**Integration role**
- CMake-side build entry for this tutorial example inside `qtbase/examples`.
- Complements the qmake `.pro` file for legacy/alternate build flow.

**Risks / caveats**
- Requires Qt Test module presence; missing `Qt6::Test` breaks configuration.
- Platform bundle/deploy behavior differs by OS; deploy script may be a no-op or limited on unsupported targets (explicitly tolerated by `NO_UNSUPPORTED_PLATFORM_ERROR`).

**Study notes**
- Good minimal pattern for Qt test executable with widget dependencies.
- Useful reference for combining executable install rules with Qt’s deploy-script generation.

---

## FILE: `sources/desktop/qtbase/examples/qtestlib/tutorial4/testgui.cpp`

**Purpose**
- Demonstrates data-driven GUI testing with Qt Test by simulating keyboard events on a `QLineEdit` and verifying resulting text.

**Important symbols / configuration**
- `class TestGui : public QObject` with `private slots`:
  - `testGui_data()`: defines test table.
  - `testGui()`: executes per-row test logic.
- `QTest::addColumn<QTestEventList>("events")`, `QTest::addColumn<QString>("expected")`: typed data columns.
- `QTestEventList` usage:
  - Row `"char"`: key click `'a'` => expected `"a"`.
  - Row `"there+back-again"`: `'a'` then `Qt::Key_Backspace` => expected `""`.
- `QFETCH(...)`: retrieves row data in test body.
- `events.simulate(&lineEdit)`: replays synthetic input into widget.
- `QCOMPARE(lineEdit.text(), expected)`: assertion.
- `QTEST_MAIN(TestGui)` and `#include "testgui.moc"`: test runner entry + meta-object compilation hookup.

**Dependencies**
- `<QtWidgets>` for `QLineEdit`.
- `<QTest>` and Qt Test framework macros/APIs.
- MOC generation required because of `Q_OBJECT`.

**Integration role**
- Core example source used by both CMake (`qt_add_executable`) and qmake (`SOURCES`) build files.
- Serves as tutorial reference for event simulation and table-driven tests.

**Risks / caveats**
- Event simulation on non-shown widgets can be sensitive in some GUI contexts, though this simple `QLineEdit` case is stable.
- `#include "testgui.moc"` assumes build system runs MOC correctly.

**Study notes**
- Clear template for separating dataset construction (`*_data`) from test execution.
- Shows how `QTestEventList` can model multi-step user input flows, not just single key events.

---

## FILE: `sources/desktop/qtbase/examples/qtestlib/tutorial4/tutorial4.pro`

**Purpose**
- qmake project definition for the same tutorial example, enabling non-CMake build workflows.

**Important symbols / configuration**
- `QT += widgets testlib`: module requirements for GUI widget + Qt Test APIs.
- `SOURCES = testgui.cpp`: single-source test executable.
- Install stanza:
  - `target.path = $$[QT_INSTALL_EXAMPLES]/qtestlib/tutorial4`
  - `INSTALLS += target`

**Dependencies**
- qmake-based Qt build environment.
- Qt modules: Widgets and TestLib.

**Integration role**
- Legacy/alternate build manifest parallel to `CMakeLists.txt`.
- Keeps example buildable across Qt-supported build systems.

**Risks / caveats**
- Potential drift risk if `.pro` and `CMakeLists.txt` are not kept in sync (module lists, sources, install behavior).
- Install path relies on Qt example installation variables from qmake environment.

**Study notes**
- Minimal qmake equivalent of the CMake setup.
- Useful for comparing Qt 6 CMake-first patterns vs older qmake configuration style.

