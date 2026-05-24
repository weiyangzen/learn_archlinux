# Research: sources/desktop/qtbase/tests/manual/textrendering/textrendering.pro

Source group: `group-017326-2877937788c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/CMakeLists.txt`

**Purpose**
- Defines the CMake entry point for the manual `textrendering` test suite in `qtbase`.
- Aggregates three manual test subprojects.

**Important symbols/configuration**
- `add_subdirectory(glyphshaping)`
- `add_subdirectory(textperformance)`
- `add_subdirectory(nativetext)`
- SPDX header: `BSD-3-Clause` and Qt copyright metadata.

**Dependencies**
- Requires each listed subdirectory to exist and provide its own CMake build definitions.
- Depends on the Qt/CMake test layout conventions used by `qtbase/tests/manual`.

**Integration role**
- Acts as the CMake-side orchestrator for manual text rendering tests.
- Keeps this test group discoverable/buildable in CMake-based Qt builds.

**Risks**
- Drift risk if subdirectory names differ from filesystem or from qmake config.
- Missing/invalid child `CMakeLists.txt` in any subdir breaks configuration.

**Study notes**
- Compare one child directory to see what binaries/manual test targets are actually produced.
- Check whether this set matches other build systems (qmake, possibly CI scripts).

---

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/textrendering.pro`

**Purpose**
- qmake equivalent of the same manual `textrendering` test aggregator.
- Declares a `subdirs` template project for grouped manual test builds.

**Important symbols/configuration**
- `TEMPLATE=subdirs`
- `SUBDIRS = glyphshaping \ textperformance \ nativetext`

**Dependencies**
- Requires qmake and the same three child projects/directories.
- Depends on each subproject having compatible qmake project files.

**Integration role**
- Maintains legacy/parallel build-system support (qmake) for this manual test set.
- Mirrors the CMake grouping so both build paths include identical manual tests.

**Risks**
- Dual-build-system maintenance risk: CMake and qmake lists can diverge.
- Ordering/contents mismatches can cause inconsistent developer test coverage.

**Study notes**
- Confirm parity with `CMakeLists.txt` is exact (currently appears exact).
- If migrating away from qmake, this file becomes a cleanup/deprecation touchpoint.

