# Research: sources/desktop/qtbase/examples/widgets/desktop/systray/CMakeLists.txt

Source group: `group-013597-4afa10ae6e57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/widgets/desktop/systray/CMakeLists.txt`
- **Purpose:** CMake build/deploy definition for the `systray` Qt Widgets example.
- **Important symbols/config:**
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(systray ...)` with `main.cpp`, `window.cpp`, `window.h`
  - Platform packaging flags: `WIN32_EXECUTABLE TRUE`, `MACOSX_BUNDLE TRUE`
  - Embedded resources via `qt_add_resources(... PREFIX "/" FILES images/*)`
  - Deploy/install helpers: `qt_generate_deploy_app_script(...)`, `install(SCRIPT ...)`
- **Dependencies:** Qt6 Core/Gui/Widgets, CMake >= 3.16, Qt deployment tooling.
- **Integration role:** Modern Qt6/CMake path; replaces qmake-era build for this example.
- **Risks:**
  - Resource list is duplicated with `systray.qrc`/`systray.pro`; can drift.
  - `NO_UNSUPPORTED_PLATFORM_ERROR` may hide deploy-script non-support on some targets.
- **Study notes:** Good reference for minimal Qt6 Widgets app packaging + resource embedding + deploy script pattern.

### `sources/desktop/qtbase/examples/widgets/desktop/systray/main.cpp`
- **Purpose:** Entry point; creates app, checks tray availability, starts `Window`.
- **Important symbols/config:**
  - Compile-time split on `#ifndef QT_NO_SYSTEMTRAYICON`.
  - Runtime guard: `QSystemTrayIcon::isSystemTrayAvailable()`.
  - `QApplication::setQuitOnLastWindowClosed(false)` keeps process alive in tray.
  - Fallback branch (when tray unsupported) shows `QLabel` + logs message.
- **Dependencies:** `QApplication`, `QSystemTrayIcon`, `QMessageBox`, and `Window`.
- **Integration role:** Controls lifecycle semantics (window close does not terminate) expected by tray UX.
- **Risks:**
  - If tray is unavailable and user chooses Ignore, app “lurks” without visible tray until one appears; can confuse users.
- **Study notes:** Demonstrates both compile-time capability gating and runtime capability detection.

### `sources/desktop/qtbase/examples/widgets/desktop/systray/systray.pro`
- **Purpose:** Legacy qmake project file for the same example.
- **Important symbols/config:**
  - `HEADERS`, `SOURCES`, `RESOURCES = systray.qrc`
  - `QT += widgets`
  - `requires(qtConfig(combobox))`
  - Install target into Qt examples tree.
- **Dependencies:** qmake toolchain, Qt Widgets module, combobox feature.
- **Integration role:** Backward-compatible build path alongside CMake.
- **Risks:**
  - Dual build systems (`.pro` + CMake) require synchronized source/resource updates.
- **Study notes:** Useful for understanding Qt’s transition period where examples support both qmake and CMake.

### `sources/desktop/qtbase/examples/widgets/desktop/systray/systray.qrc`
- **Purpose:** Qt resource collection for tray icon assets.
- **Important symbols/config:**
  - `<qresource prefix="/">`
  - Files: `images/bad.png`, `images/heart.png`, `images/trash.png`
- **Dependencies:** Qt Resource System (`:/images/...` lookups in code).
- **Integration role:** Supplies icons consumed by `Window::createIconGroupBox()`.
- **Risks:**
  - Must stay aligned with both qmake and CMake resource declarations.
- **Study notes:** Straightforward example of resource-prefix mapping to runtime paths.

### `sources/desktop/qtbase/examples/widgets/desktop/systray/window.cpp`
- **Purpose:** Main UI/controller logic for tray icon behavior, message configuration, and context menu actions.
- **Important symbols/config:**
  - Constructor wires UI groups, actions, tray icon, signals/slots.
  - Overridden `setVisible(bool)` toggles action enabled states.
  - Overridden `closeEvent(...)` hides window to tray instead of quitting.
  - `iconActivated(...)`:
    - Trigger/DoubleClick cycles icons
    - MiddleClick shows notification
  - `showMessage()` supports standard message icon types and custom icon (`-1` sentinel), converts seconds to ms.
  - Action handlers:
    - Minimize/Maximize/Restore window
    - Quit via `qApp->quit`
  - Resource usage: `QIcon(":/images/...")`
- **Dependencies:** Qt Widgets primitives, `QSystemTrayIcon`, `QMenu`, `QAction`, app global `qApp`.
- **Integration role:** Implements nearly all runtime behavior demonstrated by the example.
- **Risks:**
  - Notification duration is advisory; code already notes some systems ignore it.
  - UX depends on platform tray behavior differences (activation reasons, notifications).
  - Uses many UI pointers initialized through factory methods; maintenance requires constructor/init order discipline.
- **Study notes:** Good slot/signal-driven design sample for tray apps; close-to-tray behavior is centered in `closeEvent`.

### `sources/desktop/qtbase/examples/widgets/desktop/systray/window.h`
- **Purpose:** Declaration of `Window` dialog and all UI/action/tray members.
- **Important symbols/config:**
  - Class exists only under `#ifndef QT_NO_SYSTEMTRAYICON`.
  - `Q_OBJECT` enables signal/slot machinery.
  - Overrides: `setVisible`, `closeEvent`.
  - Private slots: `setIcon`, `iconActivated`, `showMessage`, `messageClicked`.
  - Forward declarations minimize header coupling.
- **Dependencies:** `QDialog`, `QSystemTrayIcon`, assorted Qt widget/action classes.
- **Integration role:** Public contract for `main.cpp` and implementation backbone for `window.cpp`.
- **Risks:**
  - Compile-time exclusion under `QT_NO_SYSTEMTRAYICON` means callers must respect guarded availability (already handled in `main.cpp`).
- **Study notes:** Clean header organization for Qt Widgets examples: forward-declare UI types, keep implementation details in `.cpp`.

