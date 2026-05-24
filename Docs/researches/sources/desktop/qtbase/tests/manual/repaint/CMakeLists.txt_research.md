# Research: sources/desktop/qtbase/tests/manual/repaint/CMakeLists.txt

Source group: `group-017271-22bab2010f5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/repaint/CMakeLists.txt`

### Purpose
Defines the CMake-side test composition for manual repaint-related test apps in `qtbase/tests/manual/repaint`.

### Important symbols/configuration
- `add_subdirectory(mainwindow)`
- `add_subdirectory(splitter)`
- `add_subdirectory(tableview)`
- `add_subdirectory(widget)`

These statements make each listed subfolder part of the build graph.

### Dependencies
- Requires each listed subdirectory to contain valid CMake project metadata (`CMakeLists.txt` etc.).
- Depends on Qt’s CMake test/manual build infrastructure at higher directory levels.

### Integration role
Acts as the CMake entrypoint for this manual test suite area, selecting which repaint demos/tests are built when using CMake.

### Risks / notable gaps
- Coverage mismatch versus `repaint.pro`: `scrollarea` and `task141091` are not included here.
- If both build systems are expected to be feature-parallel, this may cause inconsistent manual test availability across CMake vs qmake builds.

### Study notes
- Verify whether omissions are intentional (deprecated/unsupported in CMake) or migration debt.
- Check each missing subdir for existing CMake support before assuming bug.

---

## `sources/desktop/qtbase/tests/manual/repaint/repaint.pro`

### Purpose
Defines the qmake-side subdirs project for manual repaint tests.

### Important symbols/configuration
- `TEMPLATE=subdirs`: declares a multi-subproject aggregator.
- `SUBDIRS = mainwindow \ scrollarea \ splitter \ tableview \ task141091 \ widget`: explicit qmake build inclusion list.

### Dependencies
- Requires each listed directory to contain a qmake project file (`*.pro`) and be buildable in this context.
- Relies on qmake tooling (legacy build path relative to CMake in Qt 6 era).

### Integration role
Serves as the qmake aggregator for manual repaint test programs, controlling which components are built under qmake workflows.

### Risks / notable gaps
- Diverges from CMake file by including `scrollarea` and `task141091`.
- Potential maintenance drift: developers may only validate one build system and miss regressions in the other.

### Study notes
- Cross-check historical reason for `task141091` inclusion (likely regression-case test).
- If repository policy is CMake-first, assess whether qmake-only entries should be migrated or retired.

