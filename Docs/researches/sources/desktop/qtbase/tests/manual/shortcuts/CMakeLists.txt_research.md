# Research: sources/desktop/qtbase/tests/manual/shortcuts/CMakeLists.txt

Source group: `group-017322-3dc179f17b7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/shortcuts/CMakeLists.txt`

**Purpose**
- Declares the manual Qt test app `shortcuts` in the CMake build path.

**Important symbols / configuration**
- `qt_internal_add_manual_test(shortcuts ...)`: marks this as a *manual* (non-automated) test target.
- `GUI`: indicates GUI test behavior/build treatment.
- `SOURCES main.cpp`: single translation unit.
- `LIBRARIES Qt::Gui Qt::Widgets`: explicit module link requirements.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_manual_test`).
- Qt GUI/Widgets modules.

**Integration role**
- Integrates this test into QtBase manual test suite when building with CMake.
- Parallel to the qmake `.pro` file, supporting dual build systems during transition/compatibility.

**Risks**
- Uses Qt-internal CMake macro, so external consumers cannot reuse this file directly without Qt’s internal build infrastructure.
- If Widgets linkage changes, test may compile but fail at runtime UI setup.

**Study notes**
- Good minimal example of Qt manual-test target declaration.
- Compare with other `tests/manual/*/CMakeLists.txt` to understand shared conventions.

---

### FILE: `sources/desktop/qtbase/tests/manual/shortcuts/main.cpp`

**Purpose**
- Interactive harness to manually verify `QKeySequence`/shortcut behavior across keyboard layouts, modifiers, and non-Latin characters.

**Important symbols / configuration**
- `class ShortcutTester : QWidget`: main test window.
- `setupLayout()`: constructs UI and populates many shortcut buttons.
- `addShortcutToGrid(const QKeySequence&, ...)`: creates `QPushButton`, assigns `setShortcut(k)`, displays sequence text.
- Window title includes `QT_VERSION_STR` + `qApp->platformName()` for environment traceability.
- Test data includes:
  - Modifier combinations (`Ctrl/Alt/Shift/Meta`).
  - Ambiguous symbol keys (`%`, `+`, `=`, `Backtab`, `F3` combos).
  - Unicode keys (`€`, `Ψ`, `ø`, `ж`).
  - `QKeySequence::StandardKey` (`Open`) mapping check.

**Dependencies**
- Qt Widgets stack: `QApplication`, `QWidget`, layouts, labels, buttons.
- Keyboard abstractions: `QKeyCombination`, `QKeySequence`, `Qt::Key`, modifiers.
- Runtime platform data via `QGuiApplication::platformName()` through `qApp`.

**Integration role**
- Manual diagnostic utility for platform/input maintainers to reproduce layout-specific shortcut issues.
- Complements automated tests by covering locale/layout and keyboard-level behavior that is hard to assert headlessly.

**Risks**
- Manual-only: no assertions, no CI signal.
- Behavior can vary by OS/windowing backend/input method; results are observational.
- Unicode/symbol shortcut handling may depend on compose/dead-key/IME specifics.
- A global declaration `void addShortcutToGrid(int key, int &row, int col);` appears unused/unimplemented in this file; likely stale and potentially confusing for maintainers.

**Study notes**
- Focus on how `QKeySequence` stringification vs actual trigger behavior diverges under non-US layouts.
- Verify `Key_Return` vs `Key_Enter`, and symbol keys generated via shifted levels.
- Useful companion reading: platform shortcut defaults (`qplatformtheme.cpp`, referenced in comment).

---

### FILE: `sources/desktop/qtbase/tests/manual/shortcuts/shortcuts.pro`

**Purpose**
- qmake project definition for the same `shortcuts` manual app.

**Important symbols / configuration**
- `QT += core gui widgets`
- `TARGET = shortcuts`
- `TEMPLATE = app`
- `SOURCES += main.cpp`

**Dependencies**
- qmake toolchain and Qt Core/Gui/Widgets modules.

**Integration role**
- Legacy/alternative build entrypoint alongside CMake.
- Keeps manual test buildable in environments still using qmake workflows.

**Risks**
- Potential drift with CMake config if one file is updated without the other.
- qmake de-emphasis in newer Qt workflows may reduce coverage of this path.

**Study notes**
- Check parity between `.pro` and `CMakeLists.txt` when editing dependencies/sources.
- Useful artifact for understanding Qt’s transitional dual-build maintenance pattern.

