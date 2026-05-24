# Research: sources/desktop/qtbase/examples/widgets/painting/CMakeLists.txt

Source group: `group-013654-3d8fdb20997c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/widgets/painting/CMakeLists.txt`

**Purpose**
- Registers the Qt Widgets painting examples for CMake-based builds.

**Important symbols / configuration**
- Repeated `qt_internal_add_example(<name>)` calls for:
  - `basicdrawing`, `affine`, `composition`, `deform`, `gradients`, `pathstroke`, `imagecomposition`, `painterpaths`, `transformations`.
- Uses Qt-internal macro (`qt_internal_add_example`), indicating this file is meant for Qt’s own build system, not generic external consumption.

**Dependencies**
- Depends on Qt’s internal CMake API defining `qt_internal_add_example`.
- Implicitly depends on each listed example subdirectory being present and correctly structured.

**Integration role**
- Acts as the CMake entrypoint for this example set under `examples/widgets/painting`.
- Keeps example inventory aligned with other build systems (e.g., qmake `.pro`).

**Risks**
- Build break or missing targets if a listed subdir is renamed/removed.
- Drift risk if this list diverges from `painting.pro` (dual build-system maintenance).

**Study notes**
- Compare with each example folder’s own `CMakeLists.txt` to see per-example target setup.
- Track whether all listed examples are still supported in current Qt branches.

---

## `sources/desktop/qtbase/examples/widgets/painting/README`

**Purpose**
- High-level description of Qt’s painting capabilities and what this example suite demonstrates.

**Important symbols / configuration**
- No code/config symbols; descriptive text only.
- States focus areas: vector graphics, images, anti-aliased text/primitives, transformations.

**Dependencies**
- Documentation dependency: points readers to Qt main docs “Examples” section.

**Integration role**
- Orientation document for developers browsing the example directory.
- Provides conceptual context before diving into individual samples.

**Risks**
- Minor documentation quality issue: duplicated word in “accuracy accuracy”.
- Potential staleness if example scope changes without README updates.

**Study notes**
- Use as a map of intended pedagogical progression: basics → transformations/composition.
- Verify wording against actual example behavior when auditing docs consistency.

---

## `sources/desktop/qtbase/examples/widgets/painting/painting.pro`

**Purpose**
- qmake project file defining this directory as a subdirs-style aggregate project for painting examples.

**Important symbols / configuration**
- `TEMPLATE = subdirs`
- `SUBDIRS = ...` list matches the same nine example folders as CMake file.
- `EXAMPLE_FILES = shared` marks shared example assets/code to be included as example files.

**Dependencies**
- Requires qmake and valid `.pro` projects in each listed subdirectory.
- Depends on `shared` path existing/being meaningful for packaging or example tooling.

**Integration role**
- Legacy/parallel build-system entrypoint alongside CMake, enabling qmake-based example builds.
- Maintains example discoverability in environments still using qmake workflows.

**Risks**
- Same list-drift risk versus CMake file; maintenance duplication.
- `shared` reference can silently age if directory layout changes.

**Study notes**
- Cross-check with top-level Qt example aggregation to understand how these subdir projects are surfaced.
- If modernizing, inspect whether qmake path is still required in the target Qt version.

