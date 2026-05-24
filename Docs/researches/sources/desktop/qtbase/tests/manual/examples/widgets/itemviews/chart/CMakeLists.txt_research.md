# Research: sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/CMakeLists.txt

Source group: `group-017117-8f6efe23fae3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/CMakeLists.txt`
- **Purpose**: CMake build/install definition for the `chart` Qt Widgets manual example.
- **Important symbols/config**:
  - `project(chart LANGUAGES CXX)`, `cmake_minimum_required(3.16)`.
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`.
  - `qt_add_executable(chart ...)` with `main.cpp`, `mainwindow.*`, `pieview.*`.
  - `qt_add_resources(chart "chart" PREFIX "/Charts" FILES qtdata.cht)`.
  - Platform flags: `WIN32_EXECUTABLE`, `MACOSX_BUNDLE`; Linux-like link to `m`.
  - Install destination: `${INSTALL_EXAMPLESDIR}/widgets/itemviews/chart`.
- **Dependencies**: Qt6 Core/Gui/Widgets; system `libm` on Unix non-Apple/non-Haiku/non-Integrity/non-VxWorks.
- **Integration role**: Modern Qt6 build path; embeds sample data into Qt resource system used at runtime via `:/Charts/qtdata.cht`.
- **Risks**:
  - Dual build-system drift vs `chart.pro` if one is edited without the other.
  - Platform guard mismatch could break math linkage on niche targets.
- **Study notes**: Good reference for Qt6 example packaging + resource embedding and example install layout.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/chart.pro`
- **Purpose**: qmake build definition for same example (legacy/parallel build system).
- **Important symbols/config**:
  - `QT += widgets`.
  - `requires(qtConfig(filedialog))` gates build if file dialog feature unavailable.
  - `HEADERS`, `SOURCES`, `RESOURCES = chart.qrc`.
  - Unix conditional `LIBS += -lm` excluding mac/vxworks/integrity/haiku.
  - Install target path `$$[QT_INSTALL_EXAMPLES]/widgets/itemviews/chart`.
- **Dependencies**: Qt Widgets module + filedialog feature + optional `libm`.
- **Integration role**: Backward-compatible build route for environments still using qmake.
- **Risks**: Easy to forget parity updates with CMake file.
- **Study notes**: Shows canonical qmake feature-gating via `requires()`.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/chart.qrc`
- **Purpose**: Qt resource collection definition.
- **Important symbols/config**:
  - `<qresource prefix="/Charts">`.
  - Includes `qtdata.cht`.
- **Dependencies**: Qt resource compiler (`rcc`) via qmake/CMake resource integration.
- **Integration role**: Makes dataset available as `:/Charts/qtdata.cht` for startup load.
- **Risks**: Prefix/path changes will break hardcoded resource URI in `MainWindow`.
- **Study notes**: Minimal example of static data bundling with Qt resources.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/main.cpp`
- **Purpose**: Application entry point.
- **Important symbols/config**:
  - `QApplication app(argc, argv);`
  - Constructs `MainWindow`, `show()`, then `app.exec()`.
- **Dependencies**: Qt Widgets event loop; `mainwindow.h`.
- **Integration role**: Bootstraps UI and hands control to Qt event loop.
- **Risks**: None notable; standard pattern.
- **Study notes**: Canonical Qt Widgets `main()`.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/mainwindow.cpp`
- **Purpose**: Main UI controller: menu actions, model/view wiring, file I/O.
- **Important symbols/config**:
  - `setupModel()` creates `QStandardItemModel(8,2)` with `Label`/`Quantity` headers.
  - `setupViews()` places `QTableView` and custom `PieView` in `QSplitter`.
  - Shared `QItemSelectionModel` synchronizes table + pie selection.
  - Startup load: `loadFile(":/Charts/qtdata.cht")`.
  - File parsing format: CSV-like `label,quantity,color` (`Qt::DecorationRole` holds color on column 0).
  - Save path via `QFileDialog::getSaveFileName`.
- **Dependencies**: `PieView`, Qt Widgets classes, model/view framework, QFile/QTextStream.
- **Integration role**: Bridges persistent data format to model and exposes model to dual views.
- **Risks**:
  - `line.split(..., Qt::SkipEmptyParts)` can shift fields if empty values appear.
  - No parse error surfacing; invalid lines are silently skipped/partially inserted.
  - Column typing is implicit (`toDouble()` downstream), so malformed quantity strings degrade behavior.
- **Study notes**: Useful example of two synchronized item views sharing one model + one selection model.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/mainwindow.h`
- **Purpose**: `MainWindow` declaration and ownership graph.
- **Important symbols/config**:
  - Slots: `openFile()`, `saveFile()`.
  - Helpers: `setupModel()`, `setupViews()`, `loadFile(const QString&)`.
  - Members typed as abstractions: `QAbstractItemModel *model`, `QAbstractItemView *pieChart`.
- **Dependencies**: `QMainWindow`, Qt meta-object system (`Q_OBJECT`).
- **Integration role**: Encapsulates app-level composition while hiding concrete model/view types from interface.
- **Risks**: Abstract pointer types reduce compile-time specificity; misuse is possible if implementation changes.
- **Study notes**: Demonstrates forward declarations + abstraction-oriented member typing.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/pieview.cpp`
- **Purpose**: Custom `QAbstractItemView` implementation rendering/selecting pie-chart slices plus label list.
- **Important symbols/config**:
  - State: `validItems`, `totalValue`, geometry (`margin`, `totalSize`, `pieSize`), `QRubberBand`.
  - Core overrides: `indexAt`, `visualRect`, `scrollTo`, `setSelection`, `paintEvent`, cursor/navigation, row insert/remove/data change hooks.
  - Geometry math uses `std::atan2`, `qRadiansToDegrees`, radius checks to map mouse point -> slice.
  - Rendering:
    - Pie slices from column 1 numeric values.
    - Colors from column 0 `Qt::DecorationRole`.
    - Pattern fills for current/selected slices.
    - Label painting through delegate for column 0.
- **Dependencies**: Qt item-view internals, painting stack (`QPainter`, `QPainterPath`), scroll bars, selection model, math functions.
- **Integration role**: Demonstrates how to build a non-rectilinear custom view while remaining model/view-compatible.
- **Risks**:
  - `dataChanged()` recalculates only when `roles` contains `Qt::DisplayRole`; if role list is empty (common “all roles changed” case), totals may become stale.
  - Selection in `setSelection()` collapses to bounding rectangle, potentially selecting extra indexes not geometrically intersecting.
  - Frequent full-row scans for hit testing/painting; acceptable for demo sizes, not scalable.
- **Study notes**: High-value reference for implementing required `QAbstractItemView` virtuals and custom hit-region logic.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/pieview.h`
- **Purpose**: `PieView` interface and per-view state definition.
- **Important symbols/config**:
  - Declares required virtual overrides for custom item view behavior.
  - Internal helpers: `itemRect`, `itemRegion`, `rows`, `updateGeometries`.
  - Defaults: `totalSize=300`, `margin=0`, derived `pieSize`.
- **Dependencies**: `QAbstractItemView`, selection/painting/event APIs.
- **Integration role**: Contract for custom visualization used by `MainWindow`.
- **Risks**:
  - Geometry defaults are fixed constants; UI may feel cramped/awkward at extreme DPI/scale settings.
  - `pieSize` derived from mutable `margin` at initialization; changing `margin` later would require manual consistency updates.
- **Study notes**: Compact checklist of which virtuals a custom item view must implement.

### `sources/desktop/qtbase/tests/manual/examples/widgets/itemviews/chart/qtdata.cht`
- **Purpose**: Seed dataset for the chart example.
- **Important symbols/config**:
  - Line format: `<label>,<numeric quantity>,<hex color>`.
  - 14 sectors; includes high-value `"Other,38,#8080b3"`.
- **Dependencies**: Parsed by `MainWindow::loadFile`; colors consumed by `PieView` via `Qt::DecorationRole`.
- **Integration role**: Provides immediate visible content via embedded resource path.
- **Risks**:
  - Format is informal CSV (no escaping/quoting handling); commas in labels would break parsing.
  - Invalid color strings degrade visual fidelity.
- **Study notes**: Good fixture for testing parse/render/selection behavior in this example.

