# Research: sources/desktop/plasma-workspace/libtaskmanager/autotests/data/windows/samplewidgetwindow.h.in

Source group: `group-012667-acce2ca1d18c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/libtaskmanager/autotests/data/windows/ManyWindows.qml`
- **Purpose:** Test fixture that spawns many `QtQuick.Window` windows from externally supplied initial property maps.
- **Important symbols/configuration:**  
  `required property var windowInitialProperties`, `property var windowList`, `windowComponent` (default `Window` with `320x240`, `visible: true`), `Component.onCompleted` creation loop.
- **Dependencies:** `QtQuick`, `QtQuick.Window`.
- **Integration role:** Data-driven window generator for libtaskmanager autotests that need multiple windows with controlled metadata/state.
- **Risks:** No validation of `createObject` return value; invalid property maps can yield null entries. No explicit teardown here (tests must own lifecycle).
- **Study notes:** This file is intentionally minimal and generic; behavior is mostly controlled by injected `windowInitialProperties`.

### FILE: `sources/desktop/plasma-workspace/libtaskmanager/autotests/data/windows/bug478831.py`
- **Purpose:** Reproducer/helper that rapidly toggles a GTK window icon to stress taskmanager icon update handling (bug-specific scenario).
- **Important symbols/configuration:**  
  Globals `win`, `current_index`, `icon_1` (`none.png`), `icon_2` (`samplewidgetwindow.png`), `change_icon()`; timers at `100 ms` (toggle) and `60 s` (quit).
- **Dependencies:** PyGObject (`gi`), `Gtk 3.0`, `GdkPixbuf`, `GLib`, local PNG assets.
- **Integration role:** External test window process used by autotests to generate repeated icon change events.
- **Risks:** Assumes image files exist and are loadable; no exception handling for load/runtime failures.
- **Study notes:** Short-lived deterministic workload; good for reproducing race/flicker regressions in icon tracking.

### FILE: `sources/desktop/plasma-workspace/libtaskmanager/autotests/data/windows/none.png`
- **Purpose:** Test icon asset representing an “empty/none-like” icon state.
- **Important symbols/configuration:** Binary PNG; header indicates a small RGBA image.
- **Dependencies:** Used by GTK icon-switch tests.
- **Integration role:** One endpoint of icon toggling in `bug478831.py`.
- **Risks:** Binary asset integrity is critical; corruption breaks icon-load paths.
- **Study notes:** Content is not semantically documented in-source; treat as fixture data, not logic.

### FILE: `sources/desktop/plasma-workspace/libtaskmanager/autotests/data/windows/samplewidgetwindow.cpp`
- **Purpose:** Small Qt executable that creates a top-level window with configurable title, icon, and size for autotest scenarios.
- **Important symbols/configuration:**  
  `main(argc, argv)`, CLI format `samplewidgetwindow [title] [icon path/name] [width] [height]`; fallback title `__test_window_no_title__`; icon load by path then `QIcon::fromTheme`; default base size `100x100`; auto-quit after `120000 ms`.
- **Dependencies:** Qt GUI stack (`QGuiApplication`, `QRasterWindow`, `QIcon`, `QTimer`), C++ stdlib (`std::stoi`, `std::max`).
- **Integration role:** Canonical native Qt test window binary, path exported via generated header template.
- **Risks:** `std::stoi` can throw on invalid numeric args; no try/catch. Uses `setBaseSize` (not explicit resize), which may differ from expected actual window geometry on some WMs.
- **Study notes:** Includes `show/raise/requestActivate` to increase WM visibility/activation reliability during tests.

### FILE: `sources/desktop/plasma-workspace/libtaskmanager/autotests/data/windows/samplewidgetwindow.h.in`
- **Purpose:** Build-time template exposing the absolute/configured executable path for `samplewidgetwindow`.
- **Important symbols/configuration:**  
  `TaskManagerTest::samplewidgetwindowExecutablePath = "@samplewidgetwindowExecutablePath@"`.
- **Dependencies:** CMake/configure step substitution.
- **Integration role:** Lets tests launch the helper executable without hardcoding path logic in test code.
- **Risks:** Misconfigured substitution or relocation can produce stale path failures.
- **Study notes:** Pure glue artifact; no runtime behavior beyond string constant usage.

### FILE: `sources/desktop/plasma-workspace/libtaskmanager/autotests/data/windows/samplewidgetwindow.png`
- **Purpose:** Test icon asset representing the non-empty/sample icon state.
- **Important symbols/configuration:** Binary PNG fixture (small RGBA image).
- **Dependencies:** Used by icon-related test helpers (notably `bug478831.py`).
- **Integration role:** Alternate icon in rapid toggle tests.
- **Risks:** Same fixture-integrity risk as `none.png`; no code-level safeguards.
- **Study notes:** Pairs with `none.png` to produce deterministic icon transitions.

### FILE: `sources/desktop/plasma-workspace/libtaskmanager/autotests/data/windows/transient_window.py`
- **Purpose:** Complex GTK4/X11 test harness for transient-window leadership/modal/urgency behavior, with D-Bus control surface (bug 484647 scenario).
- **Important symbols/configuration:**  
  Environment forcing/stabilization: `GDK_BACKEND=x11`, `NO_AT_BRIDGE=1`, `GTK_A11Y=none`, `GSETTINGS_BACKEND=memory`, `GVFS_DISABLE_FUSE=1`, `GIO_USE_VFS=local`.  
  `OrgKdeBug484647` D-Bus service (`BUS_NAME/OBJECT_PATH/INTERFACE_NAME`) with methods: `ChangeLeader1`, `ChangeLeader2`, `UnsetLeader`, `ShowTransientWindow`, `CloseTransientWindow`, `SetUrgencyHint`, `UnsetUrgencyHint`.  
  Globals for `frame_1`, `frame_2`, `dialog_1`; `on_show` creates modal transient dialog; `on_activate` creates frames and starts 60s shutdown timer.
- **Dependencies:** PyGObject (`Gtk 4.0`, `GdkX11 4.0`, `Gio`, `GLib`), X11 backend, session D-Bus.
- **Integration role:** Scriptable external process for autotests to drive transient-parent changes and urgency hints via D-Bus while observing taskmanager behavior.
- **Risks:** Heavy reliance on globals and `assert`s; missing objects can abort process. X11-only behavior means non-X11 environments are unsupported by design.
- **Study notes:** Good reference for cross-toolkit transient handling tests; D-Bus API is intentionally narrow and command-style for deterministic automation.

