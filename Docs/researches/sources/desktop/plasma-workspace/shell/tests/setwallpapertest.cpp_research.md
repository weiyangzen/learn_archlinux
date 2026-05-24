# Research: sources/desktop/plasma-workspace/shell/tests/setwallpapertest.cpp

Source group: `group-013148-b9792d33ab1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/shell/tests/CMakeLists.txt`

- **Purpose**: Defines two test/manual-test executables for Plasma shell test utilities: `screenpoolmanualtest` and `setwallpapertest`.
- **Important symbols/configuration**:
  - `include_directories(${CMAKE_CURRENT_BINARY_DIR}/.. ${CMAKE_CURRENT_SOURCE_DIR}/..)` to reach parent sources/generated files.
  - `screenpoolmanualtest_SRCS` includes:
    - `screenpooltest.cpp`
    - `../screenpool.cpp`
    - generated `../screenpool-debug.cpp` from build dir.
  - `qt6_generate_wayland_protocol_client_sources(...)` generates Wayland client code from `kde-output-order-v1.xml`.
  - Conditional link branches:
    - `if(HAVE_X11)`: adds `XCB::XCB`, `XCB::RANDR`, `Qt::GuiPrivate`.
    - `if(QT_QTOPENGL_FOUND)`: adds `Qt::OpenGL`.
- **Dependencies**:
  - Heavy Qt/KF/Wayland stack for `screenpoolmanualtest` (`Qt::WaylandClient`, `Plasma::KWaylandClient`, `PW::KWorkspace`, etc.).
  - Lightweight Qt Test + DBus for `setwallpapertest`.
- **Integration role**: Build-system wiring for local/manual validation of screen ordering/removal behavior and PlasmaShell wallpaper DBus API behavior.
- **Risks**:
  - Tests appear to be standalone executables, not necessarily integrated into automated `ctest`.
  - Use of `Qt::GuiPrivate` can be version-fragile.
  - Build depends on generated/debug source paths in parent build tree.
- **Study notes**:
  - Check whether these are intentionally manual-only (naming suggests so).
  - Verify how `screenpool-debug.cpp` is produced upstream.

---

### `sources/desktop/plasma-workspace/shell/tests/screenpooltest.cpp`

- **Purpose**: Manual runtime probe for `ScreenPool`; logs screen-removal and screen-order-change events.
- **Important symbols/configuration**:
  - `ScreenPoolTester` owns `ScreenPool *m_screenPool`.
  - Signal hookups:
    - `ScreenPool::screenRemoved -> handleScreenRemoved(QScreen*)`
    - `ScreenPool::screenOrderChanged -> handleScreenOrderChanged(QList<QScreen *>)`
  - `main()` uses `QApplication` event loop and sets display name `"ScreenPool test"`.
- **Dependencies**:
  - Qt GUI stack (`QApplication`, `QScreen`, QObject signals/slots).
  - Local production source: `../screenpool.h` (and via CMake, `../screenpool.cpp`).
- **Integration role**: Diagnostic harness around production `ScreenPool` behavior, useful during multi-monitor/Wayland/X11 screen topology changes.
- **Risks**:
  - No assertions; only `qWarning()` output, so not a true automated test.
  - Requires active GUI/session context; unsuitable for headless CI unless specially provisioned.
  - Minimal lifecycle handling (`new ScreenPool` without explicit delete) is acceptable only for process-lifetime tool.
- **Study notes**:
  - To convert into CI-testable behavior, add deterministic trigger/fixture and `QTest` assertions.
  - Review `screenOrderChanged` emission conditions in `screenpool.cpp` to interpret logs correctly.

---

### `sources/desktop/plasma-workspace/shell/tests/setwallpapertest.cpp`

- **Purpose**: DBus-driven manual test that reads current wallpaper and requests a wallpaper change via `org.kde.plasmashell`.
- **Important symbols/configuration**:
  - `SERVICE_NAME` = `"org.kde.plasmashell"`.
  - Reads wallpaper via DBus call:
    - Path `/PlasmaShell`, interface `org.kde.PlasmaShell`, method `wallpaper`, argument `uint(0)`.
  - Writes wallpaper via `setWallpaper("org.kde.image", params, uint(0))` with params key `"Image"`.
  - Subscribes to DBus signal `wallpaperChanged(uint)` and quits on callback.
  - Default wallpaper path: `/usr/share/wallpapers/Altai/` when no CLI arg.
- **Dependencies**:
  - Qt Core + Qt DBus (`QCoreApplication`, `QDBusInterface`, session bus).
  - Running Plasma shell service exposing expected DBus contract.
- **Integration role**: End-to-end smoke check of PlasmaShell DBus wallpaper API from a client process.
- **Risks**:
  - Hardcoded screen index `0`, plugin `"org.kde.image"`, and default path can fail on some systems.
  - If DBus signal connection fails, function returns without quitting; app may idle indefinitely in `app.exec()`.
  - If `setWallpaper` succeeds but no signal is emitted, process may also wait indefinitely.
- **Study notes**:
  - Add timeout/exit path for robust automation.
  - Validate expected `QVariantMap` schema returned by `wallpaper()` and accepted by `setWallpaper()` against PlasmaShell DBus API definitions.

