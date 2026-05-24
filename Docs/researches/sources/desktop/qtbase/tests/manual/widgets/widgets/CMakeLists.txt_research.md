# Research: sources/desktop/qtbase/tests/manual/widgets/widgets/CMakeLists.txt

Source group: `group-017384-d88f66ba60cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/CMakeLists.txt`

**Purpose**
- CMake entrypoint for a manual-test aggregate under `tests/manual/widgets/widgets`.
- Registers child manual test projects to be built/discovered as part of this subtree.

**Important symbols/configuration**
- `add_subdirectory(...)` for:
  - `bigmenucreator`
  - `defaultUpMenuBar`
  - `multiscreen-menus`
  - `qtoolbutton/menuOnMultiScreens`
  - `qtabbar`
- SPDX/license header indicates BSD-3-Clause licensing metadata.

**Dependencies**
- Depends on each listed subdirectory containing a valid CMake project (`CMakeLists.txt` etc.).
- Implicitly depends on the Qt build/test infrastructure that traverses this tree.

**Integration role**
- Build-system glue for CMake-based workflows; defines which manual widget tests are included in this group.
- Mirrors legacy qmake subdir composition (see corresponding `widgets.pro`).

**Risks**
- Drift risk if subdir list diverges from `widgets.pro` (CMake vs qmake parity issues).
- Path sensitivity risk for nested entry `qtoolbutton/menuOnMultiScreens`.
- Missing/renamed subdir will fail configure at this aggregation point.

**Study notes**
- Use as authoritative include list for CMake path when mapping manual widget test coverage.
- Cross-check subdir parity with non-CMake project files during migration audits.

---

## `sources/desktop/qtbase/tests/manual/widgets/widgets/widgets.pro`

**Purpose**
- qmake subdirs project file aggregating the same manual widget test modules.
- Legacy/parallel build-system definition for this test group.

**Important symbols/configuration**
- `TEMPLATE = subdirs`: marks this as a container project.
- `SUBDIRS = ...` lists:
  - `bigmenucreator`
  - `defaultUpMenuBar`
  - `multiscreen-menus`
  - `qtoolbutton/menuOnMultiScreens`
  - `qtabbar`

**Dependencies**
- Each listed subdirectory must expose a compatible qmake project file.
- Relies on qmake-based test/build execution environments.

**Integration role**
- qmake counterpart to the CMake aggregator; preserves manual test grouping across build systems.
- Useful for transition-period compatibility and CI/dev setups still using qmake.

**Risks**
- Maintenance duplication with CMake list; high chance of silent divergence over time.
- Nested subdir path can break if directory layout changes.
- If qmake support is de-emphasized, this file may lag behind active CMake config.

**Study notes**
- Treat as parity checkpoint against `CMakeLists.txt` in source-research and migration tasks.
- If adding/removing manual widget tests, both files likely require synchronized edits.

