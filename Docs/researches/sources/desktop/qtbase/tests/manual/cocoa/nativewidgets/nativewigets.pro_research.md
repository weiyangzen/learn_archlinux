# Research: sources/desktop/qtbase/tests/manual/cocoa/nativewidgets/nativewigets.pro

Source group: `group-017065-0c7c937efeef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/cocoa/nativewidgets/CMakeLists.txt`

**Purpose**
- Defines a Qt manual test binary for Cocoa/native widget behavior under `qtbase/tests/manual`.

**Important symbols / configuration**
- `qt_internal_add_manual_test(nativewigets ...)`
  - Test target name is `nativewigets` (note the spelling).
  - Uses `GUI`.
  - Builds from `main.cpp`.
  - Links `Qt::Gui` and `Qt::Widgets`.

**Dependencies**
- Qt internal CMake test infrastructure (`qt_internal_add_manual_test`).
- Qt GUI + Widgets modules.

**Integration role**
- CMake-side build entry for the manual test executable in Qt’s test tree.

**Risks / oddities**
- Typo appears in target label/comment/name (`nativewigets` vs `nativewidgets`), which can cause discoverability/consistency issues across build systems or docs.

**Study notes**
- Compare this target name against directory name and `.pro` file naming to confirm whether typo is historical or accidental and whether external scripts depend on it.

---

### FILE: `sources/desktop/qtbase/tests/manual/cocoa/nativewidgets/main.cpp`

**Purpose**
- Implements an interactive manual GUI test with nested `QWidget`s that frequently repaint and can be forced to have native window handles (`winId()`), likely to exercise Cocoa native child-widget behavior.

**Important symbols / behavior**
- `class ColorWidget : public QWidget`
  - State: `QColor color; int s; int v;`
  - `changeColor()` sets HSV with randomized hue (`200..249`) and saturation/value tied to `s` (value currently also set from `s`).
  - Event handlers:
    - `mousePressEvent`, `mouseMoveEvent`: randomize color + repaint.
    - `enterEvent`: raise `s`/`v` to `200`, repaint.
    - `leaveEvent`: lower `s`/`v` to `75`, repaint.
  - `paintEvent`: fills full rect with current color.
- `main(...)`
  - Builds one top-level `ColorWidget` window containing 3 horizontal children (`w1`,`w2`,`w3`).
  - `w3` contains 3 vertical children (`w3_1..w3_3`) with zero margin.
  - `native = 1`; when true, calls `winId()` on all child widgets to force native backing windows.
  - Shows window at `640x480` and runs `QApplication::exec()`.

**Dependencies**
- `QtCore` (notably `QRandomGenerator`).
- `QtWidgets` (`QApplication`, `QWidget`, layouts, events, painting classes via widgets include).

**Integration role**
- Runtime test payload used by both qmake and CMake entries for manual Cocoa/native-widget validation.

**Risks / limitations**
- `changeColor()` uses `s` for both saturation and value (`setHsv(..., s, s)`), ignoring `v`; may be unintended and reduces clarity of enter/leave semantics.
- Non-`override` event handlers reduce compile-time override checking.
- Manual-only coverage; behavior verification is visual/interactive, not automated.
- Forcing many native child windows can expose platform-specific rendering/input quirks by design.

**Study notes**
- Key experiment toggle is `native`; useful to compare behavior with/without `winId()` forcing.
- Nested layout depth (`HBox` + inner `VBox`) is intentional for parent/child native widget interaction stress.

---

### FILE: `sources/desktop/qtbase/tests/manual/cocoa/nativewidgets/nativewigets.pro`

**Purpose**
- qmake project definition for the same manual test app.

**Important symbols / configuration**
- `TEMPLATE = app`
- `SOURCES += main.cpp`
- `QT += core widgets`
- Empty `HEADERS +=` stanza.

**Dependencies**
- Qt Core + Widgets modules (qmake-side declaration).

**Integration role**
- Legacy/parallel build-system entry (qmake) matching the CMake manual test source.

**Risks / oddities**
- File name uses `nativewigets.pro` spelling, consistent with CMake target typo; may complicate searching/tooling.
- Module list differs in wording from CMake (`core/widgets` vs `Gui/Widgets` linkage), though Widgets typically pulls needed GUI pieces.

**Study notes**
- Confirms dual build support (qmake + CMake) for this manual test; naming consistency should be checked across test registries/scripts.

