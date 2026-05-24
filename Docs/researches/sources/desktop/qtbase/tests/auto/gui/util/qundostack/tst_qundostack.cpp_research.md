# Research: sources/desktop/qtbase/tests/auto/gui/util/qundostack/tst_qundostack.cpp

Source group: `group-016318-b4e512b698bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/qundostack/.gitignore`
- **Purpose:** Ignores the generated test binary `tst_qundostack` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qundostack`.
- **Dependencies:** Depends on local build output naming conventions (CMake target name matches ignored artifact).
- **Integration role:** Keeps repo clean when building/running this unit test out-of-source or in-tree.
- **Risks:** If build artifact names change (suffixes, platform variants), ignore coverage may be incomplete.
- **Study notes:** Confirms this folder is expected to produce a standalone executable test target.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/qundostack/CMakeLists.txt`
- **Purpose:** Declares and wires the `tst_qundostack` Qt auto-test target.
- **Important symbols/configuration:**
  - Conditional standalone bootstrap: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Requires `Qt6BuildInternals` with `STANDALONE_TEST` component in standalone mode.
  - `qt_internal_add_test(tst_qundostack ...)` with source `tst_qundostack.cpp`.
  - Links `Qt::Gui`.
- **Dependencies:** Qt test infrastructure macros, Qt Gui module, CMake >= 3.16 when standalone.
- **Integration role:** Registers this test in QtBase’s internal test suite and enables standalone execution.
- **Risks:** Internal macro usage (`qt_internal_add_test`) ties this test to Qt’s build internals; portability outside Qt build ecosystem is limited.
- **Study notes:** Minimal build file; most behavior is driven by Qt’s shared test CMake machinery.

## FILE: `sources/desktop/qtbase/tests/auto/gui/util/qundostack/tst_qundostack.cpp`
- **Purpose:** Comprehensive behavioral regression test for `QUndoStack`, covering state transitions, signals, command lifecycle, command compression, obsolete commands, undo limits, macro behavior, and user-visible action text formatting.
- **Important symbols/configuration:**
  - Test command fixtures:
    - `InsertCommand`, `RemoveCommand`: deterministic string edits.
    - `AppendCommand`: supports `id()`/`mergeWith()` compression; tracks destructor calls via static `delete_cnt`.
    - `IdleCommand`: tests split text format (`"item\naction"`).
    - `MoveMouseCommand`: mergeable movement command with `setObsolete(true)` logic.
    - `SingleRedoCommand`: becomes obsolete after second redo.
  - Helpers:
    - `glue(...)` and `checkState(...)` centralize assertions on stack state and emitted signals.
  - Test slots in `tst_QUndoStack`:
    - `undoRedo`, `setIndex`, `setClean`, `clear`, `childCommand`, `macroBeginEnd`, `compression`, `obsolete`, `undoLimit`, `commandTextFormat`, `separateUndoText`.
  - Conditional block:
    - `#if QT_CONFIG(process)` gates `commandTextFormat()` translation toolchain test.
- **Dependencies:**
  - QtTest (`QTest`, `QSignalSpy`, `QCOMPARE`, `QVERIFY`, `QSKIP`), QtGui (`QUndoStack`, `QUndoCommand`, `QAction`).
  - Optional runtime dependency on `QProcess` and Qt `lrelease` binary for translation-format test.
  - `QTranslator`, `QLibraryInfo`, `QFINDTESTDATA` for i18n data loading.
- **Integration role:** Acts as a high-value contract test for undo/redo semantics and UI-facing text behavior used by higher-level widgets/actions in Qt applications.
- **Risks:**
  - `commandTextFormat()` depends on external tooling (`lrelease`) and filesystem side effects (`qundostack.qm`), which can fail/skips in constrained CI environments.
  - Assertions are tightly coupled to exact signal emission counts/order; valid internal refactors could break tests even if user behavior remains acceptable.
  - Heavy scenario scripting increases maintenance cost and cognitive load.
- **Study notes:**
  - `checkState(...)` is the core oracle; reading it first clarifies all test expectations.
  - Clean-state semantics (`setClean`, `resetClean`, `cleanIndex`) are tested across undo/redo, deletion of redo branch, and obsolete command removal.
  - Compression behavior intentionally guards clean-boundary integrity (don’t merge across clean state when it would hide restorable checkpoints).


