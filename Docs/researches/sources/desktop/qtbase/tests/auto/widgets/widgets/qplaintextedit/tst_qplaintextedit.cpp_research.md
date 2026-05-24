# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qplaintextedit/tst_qplaintextedit.cpp

Source group: `group-016821-9fa494bd30bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qplaintextedit/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qplaintextedit`.
- **Integration role**: Keeps generated test binary out of version control for this autotest directory.
- **Risk/notes**: Minimal; if target name changes, ignore rule may need update.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qplaintextedit/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qplaintextedit` Qt autotest target.
- **Important config/symbols**:
- `qt_internal_add_test(tst_qplaintextedit ...)` with source `tst_qplaintextedit.cpp`.
- Links both public and private modules: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- `INCLUDE_DIRECTORIES ..` to access nearby shared test headers.
- Standalone bootstrap path (`find_package(Qt6BuildInternals ... STANDALONE_TEST)`) when not building inside full Qt.
- macOS-specific extension adds `${FWAppKit}`.
- **Dependencies**: Qt test build internals + widget/gui private APIs.
- **Integration role**: Registers this file as part of QtBase widget regression/behavior test suite.
- **Risk/notes**: Private module linkage means tighter coupling to Qt internals and potential breakage across refactors.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qplaintextedit/tst_qplaintextedit.cpp`
- **Purpose**: Comprehensive behavior/regression test suite for `QPlainTextEdit` (editing, cursoring, selection, wrapping, clipboard, IME, scrolling, undo/redo, visibility, context menu, placeholder, etc.).
- **Important symbols/configuration**:
- Main test class: `tst_QPlainTextEdit` with `init()/cleanup()` creating/deleting `QPlainTextEdit *ed`.
- Data-driven tests via `_data()` methods (`charWithAltOrCtrlModifier_data`, `copyAvailable_data`, `placeholderVisibility_data`, etc.).
- Helper types/classes:
- `keyPairType` / `pairListType` for scripted keystroke sequences.
- `CursorPositionChangedRecorder`, `UndoRedoRecorder` for signal behavior validation.
- `MyTextEdit` to verify virtual MIME hooks (`createMimeDataFromSelection`, `canInsertFromMimeData`, `insertFromMimeData`).
- `TestEdit` (resize event mutation), `ContentsChangedFunctor` (regression crash path), `SetupCommand` enum.
- Heavy conditional compilation for platform/features:
- `#ifndef QT_NO_CLIPBOARD`, `#ifndef QT_NO_CURSOR`, `QT_CONFIG(regularexpression)`, `QT_CONFIG(scrollbar)`, context-menu guards.
- Known expected failure preserved: `QEXPECT_FAIL` in `copyAvailable()` case 7.
- Uses private Qt internals: `<private/qwidgettextcontrol_p.h>`, `<private/qplaintextedit_p.h>`, `qt_widget_private(...)`.
- **Dependencies**:
- Qt Test infrastructure (`QTest`, `QSignalSpy`, `QTEST_MAIN`).
- Widgets/gui/text stack (`QPlainTextEdit`, `QTextDocument`, `QTextCursor`, `QScrollBar`, IME query APIs).
- Shared test utility `platformclipboard.h` for environment-dependent clipboard gating.
- **Integration role**: Acts as regression safety net for `QPlainTextEdit` API contracts and historical QTBUG/task fixes, including platform-specific behavior and private-state invariants.
- **Risks**:
- Platform/headless fragility: clipboard availability, window activation/exposure waits, key mapping differences (notably macOS branches/skips).
- Private-header usage increases maintenance burden when internals change.
- Some tests depend on event timing/lazy layout (`processEvents`, `QTRY_COMPARE`, visibility prerequisites), which can be flaky in CI environments.
- **Study notes**:
- Read by behavior clusters: text mutation/undo-redo, cursor+selection signals, wrapping/layout/scrollbars, clipboard/mime, IME/input, visibility/context menu.
- Pay attention to tests referencing historical bugs (`QTBUG-*`, “Task #...”, “Supporter issue ...”): these encode non-obvious invariants worth preserving during refactors.


