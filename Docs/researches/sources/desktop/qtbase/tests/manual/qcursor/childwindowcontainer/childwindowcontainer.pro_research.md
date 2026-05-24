# Research: sources/desktop/qtbase/tests/manual/qcursor/childwindowcontainer/childwindowcontainer.pro

Source group: `group-017225-9efabb1b038a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/qcursor/childwindowcontainer/CMakeLists.txt`

**Purpose**
- Defines a Qt manual test binary `childwindowcontainer` for cursor behavior testing in window-container scenarios.

**Important configuration/symbols**
- `qt_internal_add_manual_test(childwindowcontainer ...)`
- `GUI` target type.
- `SOURCES`: `main.cpp`
- `LIBRARIES`: `Qt::Gui`, `Qt::Widgets`
- `INCLUDE_DIRECTORIES .` (local include path)

**Dependencies**
- Qt internal CMake test infrastructure.
- Qt GUI + Widgets modules.

**Integration role**
- Registers this test under QtBase manual tests (`tests/manual/...`), indicating exploratory/regression validation rather than automated CI assertion coverage.

**Risks / notes**
- Manual test: behavior is verified by human observation, so regressions can slip if not explicitly exercised.

---

## FILE: `sources/desktop/qtbase/tests/manual/qcursor/childwindowcontainer/childwindowcontainer.pro`

**Purpose**
- Legacy qmake project file for the same manual test app.

**Important configuration/symbols**
- `TEMPLATE = app`
- `TARGET = childwindowcontainer`
- `QT += widgets`
- `SOURCES += main.cpp`
- `INCLUDEPATH += .`

**Dependencies**
- qmake build path, Qt Widgets module.

**Integration role**
- Keeps the manual test buildable in qmake-based workflows alongside CMake-based builds.

**Risks / notes**
- Dual build metadata (CMake + qmake) can drift if one file is updated without the other.

---

## FILE: `sources/desktop/qtbase/tests/manual/qcursor/childwindowcontainer/main.cpp`

**Purpose**
- Manual visual/interactive test for cursor propagation and override rules between:
  1. `QWidget::createWindowContainer()` and embedded `QWindow` (`QRasterWindow`).
  2. Top-level `QWidget` with nested window container.

**Important symbols/behavior**
- `class CursorWindow : public QRasterWindow`
- `class CursorWidget : public QWidget`
- Both classes:
  - Store `m_cursor`, `m_color`
  - `paintEvent`: fills rect with color for easy visual identification.
  - `mousePressEvent`: toggles between explicit cursor (`m_cursor`) and fallback (`QCursor()` / unset).
  - Arrow cursor special-cased via `unsetCursor()` rather than setting Arrow directly.
- `main()` creates two scenarios:
  - Top-level container with child `CursorWindow`; container cursor set to `PointingHandCursor`.
  - Top-level `CursorWidget` with child window container + embedded `CursorWindow`.
- Notable platform detail:
  - `container->winId()` forces native container; comment says this is required so `setCursor` affects expected hierarchy (explicitly mentions macOS behavior).

**Dependencies**
- `QApplication`, `QWidget`, `QWindow`/`QRasterWindow`, `QCursor`, `QPainter`, `QMouseEvent`, Qt Widgets umbrella include.

**Integration role**
- Targeted manual regression probe for `qcursor` behavior around `QWindow`/`QWidget` boundary handling and cursor precedence rules.

**Risks**
- No automated assertions; relies on operator interpretation.
- Platform-specific behavior is acknowledged (macOS), so cross-platform consistency may vary.
- Uses raw `new` without explicit deletes; acceptable for short-lived manual test process but not production style.

**Study notes**
- Key concept: cursor precedence and fallback (`setCursor` vs `unsetCursor`) across container/child hierarchy.
- `winId()` forcing native window is a critical clue when debugging cursor issues in mixed `QWidget` + `QWindow` trees.

