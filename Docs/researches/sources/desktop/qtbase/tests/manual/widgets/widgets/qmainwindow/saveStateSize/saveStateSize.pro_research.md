# Research: sources/desktop/qtbase/tests/manual/widgets/widgets/qmainwindow/saveStateSize/saveStateSize.pro

Source group: `group-017388-bb5a2f8ffbf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/widgets/widgets/qmainwindow/saveStateSize/CMakeLists.txt`

**Purpose**
- Defines a Qt manual test binary named `saveStateSize` for the widgets/qmainwindow test area.

**Important symbols / configuration**
- `qt_internal_add_manual_test(saveStateSize ...)`: registers a **manual** (non-automated) test target.
- `GUI`: marks it as a GUI test executable.
- `SOURCES main.cpp`: single source entry point.
- `LIBRARIES Qt::Gui Qt::Widgets`: links required Qt modules.

**Dependencies**
- Qt build internals/macros (`qt_internal_add_manual_test`).
- Qt modules: `Gui`, `Widgets`.

**Integration role**
- CMake-side build integration for Qt’s internal/manual test suite.
- Parallel to qmake metadata in `.pro` (dual build-system support in Qt trees).

**Risks**
- Minimal; mostly build wiring. Risk is divergence from `.pro` if one gets updated and the other does not.

**Study notes**
- Confirms this test is intentionally manual and GUI-driven, not part of deterministic CI logic by default.

---

### `sources/desktop/qtbase/tests/manual/widgets/widgets/qmainwindow/saveStateSize/main.cpp`

**Purpose**
- Manual regression test for `QMainWindow::saveState()` behavior: verifies saved-state byte array size remains stable across toolbar area moves (top ↔ left), especially when returning to previously seen layout states.

**Important symbols / configuration**
- `class MainWindow : public QMainWindow` with `Q_OBJECT`.
- Toolbars:
  - Fixed toolbar: object name `"Toolbar"`.
  - Movable toolbar: object name `"Movable Toolbar"` (critical for state identity in save/restore serialization).
- UI workflow text in `QLabel` instructs tester through 5 steps.
- `checkState()` slot:
  - `stepCounter == 1`: capture `beforeMoveStateData = saveState()`.
  - `stepCounter == 2`: capture `afterMoveStateData = saveState()`.
  - `stepCounter >= 3`: compare current `saveState().size()` against baseline:
    - step 4 compares against moved state size.
    - other later steps compare against initial state size.
  - Reports via `QMessageBox` with `SUCCESS`/`FAIL`.
- State members:
  - `int stepCounter`
  - `QByteArray beforeMoveStateData`
  - `QByteArray afterMoveStateData`
- `#include "main.moc"` for single-file QObject moc handling.

**Dependencies**
- Qt Widgets stack: `QApplication`, `QMainWindow`, `QToolBar`, `QPushButton`, `QLabel`, `QVBoxLayout`, `QMessageBox`.
- Qt object system (`Q_OBJECT`, signal-slot connection).
- Runtime user interaction (dragging toolbar between areas).

**Integration role**
- Serves as a focused manual validation tool inside QtBase’s widget test suite for layout-state serialization stability.
- Helps catch regressions where toolbar movement history unexpectedly changes state encoding size.

**Risks**
- Manual-only: no automated assertion, so regressions can be missed in unattended CI.
- Uses size equality, not byte-for-byte semantic validation; identical size may still mask content differences.
- Step-order dependence (`stepCounter`) can produce misleading results if user deviates from instructions.
- Relies on deterministic behavior of toolbar drag/drop interactions across platforms/window managers.

**Study notes**
- Object names on toolbars are essential for meaningful `saveState()` behavior.
- This test targets a subtle stability property (serialization size consistency across repeated layout transitions), likely tied to past bugs in state bookkeeping.

---

### `sources/desktop/qtbase/tests/manual/widgets/widgets/qmainwindow/saveStateSize/saveStateSize.pro`

**Purpose**
- qmake project definition for the same manual test application.

**Important symbols / configuration**
- `QT += widgets`: pulls in widgets module.
- `TEMPLATE = app`: builds an application executable.
- `TARGET = saveStateSize`
- `SOURCES += main.cpp`

**Dependencies**
- qmake build system.
- Qt Widgets module.

**Integration role**
- Legacy/alternative build-system entry to keep test buildable in qmake-based workflows, mirroring CMake target intent.

**Risks**
- Potential configuration drift with `CMakeLists.txt` (module/source mismatches over time).

**Study notes**
- Confirms dual build metadata maintenance pattern common in Qt repositories.

