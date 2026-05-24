# Research: sources/desktop/qtbase/tests/manual/triangulator/triviswidget.cpp

Source group: `group-017335-7455b55eeadf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/triangulator/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test executable named `triangulator`.
- **Important symbols/configuration:** `qt_internal_add_manual_test(triangulator ...)`, module flags `GUI`, sources (`main.cpp`, `triviswidget.cpp/.h`), link targets `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
- **Dependencies:** Public Qt GUI/Widgets plus **private** GUI API (`Qt::GuiPrivate`), which is required by triangulation internals used later.
- **Integration role:** Build-system entry for CMake-based Qt builds; pairs with a legacy qmake file in the same directory.
- **Risks:** Private module dependency can break across Qt internal changes; this is expected for internal/manual tests.
- **Study notes:** Confirms this target is for developer/manual inspection, not production-stable API usage.

### FILE: `sources/desktop/qtbase/tests/manual/triangulator/main.cpp`
- **Purpose:** Minimal app bootstrap for the triangulation visualizer UI.
- **Important symbols/configuration:** `QApplication`, `QMainWindow`, central widget `new TriangulationVisualizer`, fixed initial size `1280x800`.
- **Dependencies:** Qt Widgets stack and `triviswidget.h`.
- **Integration role:** Entrypoint wiring the test UI into a runnable desktop app.
- **Risks:** No ownership issue (Qt parent ownership handles central widget).
- **Study notes:** No CLI/options; behavior is fully interactive via the widget controls.

### FILE: `sources/desktop/qtbase/tests/manual/triangulator/triangulator.pro`
- **Purpose:** qmake build definition for the same manual test.
- **Important symbols/configuration:** `TEMPLATE = app`, `TARGET = triangulator`, `QT += gui-private widgets`, source/header lists.
- **Dependencies:** Same private/public Qt modules as CMake path.
- **Integration role:** Legacy/parallel build support for environments still using qmake.
- **Risks:** Dual build metadata (CMake + qmake) can drift if one file is updated without the other.
- **Study notes:** Useful for comparing migration status from qmake to CMake in Qt test directories.

### FILE: `sources/desktop/qtbase/tests/manual/triangulator/triviswidget.cpp`
- **Purpose:** Implements UI controls and rendering logic to inspect triangulation output for stroke/fill paths.
- **Important symbols/configuration:**
- `ScrollArea` override suppresses normal wheel scrolling unless Ctrl is not pressed (Ctrl+wheel reserved for zoom in canvas flow).
- `TriangulationVisualizer` builds control panel: shape selector, stroke/fill toggle, stroke width, dashed mode, step-through limits, preview/info labels.
- `TriVisCanvas` stores sample `QPainterPath` shapes, generates preview images, triangulates geometry, and paints wireframe triangle edges.
- Triangulation internals: `QTriangulatingStroker`, `QDashedStrokeProcessor`, `qTriangulate`, `QTriangleSet`, `QVertexIndexVector`.
- Numeric controls/constants: `W/H=100`, `MAX_ZOOM=512`, `SCALE=100`, step limits (0 means unlimited).
- **Dependencies:** Qt Widgets/Painter classes plus private headers `qtriangulator_p.h` and `qtriangulatingstroker_p.h`.
- **Integration role:** Core manual-test behavior; emits `retriangulated` and `zoomChanged` so UI labels/scrollbars stay in sync with geometry state.
- **Risks:**
- Uses private Qt APIs and internal data layouts; fragile across Qt versions.
- Uses `QWheelEvent::delta()` (Qt5-style API), potentially problematic in newer Qt where angle delta APIs are preferred.
- Stroke rendering loop logic (`i -= 2` in strip traversal) is subtle and easy to regress.
- Fill indices branch copies raw memory for 32-bit index mode; assumes source size/type consistency.
- **Study notes:**
- Fill triangulation scales up then divides down (`SCALE`) to improve numeric robustness.
- Dashed stroke path is first expanded by `QDashedStrokeProcessor`, then triangulated by stroker.
- Suspicious geometry call: `addRoundedRect(TLX, TLY, TLX + 29, TLY + 29, ...)` passes width/height derived from origin constants, not pure extents.

### FILE: `sources/desktop/qtbase/tests/manual/triangulator/triviswidget.h`
- **Purpose:** Declares the two widgets: drawing canvas (`TriVisCanvas`) and control container (`TriangulationVisualizer`).
- **Important symbols/configuration:**
- `TriVisCanvas::Type` (`Stroke`, `Fill`) and `GeomType` (`Triangles`, `TriangleStrips`).
- Runtime mutators: shape index, stroke width/dash mode, step limits, retriangulation/preview regeneration.
- Data model: path list, preview caches, stroke/fill vertex/index buffers, zoom level, step-limit fields.
- Signals: `retriangulated()`, `zoomChanged(float,float)`.
- **Dependencies:** QWidget-based Qt UI types (`QComboBox`, `QRadioButton`, `QLabel`, `QSpinBox`, `QCheckBox`, `QScrollArea`).
- **Integration role:** Defines the public interaction surface used by `main.cpp` and the implementation in `triviswidget.cpp`.
- **Risks:** Minimal validation in setters (e.g., index bounds rely on UI correctness); direct mutable state pattern can hide ordering assumptions (`setType` + `retriangulate` expected by caller).
- **Study notes:** `geomType()` is derived from selected mode, not triangulator runtime metadata; for stroke mode, indices are not used (`indexCount() == 0`).

