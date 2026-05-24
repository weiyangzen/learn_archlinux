# Research: sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/ui_only_project/widget.ui

Source group: `group-016633-cd3e97c331d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/tools/qt_cmake_create/testdata/ui_only_project/widget.ui`

### Purpose
This is a Qt Designer `.ui` definition used as test data for a **UI-only project** in `qt_cmake_create` tests. It provides a minimal but complete widget form that can be consumed by Qt’s UI tooling and CMake conversion/generation paths.

### Important Symbols / Configuration
- `<ui version="4.0">`: Uses Qt UI XML schema v4.
- `<class>Widget</class>`: Declares generated form class name `Widget`.
- Root widget:
  - `<widget class="QWidget" name="Widget">`
  - Geometry: `800x600`
  - `windowTitle`: `"Widget"`
- Child widget:
  - `<widget class="QLabel" name="label">`
  - Geometry: positioned at `(10,6)`, size `781x581`
  - Text: `"Now I have CMakeLists.txt. Thanks!"`
- `<resources/>` and `<connections/>` are present but empty, indicating no `.qrc` dependencies and no signal-slot wiring in the UI file.

### Dependencies
- Implicit dependency on Qt Widgets module classes referenced in XML:
  - `QWidget`
  - `QLabel`
- Toolchain dependency on Qt UI processing (`uic`) and test harness that uses this file as fixture input.

### Integration Role
- Acts as fixture input for `qt_cmake_create` test coverage of projects containing only `.ui` assets.
- Verifies that project generation/conversion can detect and handle UI definitions without additional C++ source context.

### Risks / Fragility
- Fixed absolute geometry (no layout managers) can make UI behavior brittle across DPI/scaling contexts, though acceptable for test fixture purposes.
- No resources/connections means it does not exercise those code paths in converter/test logic.
- If test logic expects specific class/object names (`Widget`, `label`), renaming would break assertions.

### Study Notes
- Good minimal example of a Designer file that still compiles through standard Qt UI generation.
- Useful for understanding what the smallest “valid-enough” UI-only input looks like for CMake/Qt project tooling tests.

