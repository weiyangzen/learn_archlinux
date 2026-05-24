# Research: sources/desktop/qtbase/tests/manual/qglyphruns/glyphruninspector.cpp

Source group: `group-017231-f7401cbe615f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/CMakeLists.txt`
- **Purpose**: Declares a Qt manual test executable `qglyphrun` for interactive glyph-run inspection.
- **Important symbols/config**: `qt_internal_add_manual_test`, `GUI`, explicit source list, `LIBRARIES Qt::Gui Qt::Widgets`, `ENABLE_AUTOGEN_TOOLS uic`.
- **Dependencies**: Qt build system internals, Widgets + Gui modules, `.ui` files compiled via `uic`.
- **Integration role**: Wires all controller/view/inspector widgets into one manual test target.
- **Risks**: Manual-test target is not part of automated validation; regressions can slip unless humans run it.
- **Study notes**: Good entry point for understanding test composition and which files define runtime behavior.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/controller.cpp`
- **Purpose**: Central UI orchestrator; reacts to user controls, updates text layout, forwards selected glyph-run slice to inspector, and routes inspector bounds back to view.
- **Important symbols/config**: `Controller::updateViews()`, `Controller::updateRange()`, signal/slot wiring in ctor, range enable via `gbRange`, line width scaling from slider to pixel width.
- **Dependencies**: Generated `Ui::Controller`, `GlyphRunInspector`, `View`, Qt widgets (`QCheckBox`, `QPlainTextEdit`, `QSlider`, `QSpinBox`, `QFontComboBox`), `QTextOption`.
- **Integration role**: Glue layer between editable source text, rendered layout (`View`), and glyph details (`GlyphRunInspector`).
- **Risks**:
  - Wrap mode selection appears wrong: `ui->cbWrap ? ...` tests widget pointer, not checked state; effectively always selects wrap mode.
  - Range math (`sbTo - start + 1`) assumes valid ordering; UI may allow `to < from` edge case.
  - Replacing `\n` with `QChar::LineSeparator` changes original text semantics for downstream indexing assumptions.
- **Study notes**: This is the behavioral hub; inspect first when debugging mismatches between rendered lines and inspector content.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/controller.h`
- **Purpose**: Declares top-level controller widget and its update slots.
- **Important symbols/config**: `updateViews()`, `updateRange()`, `Ui::Controller *ui`.
- **Dependencies**: `QWidget`, Qt meta-object system (`Q_OBJECT`), generated UI class.
- **Integration role**: Public type used by `main.cpp`; private slots coordinate all runtime updates.
- **Risks**: Minimal; ownership is raw pointer but released in dtor.
- **Study notes**: Interface is intentionally thin; logic lives in `.cpp`.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/controller.ui`
- **Purpose**: Designer-defined layout for the main manual-test window.
- **Important symbols/config**:
  - Inputs: `teSourceString`, `cbWrap` (default checked), `fcbFont`.
  - Range controls: checkable `gbRange`, `sbFrom`, `sbTo`.
  - Display area: custom widgets `View` and `GlyphRunInspector`, plus `hsLineWidth` (1–100, default 100).
  - Action: `pbQuit` connected to `Controller::close()`.
- **Dependencies**: Custom widget headers `view.h`, `glyphruninspector.h`; Qt Designer XML/uic pipeline.
- **Integration role**: Defines widget names consumed directly by `controller.cpp`.
- **Risks**:
  - Spin boxes have no explicit min/max policy in UI; runtime sets max only.
  - UI-level defaults strongly influence behavior (e.g., wrap enabled at startup).
- **Study notes**: Field names map 1:1 to controller logic; useful when tracing signal wiring.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/glyphruninspector.cpp`
- **Purpose**: Displays glyph runs in tabs and emits selected run bounds for visualization.
- **Important symbols/config**: `updateLayout(QTextLayout*, int, int)`, `updateVisualizationForTab()`, `QTextLayout::glyphRuns(..., RetrieveAll)`, `m_tabWidget`, `m_content`.
- **Dependencies**: `QTextLayout`, `QGlyphRun`, `SingleGlyphRun`, `QTabWidget`, layouts/signals.
- **Integration role**: Converts layout glyph-run extraction into per-run detail widgets; publishes selected run bounds to `View`.
- **Risks**:
  - Clears/rebuilds tab content on every update; potentially expensive for large texts.
  - Assumes `layout` pointer is valid and current.
- **Study notes**: Key file for understanding how QTextLayout run slicing (`start`, `length`) maps to UI tabs.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/glyphruninspector.h`
- **Purpose**: Declares inspector widget API and bounds-update signal.
- **Important symbols/config**: `updateLayout(...)`, signal `updateBounds(const QRegion&)`, slot `updateVisualizationForTab()`.
- **Dependencies**: `QWidget`, forward declarations (`QTextLayout`, `QTabWidget`, `SingleGlyphRun`), `QList`.
- **Integration role**: Contract used by `Controller` and `View` signal/slot integration.
- **Risks**: Raw pointer list requires disciplined lifecycle management (handled in `.cpp` via `qDeleteAll`).
- **Study notes**: Signal shape (`QRegion`) explains overlay behavior in `View`.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/main.cpp`
- **Purpose**: Application entry point for the manual test.
- **Important symbols/config**: `QApplication`, stack-allocated `Controller`, `showMaximized()`, `app.exec()`.
- **Dependencies**: Qt Widgets application runtime, `Controller`.
- **Integration role**: Boots full UI and event loop.
- **Risks**: None significant; maximized start may mask layout issues that appear in smaller windows.
- **Study notes**: Confirms test is interactive/manual only (no test harness logic).

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/singleglyphrun.cpp`
- **Purpose**: Populates a table with per-glyph details from one `QGlyphRun` and computes aggregate glyph bounds.
- **Important symbols/config**:
  - `updateGlyphRun(const QGlyphRun&)`.
  - Extracted vectors: `glyphIndexes`, `stringIndexes`, `positions`.
  - Table columns: glyph index, position, string index, unicode, character, glyph alpha-map icon.
  - Bounds accumulation via `rawFont().boundingRect()` translated by glyph position.
- **Dependencies**: Generated `Ui::SingleGlyphRun`, `QGlyphRun`, `QRawFont`, `QTableWidgetItem`, `QImage/QPixmap/QIcon`, `QRegion`.
- **Integration role**: Detailed per-run inspector content used by `GlyphRunInspector` tabs; provides `bounds()` for overlay.
- **Risks**:
  - Assumes `stringIndexes` are valid for `sourceString().at(...)`; malformed runs could trigger out-of-range access.
  - Per-glyph alpha map/image creation may be heavy for large runs.
- **Study notes**: Best file for understanding raw shaping output and glyph-to-source mapping.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/singleglyphrun.h`
- **Purpose**: Declares single-run detail widget and stored bounds.
- **Important symbols/config**: `updateGlyphRun`, inline `bounds()`, members `Ui::SingleGlyphRun*`, `QRegion m_bounds`.
- **Dependencies**: `QWidget`, `QGlyphRun`, generated UI class.
- **Integration role**: Building block inserted into inspector tabs.
- **Risks**: None notable beyond ownership of UI pointer (freed in dtor).
- **Study notes**: Small API surface keeps run-specific logic encapsulated.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/singleglyphrun.ui`
- **Purpose**: Designer layout for one glyph-run table view.
- **Important symbols/config**: `QTableWidget twGlyphRun` with 6 fixed columns matching runtime population order.
- **Dependencies**: Qt Widgets Designer/uic.
- **Integration role**: Presentation container used by `SingleGlyphRun::updateGlyphRun`.
- **Risks**: No explicit sizing/resize mode config shown; large content may be less readable without manual column tuning.
- **Study notes**: Column naming is the canonical semantic mapping for per-glyph data.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/view.cpp`
- **Purpose**: Renders `QTextLayout` output and optional highlighted glyph bounds.
- **Important symbols/config**:
  - `updateLayout(...)` creates/reuses `QTextLayout`, sets text/wrap/font, manually lays out lines with provided width.
  - `sizeHint()` returns layout bounding size.
  - `paintEvent()` draws text then translucent yellow `QRegion` overlay.
- **Dependencies**: `QTextLayout/QTextLine`, `QPainter`, QWidget geometry/update lifecycle.
- **Integration role**: Visual text surface synchronized with controller settings and inspector-selected bounds.
- **Risks**:
  - Reusing existing `QTextLayout` is efficient, but repeated full relayout can still be costly on large text.
  - Width comes externally; unexpected zero/small widths could degrade layout readability.
- **Study notes**: Overlay draw order (text first, highlight second) is intentional for visual debugging.

## FILE: `sources/desktop/qtbase/tests/manual/qglyphruns/view.h`
- **Purpose**: Declares rendering widget API and state for layout + highlight region.
- **Important symbols/config**: `updateLayout`, `sizeHint`, `layout()` accessor, slot `setVisualizedBounds`, members `QTextLayout *m_layout`, `QRegion m_bounds`.
- **Dependencies**: `QWidget`, `QTextOption`, forward-declared `QTextLayout`.
- **Integration role**: Shared surface: controller writes layout data, inspector-driven signal updates highlight bounds.
- **Risks**: Exposes raw `QTextLayout*` via `layout()`; callers must avoid storing stale pointers across relayout/destruction.
- **Study notes**: The `layout()` accessor is the handoff point enabling inspector extraction without duplicating layout logic.

