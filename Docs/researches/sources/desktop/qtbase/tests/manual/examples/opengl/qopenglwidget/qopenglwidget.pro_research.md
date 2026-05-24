# Research: sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/qopenglwidget.pro

Source group: `group-017101-6d32e48d9a40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the `qopenglwidget` manual example.
- **Important symbols/config:**
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui OpenGL OpenGLWidgets Widgets)`
  - `qt_add_executable(qopenglwidget ...)`
  - `qt6_add_resources(... PREFIX "/" FILES qt.png)` embeds texture at `:/qt.png`
  - `WIN32_EXECUTABLE` and `MACOSX_BUNDLE` target properties
- **Dependencies:** Qt 6 Core/Gui/OpenGL/OpenGLWidgets/Widgets; resource file `qt.png`.
- **Integration role:** Primary Qt6/CMake entrypoint; installs example under `${INSTALL_EXAMPLESDIR}/opengl/qopenglwidget`.
- **Risks:** Dual build-system maintenance (also `.pro`) can drift; install path depends on external `INSTALL_EXAMPLESDIR`.
- **Study notes:** Confirms runtime texture path expectation (`:/qt.png`) used by GL code.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/bubble.cpp`
- **Purpose:** Implements lightweight animated “bubble” overlay objects rendered via `QPainter`.
- **Important symbols/config:**
  - `Bubble::updateCache()` pre-renders gradient ellipse into cached `QImage`
  - `drawBubble()` draws cached image with opacity and translation
  - `move(const QRect &bbox)` performs boundary reflection physics
  - `randomColor()` uses `QRandomGenerator::global()`
- **Dependencies:** Qt Widgets/Painter stack (`QPainter`, `QImage`, gradients, pens), random generator.
- **Integration role:** Used by `GLWidget` as 2D overlay layer after native OpenGL painting.
- **Risks:** Manual heap management (`QImage *cache`) relies on disciplined deletion; frequent `updateBrush()` triggers cache reallocation.
- **Study notes:** Good example of mixing cached CPU-side painter effects with GPU scene rendering.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/bubble.h`
- **Purpose:** Declares `Bubble` state and API for rendering/movement.
- **Important symbols/config:**
  - Public methods: `drawBubble`, `updateBrush`, `move`, `updateCache`, `rect`
  - State: position/velocity/radius/colors/`QBrush` plus `QImage *cache`
- **Dependencies:** Qt value types (`QBrush`, `QColor`, `QPointF`, `QRect(F)`), forward-declared `QPainter`.
- **Integration role:** Consumed by `GLWidget` container (`QList<Bubble*>`) for animation.
- **Risks:** Non-owning/raw-pointer style means copy semantics would be unsafe (no custom copy/move disabled here).
- **Study notes:** Minimal class with explicit destructor due to heap-owned image cache.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/glwidget.cpp`
- **Purpose:** Core rendering widget demonstrating `QOpenGLWidget` usage, shader/VBO setup, animation, and QWidget integration.
- **Important symbols/config:**
  - `initializeGL()`: creates texture, compiles/links two shader programs, uploads geometry/VBOs, context-destruction hook.
  - `paintGL()`: native GL pass (logo or textured cube), then optional `QPainter` bubble overlay + FPS text.
  - `reset()`: deletes GL and bubble resources and disconnects context watcher.
  - `createGeometry()/quad()/extrude()`: procedurally builds Qt logo mesh.
  - `paintTexturedCube()`: lazily initializes cube VBO with vertices/UVs/normals.
  - `setTransparent()`: toggles `Qt::WA_AlwaysStackOnTop` and updates top-level backing store.
- **Dependencies:** Qt OpenGL APIs (`QOpenGLFunctions`, shaders, VBO, texture), Qt painting, `MainWindow`, `Bubble`.
- **Integration role:** Main visual component used in scroll area, grid, tabs, and detached top-level window scenarios.
- **Risks:**
  - Shader compile/link status not checked explicitly.
  - Raw pointer ownership for GL objects/bubbles increases lifecycle complexity.
  - Behavior depends on context recreation semantics; `reset()` correctness is critical.
- **Study notes:** Demonstrates recommended `QOpenGLWidget` lifecycle handling via `aboutToBeDestroyed` and `makeCurrent()/doneCurrent()` resource teardown.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/glwidget.h`
- **Purpose:** Declares `GLWidget` API, rendering hooks, and GL/UI state.
- **Important symbols/config:**
  - Inherits `QOpenGLWidget` + `QOpenGLFunctions`
  - Slots for runtime toggles: scaling, logo/texture mode, bubbles, transparency
  - Private state includes shader program handles, VBOs, uniforms/attributes, bubble list, optional overlay buttons
- **Dependencies:** Qt OpenGL, math/container classes, `QPushButton`, forward-declared GL classes.
- **Integration role:** Contract between UI controls (`MainWindow`) and rendering implementation (`glwidget.cpp`).
- **Risks:** Extensive mutable state and raw pointers; destructor/reset ordering must remain consistent.
- **Study notes:** Header clearly exposes interactive controls expected from menus/sliders/check boxes.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/main.cpp`
- **Purpose:** Application bootstrap and global surface-format/CLI configuration.
- **Important symbols/config:**
  - CLI options: `--multisample`, `--srgb`
  - `QSurfaceFormat` defaults: depth 24, stencil 8, optional `setColorSpace(QColorSpace::SRgb)`, optional `setSamples(4)`
  - Creates and shows `MainWindow` at `1280x720`
- **Dependencies:** `QApplication`, command-line parser, `QSurfaceFormat`, `MainWindow`.
- **Integration role:** Ensures all created `QOpenGLWidget`s inherit requested default format.
- **Risks:** Global default format must be set before GL surfaces are created (done correctly here).
- **Study notes:** `--srgb` CLI pairs with `GLWidget` internal `--srgb` texture-format check.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/mainwindow.cpp`
- **Purpose:** Builds demo UI around one or more `GLWidget`s and exposes behavior toggles.
- **Important symbols/config:**
  - Creates primary `GLWidget` in `QScrollArea`
  - Timer-driven vs self-scheduled updates (`timerBased` checkbox + `QTimer`)
  - Menu actions switch logo/texture/bubbles and open tabbed-window demo
  - `addNew()` adds colored extra GL widgets into grid layout
  - `showNewWindow()` demonstrates tab add/close and reparenting widget to top-level window
- **Dependencies:** Qt Widgets (menus, layouts, tabs, controls), `GLWidget`, `QRandomGenerator`.
- **Integration role:** Manual test harness for rendering behavior, update strategy, parenting/reparenting edge cases.
- **Risks:**
  - Raw widget pointers stored in `m_glWidgets`; lifecycle safety depends on Qt parent ownership patterns.
  - `resizeEvent` assumes `m_glWidgets[0]` exists.
  - Reparenting flow is intentionally complex and can expose stacking/ownership pitfalls.
- **Study notes:** Useful for studying practical `QOpenGLWidget` embedding scenarios (scroll, grid, tab, top-level migration).

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/mainwindow.h`
- **Purpose:** Declares `MainWindow` control surface and widget/timer bookkeeping.
- **Important symbols/config:**
  - Methods: `addNew()`, `showNewWindow()`, `timerEnabled()`
  - Slots: `updateIntervalChanged`, `timerUsageChanged`
  - State: `QTimer*`, `QGridLayout*`, placement indices, `QList<QOpenGLWidget*>`
- **Dependencies:** `QMainWindow`, `QTimer`, `QGridLayout`, forward `QOpenGLWidget`.
- **Integration role:** Connects UI events to global update policy and multi-widget layout growth.
- **Risks:** Pointer container does not auto-prune deleted widgets unless managed elsewhere.
- **Study notes:** Exposes exactly the hooks consumed by `GLWidget` (`timerEnabled`, `addNew`, `showNewWindow`).

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/qopenglwidget.pro`
- **Purpose:** qmake build definition equivalent for the example.
- **Important symbols/config:**
  - `QT += widgets opengl openglwidgets`
  - Lists source/header/resource files
  - Install target to `$$[QT_INSTALL_EXAMPLES]/opengl/qopenglwidget`
- **Dependencies:** qmake toolchain + same Qt modules/resources as CMake build.
- **Integration role:** Backward/alternative build path for environments still using qmake.
- **Risks:** Potential divergence from `CMakeLists.txt` if one side changes.
- **Study notes:** Confirms dual-supported build systems in this example directory.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/qt.png`
- **Purpose:** PNG texture asset used for textured-cube rendering.
- **Important symbols/config:** Loaded as Qt resource and accessed by runtime path `:/qt.png`.
- **Dependencies:** Referenced by `texture.qrc`, bundled by both CMake (`qt6_add_resources`) and qmake (`RESOURCES += texture.qrc`).
- **Integration role:** Visual input for `QOpenGLTexture(QImage(":/qt.png"))` in `GLWidget::initializeGL()`.
- **Risks:** Binary asset; corruption/missing registration would break textured mode.
- **Study notes:** No source-level semantics beyond being a texture payload.

### `sources/desktop/qtbase/tests/manual/examples/opengl/qopenglwidget/texture.qrc`
- **Purpose:** Qt resource collection manifest for texture embedding.
- **Important symbols/config:** Single `<file>qt.png</file>` in default `<qresource>` namespace.
- **Dependencies:** Consumed by qmake build; conceptually mirrored in CMake resource declaration.
- **Integration role:** Provides compile-time resource packaging and runtime `:/qt.png` lookup compatibility.
- **Risks:** If file name/path changes without updating this manifest (and CMake resource list), runtime load fails.
- **Study notes:** Minimal but central bridge between binary asset and OpenGL texture initialization.

