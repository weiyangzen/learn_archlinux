# Research: sources/desktop/qtbase/examples/corelib/threads/mandelbrot/mandelbrotwidget.cpp

Source group: `group-013483-85c4f67cda96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/corelib/threads/mandelbrot/CMakeLists.txt`
- **Purpose**: CMake build/install definition for the Qt Mandelbrot example app.
- **Important symbols/config**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)` declares required Qt modules.
  - `qt_add_executable(mandelbrot ...)` compiles UI/thread sources into one binary.
  - `WIN32_EXECUTABLE` and `MACOSX_BUNDLE` enable platform-native app packaging behavior.
  - `qt_generate_deploy_app_script(... NO_UNSUPPORTED_PLATFORM_ERROR)` adds deployment helper script.
- **Dependencies**: CMake `>=3.16`, Qt6 Core/Gui/Widgets, Qt CMake API (`qt_standard_project_setup`, deploy helpers).
- **Integration role**: Primary modern build path for this example; links all runtime code units.
- **Risks**:
  - Deployment script behavior varies by platform/toolchain; `NO_UNSUPPORTED_PLATFORM_ERROR` can hide unsupported deploy scenarios until install/runtime.
- **Study notes**:
  - Compare with `.pro` file for legacy qmake parity and migration patterns.

### `sources/desktop/qtbase/examples/corelib/threads/mandelbrot/main.cpp`
- **Purpose**: Application entry point; parses CLI, configures render passes, launches widget UI.
- **Important symbols/config**:
  - `QCommandLineOption passesOption("passes", ...)` supports `--passes`.
  - Validation restricts pass count to `1..8`; invalid input exits with `-1`.
  - `RenderThread::setNumPasses(passes)` sets global rendering quality/perf behavior.
  - `widget.grabGesture(Qt::PinchGesture)` enables touch pinch zoom handling.
- **Dependencies**: `QApplication`, `QCommandLineParser`, `MandelbrotWidget`, `RenderThread`.
- **Integration role**: Bridges runtime configuration (CLI) with rendering subsystem before event loop starts.
- **Risks**:
  - `numPasses` is static global state; if reused in multi-window contexts, behavior is process-wide.
- **Study notes**:
  - Good example of lightweight CLI config for GUI examples without extra config files.

### `sources/desktop/qtbase/examples/corelib/threads/mandelbrot/mandelbrot.pro`
- **Purpose**: Legacy qmake project definition for same example.
- **Important symbols/config**:
  - `QT += widgets` (implicitly pulls required module set for this example).
  - Declares `HEADERS`/`SOURCES` list.
  - Installs target under `$$[QT_INSTALL_EXAMPLES]/corelib/threads/mandelbrot`.
- **Dependencies**: qmake-based Qt build flow.
- **Integration role**: Backward-compatible build path alongside CMake.
- **Risks**:
  - Dual build metadata (`CMakeLists.txt` + `.pro`) can drift if files/options diverge.
- **Study notes**:
  - Useful for studying Qt’s transition period where both build systems are maintained.

### `sources/desktop/qtbase/examples/corelib/threads/mandelbrot/mandelbrotwidget.cpp`
- **Purpose**: Main interactive widget; handles painting, input gestures, viewport navigation, and render requests.
- **Important symbols/config**:
  - Defaults: `DefaultCenterX/Y`, `DefaultScale` initialize fractal view.
  - Interaction constants: `ZoomInFactor`, `ZoomOutFactor`, `ScrollStep`.
  - `connect(thread.renderedImage, updatePixmap)` receives async render updates.
  - `paintEvent` draws either loading text, exact pixmap, or scaled preview during zoom transitions.
  - Input handlers: keyboard, wheel, drag, pinch gesture (`gestureEvent`/`event` override).
  - `zoom()` and `scroll()` mutate `curScale`/center and trigger `thread.render(...)`.
- **Dependencies**: `QWidget` event system, `QPainter`, gesture and mouse/key/wheel event classes, `RenderThread`.
- **Integration role**: UI controller + presentation layer over background renderer.
- **Risks**:
  - Rapid input can trigger frequent render restarts; responsiveness depends on thread cancellation behavior.
  - `updatePixmap` ignores updates while dragging (`lastDragPos` guard), which may temporarily suppress fresher images.
  - Preview scaling path has device-pixel-ratio branching; potential quality differences across HiDPI/LoDPI.
- **Study notes**:
  - Demonstrates “optimistic preview + async refine” UX pattern for expensive rendering tasks.

### `sources/desktop/qtbase/examples/corelib/threads/mandelbrot/mandelbrotwidget.h`
- **Purpose**: Declares widget API/state and event overrides for interaction/render orchestration.
- **Important symbols/config**:
  - `Q_DECLARE_TR_FUNCTIONS(MandelbrotWidget)` enables `tr()` without QObject inheritance macros in this class.
  - `sizeHint()` fixed to `1024x768`.
  - Maintains render/view state: center coords, current/pixmap scales, offsets, help/info overlays.
  - Owns `RenderThread thread` as member (thread lifecycle tied to widget lifetime).
- **Dependencies**: `RenderThread`, `QWidget`, `QPixmap`, Qt event types.
- **Integration role**: Contract between UI logic implementation and rest of app.
- **Risks**:
  - Thread object as value member requires careful destructor behavior (handled in `RenderThread`).
- **Study notes**:
  - Header cleanly separates interaction primitives (`zoom`, `scroll`, `updatePixmap`) from event plumbing.

### `sources/desktop/qtbase/examples/corelib/threads/mandelbrot/renderthread.cpp`
- **Purpose**: Background fractal renderer with progressive passes and restart/abort control.
- **Important symbols/config**:
  - `int RenderThread::numPasses = 8` default progressive refinement depth.
  - Constructor precomputes `colormap[512]` via `rgbFromWaveLength`.
  - `render(...)` updates request parameters under mutex; starts thread or flags `restart`.
  - `run()` loop:
    - snapshots request state under lock,
    - renders full image pass-by-pass (`MaxIterations = (1 << (2*pass+6)) + 32`),
    - emits `renderedImage(image, requestedScaleFactor)` after each completed pass with status text in image metadata (`infoKey()`).
  - Early optimization: if first pass is fully black, skips to pass 4.
  - Wait strategy: sleeps on `QWaitCondition` when idle; awakened on new work.
- **Dependencies**: `QThread`, `QMutex/QWaitCondition`, `QImage`, `QElapsedTimer`, `QTextStream`, `<cmath>`.
- **Integration role**: Computational engine decoupled from UI thread; sends incremental visual updates.
- **Risks**:
  - `restart`/`abort` flags are read in render loops without locking/atomics; relies on benign race assumptions common in examples, but not strict thread-safety best practice.
  - Progressive full-frame recomputation each pass is CPU-heavy for large/high-DPI windows.
  - `numPasses` static mutable global is not synchronized.
- **Study notes**:
  - Good reference for cancellable worker-thread pattern in Qt, but should be hardened for production concurrency guarantees.

### `sources/desktop/qtbase/examples/corelib/threads/mandelbrot/renderthread.h`
- **Purpose**: Declares rendering thread interface, synchronization state, and signal contract.
- **Important symbols/config**:
  - Public API: `render(...)`, `setNumPasses(int)`, `infoKey()`.
  - Signal: `renderedImage(const QImage&, double)` for UI consumption.
  - Internal state: request parameters + `restart`/`abort` flags + mutex/condition.
  - `ColormapSize = 512` and cached `colormap` buffer.
- **Dependencies**: `QThread`, `QMutex`, `QWaitCondition`, `QSize`, forward-declared `QImage`.
- **Integration role**: Defines async boundary between producer (render thread) and consumer (`MandelbrotWidget`).
- **Risks**:
  - API permits global pass-count mutation (`setNumPasses`) without guarding concurrent updates.
- **Study notes**:
  - Compact example of Qt signal-based producer thread API with explicit request parameter passing.

