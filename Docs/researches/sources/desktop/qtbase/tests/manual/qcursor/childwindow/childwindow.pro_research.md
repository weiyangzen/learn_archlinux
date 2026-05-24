# Research: sources/desktop/qtbase/tests/manual/qcursor/childwindow/childwindow.pro

Source group: `group-017224-d0cc1355071e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/qcursor/childwindow/CMakeLists.txt`

**Purpose**
- Defines a Qt manual test executable named `childwindow` in the `qcursor` test area.

**Important symbols/configuration**
- `qt_internal_add_manual_test(childwindow ...)`: Qt-internal helper for manual (non-automated) test targets.
- `GUI`: marks it as a GUI/manual test app.
- `SOURCES main.cpp`: single translation unit.
- `INCLUDE_DIRECTORIES .`: local include path.
- `LIBRARIES Qt::Gui`: links only Qt GUI module.

**Dependencies**
- Build-system dependency on Qt’s internal CMake macros.
- Runtime/build dependency on `Qt::Gui`.

**Integration role**
- CMake-side registration of the cursor child-window behavior test; ensures this manual test is buildable in Qt’s CMake pipeline.

**Risks**
- Manual tests are easy to skip in CI and can miss regressions unless explicitly run by humans.
- Uses internal Qt test macro; portability outside qtbase’s build environment is limited.

**Study notes**
- Compare with nearby manual cursor tests to see common target conventions (`qt_internal_add_manual_test` patterns).
- Useful as the canonical CMake build path for this test app.

---

### FILE: `sources/desktop/qtbase/tests/manual/qcursor/childwindow/childwindow.pro`

**Purpose**
- qmake project file for the same `childwindow` manual test.

**Important symbols/configuration**
- `TEMPLATE = app`: builds an application.
- `TARGET = childwindow`: output name.
- `INCLUDEPATH += .`
- `SOURCES += main.cpp`

**Dependencies**
- Implicit Qt module linkage via qmake defaults/project context (not explicitly listing modules here).
- qmake toolchain.

**Integration role**
- Legacy/parallel build metadata so the test can be built in qmake-based workflows in addition to CMake.

**Risks**
- Dual build metadata (`CMakeLists.txt` + `.pro`) can drift if one is updated without the other.
- Minimal module declarations may rely on inherited project defaults; can hide assumptions.

**Study notes**
- Check whether qtbase still actively validates qmake paths for manual tests or primarily CMake.
- If changing sources, update both build files to avoid split-brain build failures.

---

### FILE: `sources/desktop/qtbase/tests/manual/qcursor/childwindow/main.cpp`

**Purpose**
- Manual GUI test for cursor inheritance/override behavior across parent and child `QRasterWindow` instances, including runtime cursor toggling.

**Important symbols/configuration**
- `class CursorWindow : public QRasterWindow`
  - Constructor stores `QCursor` + `QColor`, sets or unsets cursor depending on shape (`ArrowCursor` => `unsetCursor()`).
  - `paintEvent(QPaintEvent*)`: paints solid background color for visual differentiation.
  - `mousePressEvent(QMouseEvent*)`: toggles between assigned cursor and default cursor (`QCursor()`), again using `unsetCursor()` for arrow/default.
- `main(...)`
  - Creates `QGuiApplication`.
  - Creates parent `w1` (blue, `SizeVerCursor`) and two child windows:
    - `w2` (red, `OpenHandCursor`) at `(0,0,100,100)`
    - `w3` (green, `IBeamCursor`) at `(100,100,100,100)`
  - Children are parented to `w1`; clicking any window toggles its cursor state.

**Dependencies**
- `#include <QtGui>` umbrella include (pulls GUI types: `QGuiApplication`, `QRasterWindow`, `QPainter`, `QCursor`, events, colors).
- Event loop via `app.exec()`.

**Integration role**
- Human-observable regression probe for cursor resolution in nested windows:
  - explicit cursor set vs unset/default,
  - parent-child interaction,
  - dynamic changes on mouse press.

**Risks**
- Manual-only verification; no assertions or automated pass/fail criteria.
- Behavior can vary by platform/windowing backend (cursor semantics differ across OS/compositor).
- Uses broad include (`<QtGui>`), which can obscure exact compile-time dependencies.

**Study notes**
- Key behavior under test is `setCursor()` vs `unsetCursor()` and whether child windows correctly display/update their own cursor relative to parent.
- For modernization/automation, potential extension is synthetic input + cursor-shape introspection, but current test is intentionally visual/manual.

