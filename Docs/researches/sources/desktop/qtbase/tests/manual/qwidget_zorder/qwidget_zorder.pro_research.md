# Research: sources/desktop/qtbase/tests/manual/qwidget_zorder/qwidget_zorder.pro

Source group: `group-017270-c1c6c9cf8498`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qwidget_zorder/CMakeLists.txt`

- **Purpose**: Defines a Qt **manual test** target named `qwidget_zorder` in the CMake build, for interactive validation of widget stacking/Z-order behavior.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(qwidget_zorder ...)`
  - `GUI` flag (GUI/manual test classification)
  - `SOURCES main.cpp`
  - `LIBRARIES Qt::Gui Qt::Widgets`
- **Dependencies**: Qt build internals (`qt_internal_add_manual_test`) plus `Qt::Gui` and `Qt::Widgets`.
- **Integration role**: Modern CMake-side registration of this manual test under `qtbase/tests/manual`, parallel to legacy `.pro` support.
- **Risks/notes**:
  - Uses internal Qt CMake API (`qt_internal_*`), so not intended as a public downstream pattern.
  - Manual test implies behavior is human-verified, not automatically asserted in CI.
- **Study notes**:
  - Compare with neighboring manual test CMake files to understand standard Qt internal test target conventions.

---

### `sources/desktop/qtbase/tests/manual/qwidget_zorder/main.cpp`

- **Purpose**: Interactive harness to observe and manipulate Z-order of overlapping child widgets (`QPushButton`, `QPlainTextEdit`, `QCalendarWidget`) in a shared parent.
- **Important symbols/config**:
  - `class Widget : public QWidget` with `Q_OBJECT`
  - Child widgets on `stackWidget` with overlapping geometry via `move()`/`resize()`
  - Runtime controls wired with old-style `connect(... SIGNAL(clicked()) ... SLOT(...))`
  - Core Z-order operations: `lower()`, `raise()`, and `stackUnder()`
  - Custom slot: `stackCalendarUnderTextEdit()`
  - `#include "main.moc"` required due to in-file `Q_OBJECT`
- **Dependencies**:
  - Qt Widgets stack: `QApplication`, `QPushButton`, `QPlainTextEdit`, `QCalendarWidget`, layouts.
  - Text wrapping behavior set via `QTextOption::NoWrap`.
- **Integration role**:
  - Manual regression/diagnostic tool for QWidget stacking semantics and potential platform/backend quirks.
  - Likely used by developers to visually verify expected ordering after stack operations.
- **Risks/notes**:
  - No automated assertions; correctness depends on human observation.
  - Old SIGNAL/SLOT string syntax is runtime-checked (less compile-time safety than function-pointer syntax).
  - Behavior may appear platform-dependent if window-system/compositor details differ.
- **Study notes**:
  - Useful minimal repro pattern for Z-order bugs: overlapping siblings + explicit controls for `raise/lower/stackUnder`.
  - Good reference for how stacking changes interact with mixed widget types (button/text edit/calendar).

---

### `sources/desktop/qtbase/tests/manual/qwidget_zorder/qwidget_zorder.pro`

- **Purpose**: qmake project definition for the same manual test.
- **Important symbols/config**:
  - `QT += widgets`
  - `SOURCES += main.cpp`
- **Dependencies**: qmake toolchain and Qt Widgets module.
- **Integration role**:
  - Legacy/alternate build-system entrypoint alongside CMake, consistent with mixed build support in Qt test trees.
- **Risks/notes**:
  - Minimal config; assumes defaults for target naming and build flags.
  - Potential drift risk if CMake and `.pro` definitions are not kept aligned.
- **Study notes**:
  - Confirms this test has intentionally simple build requirements (single source, widgets-only module dependency).

