# Research: sources/desktop/qtbase/tests/manual/widgets/itemviews/qtablewidget-sort-indicator/CMakeLists.txt

Source group: `group-017374-985012532fad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/widgets/itemviews/qtablewidget-sort-indicator/CMakeLists.txt`

**Purpose**
- Declares a Qt **manual test** executable named `qtablewidget-sort-indicator` for widget/itemview behavior validation.

**Important symbols/configuration**
- `qt_internal_add_manual_test(qtablewidget-sort-indicator ...)`
- `GUI` target type (desktop GUI app, not an automated test).
- `SOURCES`: `main.cpp`
- `LIBRARIES`:
  - `Qt::CorePrivate`
  - `Qt::Gui`
  - `Qt::Widgets`

**Dependencies**
- Build-time dependency on Qt internal test infrastructure (`qt_internal_add_manual_test`).
- Runtime dependency on Qt Widgets stack.

**Integration role**
- Registers this app in QtBase’s manual test suite under widget itemviews, likely used for human verification of sort-indicator rendering/clipping regressions.

**Risks**
- Uses `Qt::CorePrivate`, which can be unstable across internal refactors.
- Manual-only coverage: no CI assertion for pass/fail rendering outcomes.

**Study notes**
- Confirm why `CorePrivate` is needed; this file itself suggests no obvious private API usage.
- Useful anchor when tracing how manual GUI tests are grouped/enabled in QtBase builds.

---

### FILE: `sources/desktop/qtbase/tests/manual/widgets/itemviews/qtablewidget-sort-indicator/main.cpp`

**Purpose**
- Interactive repro/verification tool for `QTableWidget` header sort-indicator alignment and text clipping behavior under custom stylesheet settings.

**Important symbols/configuration**
- `createStyleSheet(const char *sortArrowPos)`: generates QSS with configurable `subcontrol-position` for `QHeaderView::up-arrow` / `down-arrow`.
- QSS key rules:
  - `QHeaderView::section` styling (background, padding, border, bold font).
  - Arrow size fixed to `24x24`.
  - `subcontrol-origin: padding`.
- UI controls:
  - Three `QRadioButton`s map to positions:
    - left: `"center left"`
    - center: `"top center"`
    - right: `"center right"`
- Table setup:
  - `QTableWidget(3, 2)`
  - headers: `"Header"`, `"LongHeaderText"`
  - sorting enabled via `setSortingEnabled(true)`.
- Manual instructions embedded in HTML `QLabel`.
- Initial state set with `leftButton.click()`.

**Dependencies**
- Qt Widgets classes: `QApplication`, `QTableWidget`, `QHeaderView`, layouts, buttons, label.
- Lambda signal/slot connections for dynamic stylesheet updates.

**Integration role**
- Serves as a focused manual regression probe for header rendering edge cases when sort arrows are repositioned.
- Helps validate expected UX behavior across style/paint paths in `QHeaderView` + stylesheet engine.

**Risks**
- Visual pass criteria are human-interpreted; outcomes can vary by platform style/theme/font/DPI.
- Hardcoded arrow size (`24px`) may exaggerate or mask issues depending on scaling.
- Relies on QSS behavior (`subcontrol-position`) that may differ subtly across style engines.

**Study notes**
- This test isolates *painting/layout* effects, not model/sorting correctness.
- Good candidate to run when touching:
  - `QHeaderView` paint/layout
  - stylesheet subcontrol positioning
  - text clipping logic in header sections.
- Expected behavior (from instructions):
  - Left/right alignment: text clips without shifting position.
  - Center alignment: no clipping overlap with text.

