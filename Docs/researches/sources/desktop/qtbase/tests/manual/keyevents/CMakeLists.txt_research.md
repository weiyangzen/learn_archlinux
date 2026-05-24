# Research: sources/desktop/qtbase/tests/manual/keyevents/CMakeLists.txt

Source group: `group-017210-a9056cfeefe2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/keyevents/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test app target named `keyevents` for CMake-based builds.

**Important symbols/configuration**
- `qt_internal_add_manual_test(keyevents ...)`
- Enables `GUI`.
- Sources: `main.cpp`.
- Links: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.

**Dependencies**
- Public GUI/widgets APIs plus private GUI internals (`Qt::GuiPrivate`), matching use of private headers in code.

**Integration role**
- Build-system entry for Qt’s manual testing suite (`tests/manual`), not an automated unit test.

**Risks**
- Private module link (`Qt::GuiPrivate`) is intentionally non-stable and can break across Qt internal refactors.

**Study notes**
- Confirms this test is expected to run interactively and depends on internal shortcut/key mapping machinery.

---

## FILE: `sources/desktop/qtbase/tests/manual/keyevents/keyevents.pro`

**Purpose**
- qmake equivalent project file for the same manual test app.

**Important symbols/configuration**
- `QT += core gui widgets gui-private`
- `TARGET = keyevents`, `TEMPLATE = app`
- `SOURCES += main.cpp`

**Dependencies**
- Mirrors CMake dependency set, including private GUI module (`gui-private`).

**Integration role**
- Provides legacy/parallel build support where qmake is used in Qt development workflows.

**Risks**
- Dual build definitions (CMake + qmake) can drift if one is updated without the other.

**Study notes**
- Confirms intentional compatibility with both build systems in this test area.

---

## FILE: `sources/desktop/qtbase/tests/manual/keyevents/main.cpp`

**Purpose**
- Interactive diagnostic app that logs keyboard events and compares them against key-sequence matching paths (direct equality, `QShortcut`, possible key combinations, layout/input method context).

**Important symbols/configuration**
- `keySequences[]`: hardcoded probes (`Ctrl+C`, `Ctrl++`).
- `KeyEventModel : QAbstractTableModel`:
  - Column schema includes native scancode/virtual key, modifiers, text, portable/native sequence text, possible keys, and match-result columns.
  - `Event` stores cloned `QKeyEvent`, locale/language, layout direction, computed `QKeySequence`, possible combinations, and match flags.
  - `eventFilter(...)` captures `KeyPress/KeyRelease`, appends rows, computes:
    - `keySequenceEquals[i]` (exact `QKeySequence` equality),
    - `shortcutMatches[i]` via temporary `QShortcut` + `QGuiApplicationPrivate::shortcutMap.tryShortcut(...)`.
  - Handles `ShortcutOverride`: accepts/consumes all except Quit sequence.
- `KeyEventWindow : QMainWindow`:
  - Table view as central log UI.
  - Menu: Save CSV, Clear, Enabled toggle.
  - macOS-only option: `Qt::AA_MacDontSwapCtrlAndMeta`.
  - Toolbar: `QKeySequenceEdit` (single-stroke custom sequence) + free-form `QLineEdit`.
  - `save()` exports table to semicolon-separated CSV-like output.
  - `keyPressEvent` quits on `QKeySequence::Quit`.
- `main()` launches maximized window.

**Dependencies**
- Qt Widgets (`QMainWindow`, `QTableView`, menus, dialogs).
- Qt GUI/input (`QKeyEvent`, `QInputMethod`, `QKeySequence`, `QShortcut`).
- Private headers:
  - `<private/qkeymapper_p.h>`
  - `<private/qguiapplication_p.h>`
- STL: `vector`, `memory`, `type_traits`.

**Integration role**
- Manual regression/investigation tool for platform/input-method-specific key behavior and shortcut resolution differences; useful when debugging keyboard handling in Qt internals.

**Risks**
- Private API usage (`QKeyMapper`, `QGuiApplicationPrivate::shortcutMap`) is unstable by design.
- `ShortcutOverride` consumption can alter normal event flow during testing (intentional but invasive).
- CSV export does not escape delimiters/newlines/quotes; output is “CSV-like” and may be ambiguous for some values.
- Event growth is unbounded until cleared (memory can grow in long sessions).
- Behavior depends on platform, keyboard layout, IME state, and focus target; results are environment-sensitive.

**Study notes**
- Key insight is side-by-side visibility of multiple interpretation layers:
  - raw/native event fields,
  - Qt key sequence normalization (`PortableText`/`NativeText`),
  - possible key combinations from key mapper,
  - direct sequence equality vs shortcut-map matching.
- The custom sequence column lets you probe one dynamic shortcut without recompiling.

