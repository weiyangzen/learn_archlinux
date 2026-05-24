# Research: sources/desktop/qtbase/tests/manual/examples/widgets/layouts/dynamiclayouts/dynamiclayouts.pro

Source group: `group-017128-38ce544c4a32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/layouts/dynamiclayouts/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the `dynamiclayouts` Qt Widgets manual example.
- **Important symbols/config:**
  - `project(dynamiclayouts LANGUAGES CXX)`
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(dynamiclayouts ...)`
  - `set_target_properties(... WIN32_EXECUTABLE TRUE MACOSX_BUNDLE TRUE)` for platform-native app packaging behavior.
  - `INSTALL_EXAMPLESDIR` fallback to `"examples"` and computed `INSTALL_EXAMPLEDIR`.
- **Dependencies:** Qt6 Core/Gui/Widgets, CMake >= 3.16, Qt CMake API (`qt_standard_project_setup`).
- **Integration role:** Primary modern build path for this example in Qt6 workflows; installs binary/bundle/library outputs into examples tree.
- **Risks/notes:** Coexists with qmake `.pro`; dual build systems can drift if sources/install paths change in only one file.

### `sources/desktop/qtbase/tests/manual/examples/widgets/layouts/dynamiclayouts/dialog.cpp`
- **Purpose:** Implements interactive dialog demonstrating dynamic layout mutation and widget rotation.
- **Important symbols/config:**
  - `Dialog::buttonsOrientationChanged(int)` dynamically moves `QDialogButtonBox` between horizontal/vertical placements and resizes window using old/new `sizeHint()`.
  - `Dialog::rotateWidgets()` rotates a `QQueue<QWidget*>` and re-lays out in a 2-row grid; guarded by `Q_ASSERT(rotatableWidgets.count() % 2 == 0)`.
  - `createRotatableGroupBox()` creates `QSpinBox/QSlider/QDial/QProgressBar` and chains `valueChanged(int)` to next widget’s `setValue(int)`.
  - `createOptionsGroupBox()` exposes orientation selector with enum data (`Qt::Horizontal`, `Qt::Vertical`).
  - `createButtonBox()` wires Close/Help/Rotate actions.
- **Dependencies:** Broad `<QtWidgets>` include; relies on signal/slot system (both old `SIGNAL/SLOT` macro style and new function-pointer syntax).
- **Integration role:** Core behavior module for the example; all UI logic lives here, consumed by `main.cpp`.
- **Risks/notes:**
  - Mixed old/new connect syntax is valid but inconsistent style.
  - Rotation logic assumes even widget count; adding/removing widgets requires preserving that invariant.
  - Manual resize delta math depends on layout spacing/size hints and may be sensitive to style/platform differences.

### `sources/desktop/qtbase/tests/manual/examples/widgets/layouts/dynamiclayouts/dialog.h`
- **Purpose:** Declares `Dialog` class API, slots, and UI member structure.
- **Important symbols/config:**
  - `Q_OBJECT` enables meta-object features and slot dispatch.
  - Private slots: `buttonsOrientationChanged`, `rotateWidgets`, `help`.
  - State ownership pointers for all key UI elements and layouts; `QQueue<QWidget *> rotatableWidgets`.
- **Dependencies:** `QDialog`, `QQueue`, forward declarations for Qt Widgets types.
- **Integration role:** Contract between UI implementation (`dialog.cpp`) and entry point (`main.cpp`).
- **Risks/notes:** Raw pointers are parent-owned via Qt object tree (expected pattern), but correctness depends on proper parenting during construction.

### `sources/desktop/qtbase/tests/manual/examples/widgets/layouts/dynamiclayouts/dynamiclayouts.pro`
- **Purpose:** Legacy qmake project file for the same example.
- **Important symbols/config:**
  - `QT += widgets`
  - `requires(qtConfig(combobox))` feature gate.
  - `HEADERS`/`SOURCES` list and install target to `$$[QT_INSTALL_EXAMPLES]/widgets/layouts/dynamiclayouts`.
- **Dependencies:** qmake toolchain and Qt Widgets module; combobox feature availability.
- **Integration role:** Backward/alternative build path where qmake is still used.
- **Risks/notes:** Must stay synchronized with CMake file (source list and install semantics) to avoid build divergence.

### `sources/desktop/qtbase/tests/manual/examples/widgets/layouts/dynamiclayouts/main.cpp`
- **Purpose:** Minimal Qt Widgets app bootstrap for the example dialog.
- **Important symbols/config:**
  - Creates `QApplication`, constructs `Dialog`, calls `show()`, then `app.exec()`.
- **Dependencies:** `QApplication`, `Dialog` class.
- **Integration role:** Entry point wiring runtime event loop to the `Dialog` demo logic.
- **Risks/notes:** No CLI/config handling; intentionally minimal for manual example usage.

