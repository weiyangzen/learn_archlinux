# Research: sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/ui_project/CMakeLists.txt.expected

Source group: `group-016634-bd7ca2b50add`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/ui_project/CMakeLists.txt.expected`
- **Purpose**: Golden/expected CMake output for a Qt UI test project used by `qt_cmake_create` tests.
- **Important symbols/configuration**:
  - `cmake_minimum_required(VERSION 3.16)`
  - `project(ui_project LANGUAGES CXX)`
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_standard_project_setup(REQUIRES 6.8)` (locks expected Qt API/tooling baseline)
  - `qt_add_executable(...)` with `main.cpp`, `widget.cpp`, `widget.h`
  - `target_sources(... PRIVATE widget.ui)` to trigger UIC generation
  - `target_link_libraries(... Qt::Core Qt::Gui Qt::Widgets)`
- **Dependencies**: CMake, Qt6 CMake API, Qt modules Core/Gui/Widgets, Qt UIC pipeline.
- **Integration role**: Verifies generator emits correct build logic for a Widgets app with `.ui` input.
- **Risks**:
  - Version coupling (`REQUIRES 6.8`) may break expectations on older/newer behavior.
  - Ordering/formatting sensitivity if tests do strict text compare.
- **Study notes**: Compare this file against produced output in test harness to identify transformation rules and normalization expectations.

---

### `sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/ui_project/main.cpp`
- **Purpose**: Minimal Qt Widgets entrypoint for the test project.
- **Important symbols/configuration**:
  - `QApplication a(argc, argv);`
  - stack allocation of `Widget w;`
  - `w.show();`
  - `return a.exec();` event loop start.
- **Dependencies**: Local `widget.h`; Qt Widgets runtime via `QApplication`.
- **Integration role**: Confirms generated CMake links enough Qt components to build/run a basic GUI executable.
- **Risks**:
  - Implicit GUI runtime requirement (display server) if executed in headless CI without adaptation.
- **Study notes**: Standard Qt boilerplate; mainly useful as compile/link smoke for generated project structure.

---

### `sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/ui_project/widget.cpp`
- **Purpose**: Implements `Widget` class using Qt Designer-generated UI class.
- **Important symbols/configuration**:
  - Includes `"ui_widget.h"` (generated from `widget.ui` by UIC).
  - Constructor allocates `ui` and calls `ui->setupUi(this)`.
  - Destructor manually deletes `ui`.
- **Dependencies**: `widget.h`, generated `ui_widget.h`, Qt object/widget base classes.
- **Integration role**: Validates that `.ui` is correctly wired into build and consumable from C++ source.
- **Risks**:
  - Raw pointer ownership pattern requires destructor correctness; modern code often prefers smart pointers.
  - Build breaks if UIC output naming/path conventions change.
- **Study notes**: Typical Qt Designer integration idiom; confirms test expects classic `Ui::Widget *ui` pattern.

---

### `sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/ui_project/widget.h`
- **Purpose**: Declares a QWidget-derived class that owns generated UI state.
- **Important symbols/configuration**:
  - Include guard `WIDGET_H`.
  - Forward declaration `namespace Ui { class Widget; }` in Qt namespace guards.
  - `class Widget : public QWidget` with `Q_OBJECT`.
  - Private member `Ui::Widget *ui;`.
- **Dependencies**: `<QWidget>`, Qt meta-object system (`Q_OBJECT`), generated `Ui::Widget`.
- **Integration role**: Provides type boundary between handwritten widget logic and generated UI class.
- **Risks**:
  - `Q_OBJECT` requires correct MOC processing; misconfigured CMake automoc would fail build/link.
- **Study notes**: Header is intentionally minimal, emphasizing toolchain integration (MOC + UIC) over app logic.

---

### `sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/ui_project/widget.ui`
- **Purpose**: Qt Designer XML defining the visual layout/content for `Widget`.
- **Important symbols/configuration**:
  - Root `<class>Widget</class>` and `<widget class="QWidget" name="Widget">`.
  - Geometry: `800x600`.
  - Child `QLabel` (`name="label"`) nearly fills window.
  - Label text: `"Now I have CMakeLists.txt. Thanks!"`.
  - Empty `<resources/>` and `<connections/>`.
- **Dependencies**: Qt UIC parser; runtime Qt Widgets classes (`QWidget`, `QLabel`).
- **Integration role**: Source artifact that must be compiled by UIC into `ui_widget.h`, proving CMake source handling for `.ui`.
- **Risks**:
  - Hard-coded absolute geometry (non-layout-based) can be fragile for resizing/localization.
  - Text literal may be compared in snapshot-style tests; content edits can invalidate expected behavior.
- **Study notes**: This is a deliberately simple fixture; useful for isolating CMake/UI generation behavior without extra resources or signals/slots.

