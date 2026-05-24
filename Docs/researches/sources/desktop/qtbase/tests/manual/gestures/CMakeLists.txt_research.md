# Research: sources/desktop/qtbase/tests/manual/gestures/CMakeLists.txt

Source group: `group-017187-3afb0502dfe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/gestures/CMakeLists.txt`

- **Purpose**: CMake entry point for the `tests/manual/gestures` test set in QtBase; delegates build configuration to child test directories.
- **Important symbols/configuration**:
  - `add_subdirectory(graphicsview)`
  - `add_subdirectory(scrollarea)`
  These are the only active build declarations in this file.
- **Dependencies**: Requires both subdirectories to exist and contain valid CMake build logic.
- **Integration role**: Hooks manual gesture tests into CMake-based Qt builds by composing subprojects rather than defining targets directly here.
- **Risks**:
  - Drift risk if this file and qmake metadata (`gestures.pro`) stop listing the same subdirs.
  - Missing/renamed child directories will break configuration.
- **Study notes**:
  - This file is intentionally minimal; behavioral details are in each subdirectory’s own CMake files.
  - Indicates this manual test area supports CMake build flow.

## `sources/desktop/qtbase/tests/manual/gestures/gestures.pro`

- **Purpose**: qmake project aggregator for the same manual gesture test set.
- **Important symbols/configuration**:
  - `TEMPLATE=subdirs` marks it as a container project.
  - `SUBDIRS = graphicsview \ scrollarea` defines included child projects.
- **Dependencies**: Expects `graphicsview` and `scrollarea` subprojects to provide qmake project files.
- **Integration role**: Legacy/parallel build-system entry for manual gesture tests when using qmake instead of CMake.
- **Risks**:
  - Potential CMake/qmake divergence if one list changes without the other.
  - Build omission risk if a new gesture manual test is added but not appended to `SUBDIRS`.
- **Study notes**:
  - Mirrors the CMake structure exactly in this snapshot, suggesting intentional dual-build-system maintenance.


