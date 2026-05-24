# Research: sources/desktop/qtbase/tests/manual/qopenglwindow/multiwindow/multiwindow.pro

Source group: `group-017250-8d724d44bd13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/qopenglwindow/multiwindow/CMakeLists.txt`

### Purpose
Defines a Qt **manual test binary** named `multiwindow` for the `qopenglwindow` test area.

### Important Symbols / Configuration
- `qt_internal_add_manual_test(multiwindow ...)`
  - Marks this as a manual (not typical CI auto) test target.
- `GUI`
  - Declares GUI app type.
- `SOURCES main.cpp`
- `LIBRARIES Qt::Gui`
  - Links against Qt GUI module; OpenGL windowing APIs are reached through this dependency set.

### Dependencies
- Qt internal CMake macros (`qt_internal_add_manual_test`).
- `Qt::Gui` target.

### Integration Role
CMake-based build-system entry for the test; modern Qt build path counterpart to the `.pro` file.

### Risks
- Uses Qt internal macro; portability outside Qt’s own superbuild may be limited.
- Only `Qt::Gui` is listed explicitly; assumes transitive availability for used classes.

### Study Notes
Compare with `.pro` to understand dual build-system support during Qt transition/mixed environments.

---

## `sources/desktop/qtbase/tests/manual/qopenglwindow/multiwindow/main.cpp`

### Purpose
Manual diagnostic app that opens multiple `QOpenGLWindow` instances to study **swap interval/vsync behavior**, blocking characteristics, and per-window frame pacing across platforms/backends.

### Important Symbols / Configuration
- `applicationDescription`
  - Documents experiment intent and expected cross-platform behavior.
- `class Window : public QOpenGLWindow`
  - Core test window; each window has its own GL context and swap path.
- `paintGL()`
  - Clears with per-window color and draws moving vertical line via `QPainter`.
- `frameSwapped()` slot
  - Increments `framesSwapped`, then calls `update()` to continuously render.
- `exposeEvent(...)`
  - Logs actual negotiated `QSurfaceFormat` (`swapBehavior`, `swapInterval`) and warns if requested interval not honored.
- `printFps()`
  - Every `kFpsInterval=500ms`, reads top-level windows, computes per-window and average FPS from `framesSwapped`.
- CLI options:
  - `--novsync`: set default swap interval `0`.
  - `--vsyncone`: first window interval `1`, others `0`.
  - `--numwindows N`: number of windows (default `3`).
- Format handling:
  - Global `QSurfaceFormat::setDefaultFormat(...)` changed at runtime to affect subsequently created windows.
- `#include "main.moc"`
  - Required because `Q_OBJECT` is in same `.cpp`.

### Dependencies
- Qt GUI stack: `QGuiApplication`, `QOpenGLWindow`, `QOpenGLContext`, `QSurfaceFormat`, `QScreen`, `QWindow`.
- Qt Core utilities: `QCommandLineParser`, `QTimer`, `QElapsedTimer`.
- OpenGL access through `QOpenGLFunctions`.
- Signal/slot system and MOC generation.

### Integration Role
Acts as a **human-observed performance/behavior probe** for Qt OpenGL window scheduling and swap behavior, useful when validating platform GL drivers, ANGLE paths, or compositor interactions.

### Risks
- FPS computation assumes all top-level windows are `Window`; `Q_ASSERT` can abort in debug if extra top-level windows exist.
- `windowsPerRow = availableGeometry.width() / windowWidth` can become `0` on tiny screens, causing divide-by-zero when computing row.
- `msPerFrame = 1000.0 / averageFps` risks division by zero if average rounds to `0`.
- Rendering uses `QPainter` in `paintGL`; fine for test intent but may add nontrivial overhead/noise to pure swap timing.
- Manual test nature: results are environment-sensitive and non-deterministic across compositors/drivers.

### Study Notes
- Good reference for per-window swap interval experiments and runtime format negotiation checks.
- Demonstrates one-window-vsynced strategy (`--vsyncone`) to avoid multi-window swap blocking collapse on some platforms.
- Useful pattern: trigger continuous redraw from `frameSwapped()` rather than fixed repaint timer for swap-bound workloads.

---

## `sources/desktop/qtbase/tests/manual/qopenglwindow/multiwindow/multiwindow.pro`

### Purpose
qmake project definition for building `multiwindow` as an app.

### Important Symbols / Configuration
- `TEMPLATE = app`
- `TARGET = multiwindow`
- `SOURCES += main.cpp`

### Dependencies
- Implicit qmake Qt module defaults/environment; no explicit module list here.

### Integration Role
Legacy/alternate build entry (qmake) parallel to CMake target, supporting older Qt build workflows.

### Risks
- Minimal config may rely on environment defaults; less explicit than CMake about module linkage.
- Potential drift if maintained alongside CMake and only one path is exercised.

### Study Notes
Presence of both `.pro` and `CMakeLists.txt` indicates compatibility bridge; verify behavior parity when changing sources/build flags.

