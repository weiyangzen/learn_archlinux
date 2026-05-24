# Research: sources/desktop/qtbase/tests/manual/cocoa/appicon/CMakeLists.txt

Source group: `group-017062-b5d47b47fe28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/cocoa/appicon/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test executable named `appicon` for Cocoa/macOS behavior validation.
- **Important symbols/config:** Uses `qt_internal_add_manual_test(appicon ...)` with `GUI`, source `main.cpp`, and links `Qt::Gui` + `Qt::Widgets`.
- **Dependencies:** Qt internal CMake test infrastructure plus Widgets/Gui modules.
- **Integration role:** Build-system entry for modern CMake-based Qt test runs; counterpart to legacy qmake project file.
- **Risks:** Manual test is not automated in CI by itself; behavior regressions can slip if no human validation is done.
- **Study notes:** `qt_internal_add_manual_test` indicates this is developer/manual verification tooling, not a standard unit test target.

### `sources/desktop/qtbase/tests/manual/cocoa/appicon/README`
- **Purpose:** States expected runtime behavior: Dock icon should change after `QGuiApplication::setWindowIcon()` is triggered.
- **Important symbols/config:** References `setWindowIcon()` and a UI button action; expected result is a red Dock icon.
- **Dependencies:** Relies on macOS Dock integration and Qt application icon propagation.
- **Integration role:** Human test oracle for the manual app; clarifies pass/fail criterion.
- **Risks:** Contains a typo (“buttong”), and expected behavior wording is brief (no edge cases/timing notes).
- **Study notes:** Useful as acceptance criteria when validating Cocoa-specific icon update behavior.

### `sources/desktop/qtbase/tests/manual/cocoa/appicon/appicon.pro`
- **Purpose:** Legacy qmake project definition for the same manual test app.
- **Important symbols/config:** `QT += widgets`, `TEMPLATE = app`, `TARGET = appicon`, `SOURCES += main.cpp`.
- **Dependencies:** qmake build flow and Qt Widgets module.
- **Integration role:** Backward-compatible build path for environments still using qmake instead of CMake.
- **Risks:** Dual build definitions (CMake + qmake) can drift if updated unevenly.
- **Study notes:** Minimal project file; no platform guards here, so platform specificity is implicit from test location/context.

### `sources/desktop/qtbase/tests/manual/cocoa/appicon/main.cpp`
- **Purpose:** Implements a tiny manual GUI app to test runtime app icon change behavior.
- **Important symbols/config:**  
  - `TopWidget` with `Q_OBJECT` and slot `changeIcon()`.  
  - Old-style signal/slot connect: `connect(button, SIGNAL(clicked()), this, SLOT(changeIcon()));`  
  - `changeIcon()` creates `QPixmap(32,32)`, fills red, wraps in `QIcon`, calls `qApp->setWindowIcon(i)`.  
  - `#include "main.moc"` required due to `Q_OBJECT` in same translation unit.
- **Dependencies:** `QApplication`, `QPushButton`, `QVBoxLayout`, `QPixmap`, `QIcon`, global `qApp`.
- **Integration role:** Runtime artifact for manual Cocoa verification that icon updates propagate to macOS Dock entry.
- **Risks:**  
  - Manual-only verification (no automated assertion).  
  - Uses old macro-based signal/slot syntax (less compile-time checking than function-pointer syntax).  
  - Assumes visible Dock icon update reflects `setWindowIcon` propagation correctly.
- **Study notes:** Clean minimal repro-style test; useful for isolating platform behavior around app icon updates independent of larger app complexity.

