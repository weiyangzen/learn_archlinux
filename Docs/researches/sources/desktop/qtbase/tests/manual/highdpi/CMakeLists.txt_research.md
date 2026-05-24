# Research: sources/desktop/qtbase/tests/manual/highdpi/CMakeLists.txt

Source group: `group-017191-7992369599d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/CMakeLists.txt`

### Purpose
Defines the CMake-side aggregation point for Qt manual High-DPI test apps by including child test directories.

### Important symbols / configuration
- `add_subdirectory(dprgadget)`
- `add_subdirectory(kitchensink)`
- `add_subdirectory(pixelgadget)`
- `add_subdirectory(screengadget)`

These are the only build directives here; this file is purely structural.

### Dependencies
- Requires each listed subdirectory to exist and contain valid CMake build definitions.
- Depends on the parent Qt test build context (this file does not define targets itself).

### Integration role
- Acts as the CMake entry for the `tests/manual/highdpi` suite.
- Ensures all four manual high-DPI tools are included in a build when this directory is traversed.

### Risks
- Directory list drift: if one subproject is renamed/removed without updating this file, configuration fails.
- Build-system parity risk if qmake and CMake lists diverge (see companion `.pro` file).

### Study notes
- Compare subdirectory names one-to-one with `highdpi.pro`; currently they match exactly.
- For feature tracing, inspect each child directory’s own `CMakeLists.txt` for actual targets and Qt modules used.

---

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/highdpi.pro`

### Purpose
Defines the qmake-side aggregation for the same manual High-DPI test apps.

### Important symbols / configuration
- `TEMPLATE = subdirs`: marks this project as a subdirs container.
- `SUBDIRS = dprgadget kitchensink pixelgadget screengadget`: enumerates child projects.

### Dependencies
- Requires qmake project files in each listed subdirectory.
- Relies on Qt’s qmake toolchain; contains no direct compile/link settings.

### Integration role
- Legacy/parallel build-system entrypoint for the manual high-DPI test bundle.
- Mirrors CMake grouping to keep both build systems capable of building the same manual tests.

### Risks
- Dual-maintenance risk: this list must stay synchronized with `CMakeLists.txt`.
- If qmake support is de-emphasized over time, this file may become stale unless actively maintained.

### Study notes
- Confirms the high-DPI manual test set is intentionally shared across both build systems.
- Useful as a quick inventory of manual high-DPI apps before deeper per-app source review.

