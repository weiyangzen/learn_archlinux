# Research: sources/desktop/qtbase/tests/manual/qcursor/CMakeLists.txt

Source group: `group-017222-c5a631293131`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/qcursor/CMakeLists.txt`

**Purpose**
- Top-level CMake aggregator for manual `qcursor` test apps.
- Delegates build configuration to five child test directories.

**Important symbols/configuration**
- `add_subdirectory(allcursors)`
- `add_subdirectory(childwindow)`
- `add_subdirectory(childwindowcontainer)`
- `add_subdirectory(grab_override)`
- `add_subdirectory(qcursorhighdpi)`

**Dependencies**
- CMake-based Qt test build flow.
- Each listed subdirectory must contain valid CMake project files.

**Integration role**
- Entry point when building manual cursor tests via CMake in `qtbase/tests/manual/qcursor`.
- Encodes the authoritative CMake test set for this folder.

**Risks**
- If a subdirectory is renamed/removed without updating this list, configure/build breaks.
- Drift risk versus `qcursor.pro` if one list changes and the other does not.

**Study notes**
- This file is purely orchestration; behavior details live in subfolders.
- Compare subdir parity with qmake file during migration/maintenance.

---

## `sources/desktop/qtbase/tests/manual/qcursor/qcursor.pro`

**Purpose**
- Legacy qmake aggregator project for the same manual `qcursor` test suite.

**Important symbols/configuration**
- `TEMPLATE = subdirs` marks this as a subproject container.
- `SUBDIRS = allcursors childwindow childwindowcontainer grab_override qcursorhighdpi`

**Dependencies**
- qmake toolchain.
- Matching `.pro` (or compatible) projects in each listed child directory.

**Integration role**
- qmake equivalent of the CMake top-level file; keeps manual cursor tests buildable in qmake workflows.

**Risks**
- Dual-build-system maintenance burden (qmake + CMake).
- Any mismatch with CMake subdir set can cause inconsistent test availability across build systems.

**Study notes**
- Subdir list currently matches CMake list exactly, indicating intended parity.
- Useful checkpoint file when auditing Qt’s gradual qmake-to-CMake transition in tests.

