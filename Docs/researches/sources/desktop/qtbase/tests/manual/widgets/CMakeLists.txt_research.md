# Research: sources/desktop/qtbase/tests/manual/widgets/CMakeLists.txt

Source group: `group-017368-62552cfcf923`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/widgets/CMakeLists.txt`
- **Purpose**: Top-level CMake aggregator for manual widget tests in `qtbase`; it includes child test suites by directory.
- **Important symbols/configuration**:
  - `add_subdirectory(itemviews)`
  - `add_subdirectory(qgraphicsview)`
  - `add_subdirectory(kernel)`
  - `add_subdirectory(widgets)`
  - `add_subdirectory(styles)`
- **Dependencies**:
  - CMake-based Qt build flow.
  - Each listed subdirectory must exist and contain a valid `CMakeLists.txt`.
- **Integration role**:
  - Defines the manual test composition for the Widgets area when building with CMake.
  - Mirrors legacy qmake structure (see sibling `widgets.pro`) to keep test coverage parity across build systems.
- **Risks**:
  - Subdir list drift vs `widgets.pro` can cause build-system inconsistency.
  - Renamed/removed directories will break configuration at `add_subdirectory`.
- **Study notes**:
  - Treat this as a routing file, not logic-heavy.
  - Verify parity with qmake and inspect each child directory for actual test binaries and runtime/manual instructions.

## `sources/desktop/qtbase/tests/manual/widgets/widgets.pro`
- **Purpose**: Legacy qmake project file that groups manual widget test subprojects.
- **Important symbols/configuration**:
  - `TEMPLATE = subdirs` (declares a subproject aggregator)
  - `SUBDIRS = itemviews qgraphicsview kernel widgets styles`
- **Dependencies**:
  - qmake toolchain support in the repository/tooling.
  - Matching child `.pro` projects in listed directories.
- **Integration role**:
  - qmake counterpart to the CMake aggregator; preserves manual test organization for non-CMake build paths.
- **Risks**:
  - If CMake and qmake lists diverge, one build path may silently miss manual tests.
  - Subdir ordering differences (if introduced later) can affect dependency-sensitive subprojects.
- **Study notes**:
  - Key maintenance point is synchronization with `CMakeLists.txt`.
  - In modern Qt setups, this file is often compatibility-oriented; confirm whether qmake paths are still actively exercised in this repo.

