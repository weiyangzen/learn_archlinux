# Research: sources/desktop/qtbase/tests/manual/widgets/kernel/layoutreplace/layoutreplace.pro

Source group: `group-017379-be136fc48a3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/widgets/kernel/layoutreplace/CMakeLists.txt`

**Purpose**
- Defines the `layoutreplace` manual test target in Qt’s CMake-based test build.

**Important symbols/configuration**
- `qt_internal_add_manual_test(layoutreplace ...)`
- `GUI` marks it as a GUI/manual executable.
- `SOURCES main.cpp`
- `LIBRARIES Qt::Gui Qt::Widgets`

**Dependencies**
- Qt Widgets stack (`Qt::Widgets`, `Qt::Gui`).
- Qt internal test build macros (`qt_internal_add_manual_test`).

**Integration role**
- Primary modern build entry for this manual test under Qt’s CMake flow.
- Compiles the interactive repro/validation app implemented in `main.cpp`.

**Risks**
- Relies on Qt internal CMake API; external consumers cannot assume this macro exists.

**Study notes**
- This file is the authoritative build path for current Qt CI/dev setups; compare with `.pro` only for legacy compatibility context.

---

### FILE: `sources/desktop/qtbase/tests/manual/widgets/kernel/layoutreplace/layoutreplace.pro`

**Purpose**
- Legacy qmake project file for the same manual test.

**Important symbols/configuration**
- `SOURCES = main.cpp`
- `QT += widgets`

**Dependencies**
- qmake toolchain.
- Qt Widgets module.

**Integration role**
- Backward/legacy build support parallel to CMake.
- Useful for historical setups or local developer workflows still using qmake.

**Risks**
- Potential drift versus CMake config if one side changes and the other is not updated.

**Study notes**
- Minimal config; confirms test has no extra resources, defines, or special linker setup beyond Widgets.

---

### FILE: `sources/desktop/qtbase/tests/manual/widgets/kernel/layoutreplace/main.cpp`

**Purpose**
- Manual interactive test app to exercise `QLayout::replaceWidget()` behavior across layout types (`QGridLayout`, `QFormLayout`, `QStackedLayout` inside `QBoxLayout`).

**Important symbols/configuration**
- `ReplaceButton : QPushButton`
- Slot `replace()`:
- Calls `parentWidget()->layout()->replaceWidget(this, new QLabel(...))`
- On success, calls `deleteLater()` on the old button.
- `StackButtonChange : QPushButton`
- Holds `QStackedLayout *sl`, cycles current widget via `setCurrentWidget(...)`.
- `main(...)`
- Creates three top-level windows (`wdg1`, `wdg2`, `wdg3`) with different layout compositions.
- `#include "main.moc"` required due to `Q_OBJECT` in same translation unit.

**Dependencies**
- Qt headers: `QApplication`, layout classes, `QPushButton`, `QLabel`.
- Qt meta-object compiler (MOC) because of signals/slots with `Q_OBJECT`.

**Integration role**
- Manual regression/probing utility for widget replacement semantics and visual correctness in different layout containers.
- Helps developers validate runtime behavior rather than automated assertions.

**Risks**
- `replaceWidget(...)` return value is only truth-tested; returned `QLayoutItem*` is not explicitly handled, which may hide ownership/lifetime details in a manual test context.
- Uses old SIGNAL/SLOT string syntax (less compile-time safety than function-pointer syntax).
- No null-check on `parentWidget()->layout()` before dereference (assumed valid in this setup).
- Manual test only; no deterministic pass/fail automation.

**Study notes**
- The test intentionally mixes direct layout replacements and stacked-page switching to surface edge cases around visibility/current-page behavior.
- Static counters (`v`, `n`) make replacements visually traceable during repeated clicks.

