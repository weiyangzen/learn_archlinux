# Research: sources/desktop/qtbase/tests/manual/widgets/qgraphicsview/qgraphicsview.pro

Source group: `group-017381-8f90b5123ebd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/widgets/qgraphicsview/CMakeLists.txt`

**Purpose**
- Defines the CMake entry point for this manual test area under `qgraphicsview`.
- Delegates all actual content to a single child directory: `rubberband`.

**Important Symbols / Configuration**
- `add_subdirectory(rubberband)`: includes and builds the `rubberband` manual test target(s) from that subfolder.
- SPDX/license header indicates BSD-3-Clause licensing metadata.

**Dependencies**
- Requires a valid `rubberband/` subdirectory with its own CMake configuration.
- Depends on the surrounding Qt test build infrastructure (CMake-based path).

**Integration Role**
- Acts as a minimal aggregator node in the manual test tree for widgets/qgraphicsview.
- Keeps this level intentionally thin; feature-specific build logic lives in the child directory.

**Risks**
- If `rubberband` directory or its CMake files are missing/broken, configure/build fails at this level.
- Divergence risk with qmake config if one side is updated and the other is not.

**Study Notes**
- This file is a migration-style compatibility layer: one-line delegation, no local targets.
- For behavior/build details, inspect `rubberband/CMakeLists.txt` next.

---

## `sources/desktop/qtbase/tests/manual/widgets/qgraphicsview/qgraphicsview.pro`

**Purpose**
- qmake project file for the same manual test scope.
- Declares this as a subdirs project and forwards to `rubberband`.

**Important Symbols / Configuration**
- `TEMPLATE = subdirs`: project is a container of child projects.
- `SUBDIRS = rubberband`: only child project included.

**Dependencies**
- Requires qmake-compatible project files under `rubberband/`.
- Depends on Qt’s legacy qmake build path (parallel to CMake setup).

**Integration Role**
- Legacy/parallel build-system entry point mirroring the CMake file’s structure.
- Ensures manual test can be discovered/built in qmake-based workflows.

**Risks**
- Build-system drift: child list must stay synchronized with `CMakeLists.txt`.
- Empty/incorrect child path causes qmake project generation/build issues.

**Study Notes**
- Direct one-to-one parity with the CMake top-level intent.
- Useful as a signal that this test area still supports both build systems.

