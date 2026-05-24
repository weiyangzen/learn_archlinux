# Research: sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/weatheranchorlayout.pro

Source group: `group-017235-c554fed333dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/CMakeLists.txt`

- **Purpose**: Defines a Qt manual test binary `weatheranchorlayout` using CMake and embeds image assets into Qt resources.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(weatheranchorlayout ...)` registers a manual (non-auto) test target.
  - Links `Qt::Gui`, `Qt::Widgets`.
  - `qt_add_resources(... PREFIX "/" FILES ...)` packs images under resource paths like `:/images/title.jpg`.
- **Dependencies**: Qt build internals + Widgets/Gui modules; image files in `images/`.
- **Integration role**: CMake-side build entry for this demo/test in `qtbase/tests/manual`.
- **Risks / notes**:
  - Resource list includes both `images/5days.jpg` and `images/details.jpg`, but `main.cpp` uses `5days.jpg` for `details`; `details.jpg` appears unused.
  - Being a manual test, CI signal is limited unless explicitly run.

---

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/main.cpp`

- **Purpose**: Demonstrates `QGraphicsAnchorLayout` with image-backed items (title/place/details/weather/tabbar) and custom painting/scaling behavior.
- **Important symbols/config**:
  - `PixmapWidget : QGraphicsLayoutItem`: wraps `QGraphicsPixmapItem`, implements layout size hints and scaling in `setGeometry`.
  - `PlaceWidget : QGraphicsWidget`: custom `paint()` draws image + reflected gradient effect; rescales in `resizeEvent`.
  - `Q_INIT_RESOURCE(weatheranchorlayout)`: loads compiled `.qrc` resources.
  - Anchor graph built with many `layout->addAnchor(...)` calls to constrain positions and spacing.
  - `sunnyWeather->setZValue(9999)` ensures overlay ordering.
- **Dependencies**: Qt Widgets/Graphics View stack (`QGraphicsScene`, `QGraphicsAnchorLayout`, `QPainter`, resource system).
- **Integration role**: Runtime/manual visual verification of anchor-layout behavior and resize behavior with graphics items.
- **Risks / notes**:
  - `GraphicsView` class is defined but not used; code instantiates plain `QGraphicsView`, so custom resize logic is inactive.
  - `PixmapWidget::setGeometry` divides by prior `r.width()/r.height()`; if source pixmap is invalid (0 size), scaling math can become unsafe.
  - `PlaceWidget::paint` does two identical `fillRect` calls; likely redundant.
  - No assertions/tests; correctness is visual/manual only.
  - Resource mismatch detail: `details` widget loads `:/images/5days.jpg`, not `details.jpg`.

---

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/weatheranchorlayout.pro`

- **Purpose**: qmake project file for the same manual example/test.
- **Important symbols/config**:
  - `QT += widgets`
  - `SOURCES += main.cpp`
  - `RESOURCES += weatheranchorlayout.qrc`
  - Install target to `$$[QT_INSTALL_EXAMPLES]/widgets/graphicsview/weatheranchorlayout`
- **Dependencies**: qmake-based Qt build flow; widgets module.
- **Integration role**: Legacy/alternative build system support alongside CMake.
- **Risks / notes**:
  - Dual build metadata (`.pro` + `CMakeLists.txt`) can drift over time if not kept synchronized.

---

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/weatheranchorlayout.qrc`

- **Purpose**: Declares embedded runtime resources for UI images.
- **Important symbols/config**:
  - `<qresource>` with files under `images/`.
  - Enables `:/images/...` lookups in code after `Q_INIT_RESOURCE`.
- **Dependencies**: Actual image files must exist and be packaged.
- **Integration role**: Resource manifest for qmake builds (and conceptually mirrored by CMake resource list).
- **Risks / notes**:
  - Includes `images/details.jpg`, which appears unused in current `main.cpp`.
  - Must stay aligned with CMake resource declaration to avoid build/runtime inconsistencies.

