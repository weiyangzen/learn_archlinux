# Research: sources/desktop/qtbase/tests/manual/examples/opengl/paintedwindow/paintedwindow.cpp

Source group: `group-017100-30afdde6401a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/opengl/paintedwindow/CMakeLists.txt`

**Purpose**
- Defines a Qt 6 CMake build for the `paintedwindow` manual OpenGL example.

**Important symbols/configuration**
- `project(paintedwindow LANGUAGES CXX)`
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui OpenGL)`
- `qt_add_executable(...)` with `main.cpp`, `paintedwindow.cpp/.h`
- `WIN32_EXECUTABLE TRUE`, `MACOSX_BUNDLE TRUE` for platform-native app packaging
- Install path rooted at `INSTALL_EXAMPLESDIR` (default `examples`), then `opengl/paintedwindow`

**Dependencies**
- Qt modules: `Qt6::Core`, `Qt6::Gui`, `Qt6::OpenGL`
- CMake >= 3.16 and Qt’s CMake functions (`qt_standard_project_setup`)

**Integration role**
- Primary modern build entry for this example in Qt6-style builds.
- Places output into the examples tree for distribution/testing.

**Risks**
- Assumes OpenGL module availability in the Qt build/environment.
- Example install destination can vary if `INSTALL_EXAMPLESDIR` is externally overridden.

**Study notes**
- Good reference for minimal Qt6 OpenGL example packaging with cross-platform app flags.

---

### `sources/desktop/qtbase/tests/manual/examples/opengl/paintedwindow/main.cpp`

**Purpose**
- Minimal GUI app bootstrap: constructs `QGuiApplication`, creates/shows `PaintedWindow`, enters event loop.

**Important symbols/configuration**
- `QGuiApplication app(argc, argv);`
- `PaintedWindow window; window.show();`
- `return app.exec();`

**Dependencies**
- `QGuiApplication` (Qt GUI runtime)
- Local `paintedwindow.h`

**Integration role**
- Thin entrypoint delegating all rendering/orientation behavior to `PaintedWindow`.

**Risks**
- None functionally significant; includes `<QRect>` though unused (minor hygiene issue).

**Study notes**
- Clean example of non-`QWidget` Qt app startup using `QWindow` subclass.

---

### `sources/desktop/qtbase/tests/manual/examples/opengl/paintedwindow/paintedwindow.cpp`

**Purpose**
- Implements a `QWindow` that renders via `QOpenGLPaintDevice` + `QPainter`, with animated orientation transitions and mouse-triggered orientation cycling.

**Important symbols/configuration**
- Surface/context setup:
- `QSurfaceFormat` with stencil buffer (`8`) and multisampling (`4`)
- `setSurfaceType(QWindow::OpenGLSurface)`, `setFormat(format)`, explicit `QOpenGLContext`
- Animation:
- `QPropertyAnimation` on property `rotation` from `0` to `1`, duration `500ms`
- Orientation handling:
- Uses `QScreen::transformBetween`, `mapBetween`, `angleBetween`
- `orientationChanged()` pre-renders previous/next orientation frames to `m_prevImage`/`m_nextImage`
- Paint path:
- Clears transparent background, draws blue ellipse, then either:
- blends rotated transition images during animation, or
- draws “Hello” text in stable orientation via `paint(QPainter*, QRect)`

**Dependencies**
- Qt GUI/OpenGL painting stack: `QOpenGLContext`, `QOpenGLPaintDevice`, `QPainter`, `QPainterPath`, `QScreen`
- Animation/signals: `QPropertyAnimation`, `QAbstractAnimation`
- Window lifecycle/events: `exposeEvent`, `mousePressEvent`

**Integration role**
- Core behavior demo for manual testing of orientation transforms + OpenGL-backed QPainter rendering in a `QWindow`.

**Risks**
- Manual example, not hardened production code:
- No explicit `QOpenGLContext::makeCurrent`/`create` failure handling
- `m_paintTimer` exists in header but unused in implementation
- Transition math assumes discrete screen orientation angles (works for Qt orientation enums, less general)
- Rendering is event/animation driven only; no continuous redraw loop

**Study notes**
- Useful pattern for combining:
- offscreen `QImage` snapshots,
- orientation transform utilities on `QScreen`,
- property animation-driven crossfade/rotation transition.

---

### `sources/desktop/qtbase/tests/manual/examples/opengl/paintedwindow/paintedwindow.h`

**Purpose**
- Declares `PaintedWindow` API/state, including Qt meta-object property `rotation` for animation.

**Important symbols/configuration**
- `class PaintedWindow : public QWindow`
- `Q_OBJECT`
- `Q_PROPERTY(qreal rotation READ rotation WRITE setRotation NOTIFY rotationChanged)`
- Slots: `paint()`, `setRotation()`, `orientationChanged()`, `rotationDone()`
- Event overrides: `exposeEvent`, `mousePressEvent`
- State for OpenGL context, transition images, orientation targets, animation object

**Dependencies**
- Qt windowing/meta-object types (`QWindow`, signals/slots, property system)
- Forward declaration of `QOpenGLContext`
- Includes for `QImage`, `QPropertyAnimation`, and some OpenGL headers

**Integration role**
- Interface boundary for the demo window used by `main.cpp` and MOC-generated Qt signal/slot wiring.

**Risks**
- Some includes/members appear unused in current implementation:
- `qopenglshaderprogram.h`, `qopenglframebufferobject.h`, `QColor`, `QTime`, `QTimer *m_paintTimer`
- Raw pointer members rely on Qt parent ownership patterns; acceptable here but less explicit than smart pointers.

**Study notes**
- Demonstrates classic Qt property-animation contract with `Q_PROPERTY` + notifier signal.

---

### `sources/desktop/qtbase/tests/manual/examples/opengl/paintedwindow/paintedwindow.pro`

**Purpose**
- qmake build definition for the same example (legacy/alternate build system).

**Important symbols/configuration**
- `QT += opengl`
- `HEADERS += paintedwindow.h`
- `SOURCES += paintedwindow.cpp main.cpp`
- Install target path: `$$[QT_INSTALL_EXAMPLES]/opengl/paintedwindow`

**Dependencies**
- qmake project tooling
- Qt OpenGL module presence

**Integration role**
- Provides backward-compatible qmake build path alongside CMake.

**Risks**
- Dual build definitions (`CMakeLists.txt` + `.pro`) can drift if not maintained in sync.

**Study notes**
- Common Qt repository pattern during/after migration from qmake to CMake.

