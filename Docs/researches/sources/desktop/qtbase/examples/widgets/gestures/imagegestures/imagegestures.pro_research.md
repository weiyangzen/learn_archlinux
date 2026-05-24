# Research: sources/desktop/qtbase/examples/widgets/gestures/imagegestures/imagegestures.pro

Source group: `group-013622-694f84769960`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/widgets/gestures/imagegestures/CMakeLists.txt`
- **Purpose:** CMake build definition for the `imagegestures` Qt Widgets example app.
- **Important symbols/configuration:** `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(imagegestures ...)`, bundle flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), deploy helper via `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Qt6 `Core`, `Gui`, `Widgets`; CMake 3.16+.
- **Integration role:** Modern Qt6/CMake entrypoint; builds, links, installs executable and deployment script.
- **Risks:** Deployment script uses `NO_UNSUPPORTED_PLATFORM_ERROR`, so unsupported platforms may fail less explicitly.
- **Study notes:** Coexists with qmake `.pro` file, showing dual build-system support during Qt transition.

### `sources/desktop/qtbase/examples/widgets/gestures/imagegestures/imagegestures.pro`
- **Purpose:** qmake project definition for the same example.
- **Important symbols/configuration:** `QT += widgets`, `requires(qtConfig(filedialog))`, explicit `HEADERS`/`SOURCES`, example install path via `QT_INSTALL_EXAMPLES`.
- **Dependencies:** Qt Widgets module and `filedialog` feature.
- **Integration role:** Legacy/alternate build path for qmake users.
- **Risks:** Feature gate (`requires(...)`) can silently exclude build in constrained Qt configurations.
- **Study notes:** Mirrors CMake target sources; useful for comparing Qt6 CMake and older qmake project structure.

### `sources/desktop/qtbase/examples/widgets/gestures/imagegestures/imagewidget.cpp`
- **Purpose:** Core interactive image viewer implementing gesture-driven pan/pinch/swipe navigation.
- **Important symbols/configuration:** `Q_LOGGING_CATEGORY(lcExample, "qt.examples.imagegestures")`; gesture dispatch in `event()`/`gestureEvent()`; transform state (`horizontalOffset`, `verticalOffset`, `rotationAngle`, `scaleFactor`, `currentStepScaleFactor`); image cache trio (`prevImage`, `currentImage`, `nextImage`); `loadImage()` with `setAutoTransform(true)` and max size clamp `(2000,2000)`.
- **Dependencies:** Qt Widgets painting/events (`QWidget`, `QPainter`, gesture classes), filesystem/image APIs (`QDir`, `QFileInfo`, `QImageReader`), logging.
- **Integration role:** Main behavior engine behind `MainWidget`; handles directory loading, rendering, input gestures, and adjacent-image preloading.
- **Risks:** `gestureEvent()` handles swipe vs pan with `if/else if` (not both in same event); swipe angle threshold is coarse; no explicit min/max zoom clamp; pan offset unbounded; large directories still load metadata list eagerly.
- **Study notes:** Android content-path comment explains why `QFileInfo` objects are kept and `absoluteFilePath()` used; double-click resets transform state.

### `sources/desktop/qtbase/examples/widgets/gestures/imagegestures/imagewidget.h`
- **Purpose:** Public/protected interface for gesture-capable image widget.
- **Important symbols/configuration:** `openDirectory(...)`, `grabGestures(...)`, overridden event handlers (`event`, `paintEvent`, `resizeEvent`, `mouseDoubleClickEvent`), private gesture handlers and navigation methods.
- **Dependencies:** `QWidget`, `QImage`, `QFileInfo`, forward-declared gesture event classes, logging category declaration.
- **Integration role:** Contract consumed by `MainWidget`; encapsulates image state + gesture logic.
- **Risks:** Declares `void loadImage();` (no args) that is not defined in provided `.cpp`; likely stale declaration and maintenance hazard.
- **Study notes:** State layout shows intended model: filesystem list + current index + neighboring image cache + transform accumulators.

### `sources/desktop/qtbase/examples/widgets/gestures/imagegestures/main.cpp`
- **Purpose:** Application bootstrap, CLI parsing, gesture enable/disable setup, and folder selection flow.
- **Important symbols/configuration:** CLI options `--no-pan`, `--no-pinch`, `--no-swipe`; positional `Directory`; HTML help dialog via `showHelp(...)`; logging guidance in app description (`QT_LOGGING_RULES=qt.examples.imagegestures.debug=true`).
- **Dependencies:** Qt Widgets app stack (`QApplication`, `QMessageBox`, `QFileDialog`), command line parser, standard paths.
- **Integration role:** Wires user inputs to `MainWidget` (`grabGestures`, `openDirectory`) and controls startup behavior.
- **Risks:** Directory validation only checks first positional arg; UX depends on filedialog availability (also enforced in `.pro`).
- **Study notes:** If no directory arg, prompts using `PicturesLocation` default; returns early on cancel.

### `sources/desktop/qtbase/examples/widgets/gestures/imagegestures/mainwidget.cpp`
- **Purpose:** Thin `QMainWindow` wrapper around `ImageWidget`.
- **Important symbols/configuration:** Sets `imageWidget` as central widget; initial window geometry = 75% of primary screen available area, centered.
- **Dependencies:** `ImageWidget`, `QGuiApplication`, `QScreen`, `QDir`.
- **Integration role:** Bridges top-level window concerns (title, geometry) with image interaction component.
- **Risks:** Uses primary screen only; multi-screen placement behavior is simplistic.
- **Study notes:** `openDirectory()` updates title to native-separated path, then delegates to `ImageWidget`.

### `sources/desktop/qtbase/examples/widgets/gestures/imagegestures/mainwidget.h`
- **Purpose:** Header for main window container class.
- **Important symbols/configuration:** `MainWidget` subclass, `grabGestures(...)`, slot `openDirectory(...)`, private `ImageWidget *imageWidget`.
- **Dependencies:** `QMainWindow`, forward declaration of `ImageWidget`.
- **Integration role:** Public API surface used by `main.cpp` to initialize gestures and content path.
- **Risks:** Raw pointer member relies on Qt parent ownership semantics (safe here but less explicit than smart-pointer style).
- **Study notes:** Minimal orchestration class; most behavior intentionally delegated to `ImageWidget`.

