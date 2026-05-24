# Research: sources/desktop/qtbase/tests/manual/qcursor/grab_override/grab_override.pro

Source group: `group-017226-01ac015ebcb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qcursor/grab_override/CMakeLists.txt`
- **Purpose**: Defines the manual Qt test app `t_cursors` in CMake-based builds.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(t_cursors ...)`: Registers a manual (non-automated) GUI test target.
  - `GUI`, `Qt::Gui`, `Qt::Widgets`: Ensures GUI subsystem and widget dependencies.
  - `ENABLE_AUTOGEN_TOOLS uic`: Generates UI header from `mainwindow.ui`.
  - `qt_internal_add_resource(... "images" PREFIX "/" FILES data/monkey_on_64x64.png)`: Embeds cursor image resource into binary.
- **Dependencies**: Qt internal build macros, `main.cpp`, `mainwindow.*`, `mainwindow.ui`, PNG asset.
- **Integration role**: Canonical build path for Qt 6/CMake; replaces qmake flow while keeping same runtime behavior.
- **Risks**: Internal macro usage ties this to Qt’s own source tree conventions, not a generic external CMake project.
- **Study notes**: Compare with `.pro` to understand Qt’s dual-build-system transition for tests.

### `sources/desktop/qtbase/tests/manual/qcursor/grab_override/grab_override.pro`
- **Purpose**: qmake project file for the same manual test app.
- **Important symbols/config**:
  - `TARGET = t_cursors`, `TEMPLATE = app`.
  - `QT = core gui widgets`.
  - Declares sources/headers/forms/resources (`images.qrc`).
- **Dependencies**: qmake toolchain, same source/UI/resource set as CMake.
- **Integration role**: Legacy/compat build entry, useful for older Qt workflows.
- **Risks**: Potential drift from CMake config if one side is updated without the other.
- **Study notes**: Good file to inspect when tracking historical build compatibility.

### `sources/desktop/qtbase/tests/manual/qcursor/grab_override/images.qrc`
- **Purpose**: Qt resource collection mapping PNG into runtime resource system.
- **Important symbols/config**:
  - `<qresource prefix="/">`
  - `<file>data/monkey_on_64x64.png</file>`
- **Dependencies**: Resource compiler (`rcc`) and actual PNG file.
- **Integration role**: Enables `QPixmap(":/data/monkey_on_64x64.png")` in code.
- **Risks**: Path mismatch breaks custom cursor image loading silently at runtime.
- **Study notes**: Resource prefix `/` plus file path yields `:/data/monkey_on_64x64.png`.

### `sources/desktop/qtbase/tests/manual/qcursor/grab_override/main.cpp`
- **Purpose**: Application entry point; launches manual cursor test window.
- **Important symbols/config**:
  - `QApplication a(argc, argv);`
  - `MainWindow w; w.showFullScreen();`
  - `return a.exec();`
- **Dependencies**: Qt Widgets event loop, `MainWindow`.
- **Integration role**: Boots test in fullscreen to maximize pointer/cursor behavior visibility.
- **Risks**: Fullscreen can affect window-manager/compositor behavior, which is relevant but may complicate debugging.
- **Study notes**: Minimal bootstrap; all cursor logic lives in `MainWindow`.

### `sources/desktop/qtbase/tests/manual/qcursor/grab_override/mainwindow.cpp`
- **Purpose**: Core manual test logic for cursor override, mouse grab/release, widget cursor changes, and cursor movement.
- **Important symbols/config**:
  - Loads custom pixmap cursor from resource: `QCursor(pix)`.
  - Programmatically builds monochrome bitmap/mask cursors (`bw`, `mask`) and stores as `bcurs`.
  - `QTimer` every 2000 ms calls `toggleOverrideCursor()`.
  - `toggleOverrideCursor()` cycles 8 states:
    1. `QGuiApplication::setOverrideCursor(Qt::BusyCursor)`
    2. `restoreOverrideCursor()`
    3. `label->grabMouse(Qt::ForbiddenCursor)`
    4/6. `label->releaseMouse()` (states 3 and 5)
    5. `label->grabMouse()` (uses widget cursor)
    7. `label->setCursor(bcurs)`
    8. `label->setCursor(ccurs)`
  - `keyPressEvent`: arrow keys move global cursor position by 4 px via `QCursor::setPos`.
- **Dependencies**: `ui_mainwindow.h` (uic output), `QTimer`, `QCursor`, `QBitmap`, `QImage`, `QKeyEvent`, label widget from UI.
- **Integration role**: Manual reproducer/observer for cursor precedence rules:
  - global override cursor vs widget cursor
  - grabbed mouse cursor vs normal widget cursor
  - runtime cursor mutation while grabbed/ungrabbed
- **Risks**:
  - Relies on platform/window-system semantics; behavior may vary across X11/Wayland/macOS/Windows.
  - Synthetic cursor movement (`setPos`) may be restricted or no-op on some environments.
  - Old signal-slot macro syntax has less compile-time safety than function-pointer syntax.
- **Study notes**: The state machine is the key artifact; verify expected precedence at each state transition.

### `sources/desktop/qtbase/tests/manual/qcursor/grab_override/mainwindow.h`
- **Purpose**: Declares `MainWindow` test harness class.
- **Important symbols/config**:
  - `Q_OBJECT` for Qt meta-object system/slots.
  - Slot: `toggleOverrideCursor()`.
  - Override-like handler: `keyPressEvent(QKeyEvent* event)` (without `override` keyword).
  - State members: `timer`, `override` counter, `ccurs`, `bcurs`.
- **Dependencies**: `QMainWindow`, forward declaration of `QTimer`, generated `Ui::MainWindow`.
- **Integration role**: Interface tying UI-generated class to timer-driven cursor test logic.
- **Risks**: Missing explicit `override` specifier on `keyPressEvent` can hide signature mistakes.
- **Study notes**: Class is intentionally small; most behavior is deterministic and timer-driven.

### `sources/desktop/qtbase/tests/manual/qcursor/grab_override/mainwindow.ui`
- **Purpose**: Designer-authored widget layout for visual cursor test zones.
- **Important symbols/config**:
  - `label` text “Custom” (cursor assigned in code).
  - `label_2` static cursor `ForbiddenCursor`.
  - `label_3` static cursor `WaitCursor`.
  - Nested splitters (`Vertical` + `Horizontal`) to expose multiple hover regions.
- **Dependencies**: `uic` generation, Widgets module.
- **Integration role**: Provides side-by-side baseline cursor regions versus dynamically manipulated `label`.
- **Risks**: UI references no resources directly (`<resources/>` empty), so runtime depends on C++ wiring for custom cursor behavior.
- **Study notes**: Useful for manual A/B comparison: static declarative cursor properties vs runtime cursor override/grab logic.

