# Research: sources/desktop/qtbase/tests/manual/repaint/widget/CMakeLists.txt

Source group: `group-017276-9e047a0112bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/repaint/widget/CMakeLists.txt`

- **Purpose:** Defines a Qt **manual test binary** named `widget` under repaint tests.
- **Important configuration/symbols:** Uses `qt_internal_add_manual_test(widget ...)` with `GUI`, sources `main.cpp` + shared header, and links `Qt::Gui` + `Qt::Widgets`.
- **Dependencies:** Qt internal CMake API (`qt_internal_add_manual_test`) and Widgets module.
- **Integration role:** CMake-side build entry for this manual repaint scenario; pairs with runtime behavior in `main.cpp`.
- **Risks/notes:**  
  - Relies on Qt internal build macro, so it is tied to Qt’s own build infrastructure.  
  - `../shared/shared.h` is shared test infrastructure; behavior depends on that file.

## `sources/desktop/qtbase/tests/manual/repaint/widget/main.cpp`

- **Purpose:** Interactive manual test app for repaint/update behavior when a child widget is moved, resized, geometry-adjusted, or scrolled.
- **Important symbols/configuration:**  
  - `Child : StaticWidget` and `TopLevel : StaticWidget` (both `Q_OBJECT`).  
  - Global `QWidget *c;` used as target child in button-triggered slots.  
  - Slots: `buttonResizeClicked`, `buttonMoveClicked`, `buttonMoveResizeClicked`, `buttonScrollClicked`.  
  - UI controls are `QPushButton`s with old-style `connect(... SIGNAL ... SLOT ...)`.  
  - Includes `#include "main.moc"` to compile meta-object code in single TU setup.
- **Dependencies:**  
  - `../shared/shared.h` (defines `StaticWidget`; likely custom paint/static behavior for repaint tests).  
  - Qt Widgets runtime (`QApplication`, `QPushButton`, `QWidget`, geometry/scroll APIs).
- **Integration role:** Core executable logic for the manual repaint test; exercises widget invalidation/repaint paths through direct geometry and scroll operations.
- **Risks/notes:**  
  - Global raw pointer `c` is simple but brittle if lifecycle changes.  
  - No assertions/automation; entirely manual observation.  
  - `scroll()` semantics can be platform/backing-store sensitive, so behavior may differ by environment.  
  - Minor typo in debug output (`"rezied"`), harmless but noisy for logs.
- **Study notes:**  
  - Good minimal harness to inspect repaint artifacts after incremental geometry changes.  
  - Check `StaticWidget` implementation to understand expected visual cues and repaint diagnostics.

## `sources/desktop/qtbase/tests/manual/repaint/widget/widget.pro`

- **Purpose:** qmake project definition for the same manual test (`main.cpp` + shared header).
- **Important configuration/symbols:** `QT += widgets`, `HEADERS += ../shared/shared.h`, `SOURCES += main.cpp`.
- **Dependencies:** qmake build system + Qt Widgets module.
- **Integration role:** Legacy/alternate build path alongside CMake, useful in mixed or transitional Qt test setups.
- **Risks/notes:** Dual build metadata (`CMakeLists.txt` and `.pro`) can drift if not updated together.

