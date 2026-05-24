# Research: sources/desktop/qtbase/tests/auto/gui/util/qundogroup/tst_qundogroup.cpp

Source group: `group-016316-8f53df576df8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/util/qundogroup/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qundogroup` in this test directory.
- **Important symbols/config:** Single pattern `tst_qundogroup`; no wildcards or platform variants.
- **Dependencies:** Depends on build artifact naming staying exactly `tst_qundogroup`.
- **Integration role:** Keeps local build outputs from polluting version control for this auto-test target.
- **Risks:** If generator/platform emits different names (suffixes, extensions, multi-config dirs), additional artifacts may remain unignored.
- **Study notes:** Minimal but intentional; aligns with Qt test target name from CMake.

## `sources/desktop/qtbase/tests/auto/gui/util/qundogroup/CMakeLists.txt`
- **Purpose:** Declares and wires the `tst_qundogroup` auto-test build target.
- **Important symbols/config:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test registration via `qt_internal_add_test(tst_qundogroup ...)`.
  - Sources: `tst_qundogroup.cpp`.
  - Link dependency: `Qt::Gui`.
- **Dependencies:** Qt internal test macros/tooling (`Qt6BuildInternals`, `qt_internal_add_test`), and Gui module for `QUndoGroup/QUndoStack/QAction`.
- **Integration role:** Connects this test into Qt’s unified test system while still supporting standalone execution.
- **Risks:** Uses Qt-internal CMake APIs; external consumers without Qt build internals cannot reuse directly.
- **Study notes:** Pattern is standard across Qt auto tests: conditional standalone bootstrap + single `qt_internal_add_test`.

## `sources/desktop/qtbase/tests/auto/gui/util/qundogroup/tst_qundogroup.cpp`
- **Purpose:** Validates `QUndoGroup` behavior: active stack management, stack add/remove lifecycle, signal propagation, action text updates, and i18n formatting for undo/redo texts.
- **Important symbols/config:**
  - Helper commands implementing undoable edits on `QString`:
    - `InsertCommand`, `RemoveCommand`, `AppendCommand` (`AppendCommand` defines `id()` and `mergeWith()` to test merge semantics).
  - Test class `tst_QUndoGroup` slots:
    - `setActive()`: active-stack transitions across grouped/ungrouped stacks.
    - `addRemoveStack()`: idempotent add/remove and stack list ordering.
    - `deleteStack()`: group state when owned stacks are deleted.
    - `checkSignals()`: exhaustive signal/action-state assertions via `QSignalSpy` and macro `CHECK_STATE`.
    - `addStackAndDie()`: verifies stack does not keep dangling group reference after group deletion.
    - `commandTextFormat()`: translation-aware undo/redo action text formatting.
  - Utilities:
    - `glue()` to join action prefix and command text.
    - `CHECK_STATE` macro centralizing assertions of group state + emitted signals.
  - Conditional compilation: `#if QT_CONFIG(process)` gates translation test that shells out to `lrelease`.
- **Dependencies:**
  - Qt test/runtime: `QTest`, `QSignalSpy`, `QAction`, `QUndoGroup`, `QUndoStack`, `QTranslator`, `QLibraryInfo`, optional `QProcess`.
  - External tool dependency at runtime for one test: `lrelease` in `QLibraryInfo::BinariesPath`.
  - Test data dependency: `testdata/qundogroup.ts` via `QFINDTESTDATA`.
- **Integration role:** Acts as regression coverage for Qt Gui undo framework contracts, especially cross-stack state reflection and signal correctness used by UI actions.
- **Risks:**
  - `commandTextFormat()` is environment-sensitive (missing/broken `lrelease` causes skip, reducing coverage).
  - String-literal expectations for translated/default action text are brittle to behavior/text policy changes.
  - Large assertion macro improves compactness but can hinder pinpoint debugging when failures occur.
- **Study notes:**
  - High-value area is `checkSignals()`: it codifies expected signal emission boundaries (when changes should and should not fire).
  - Lifecycle safety is explicitly tested (stack/group deletion order), useful for ownership/dangling-pointer audits.
  - Merge-capable `AppendCommand` exists, but this file’s core focus is `QUndoGroup` orchestration rather than deep merge behavior.

