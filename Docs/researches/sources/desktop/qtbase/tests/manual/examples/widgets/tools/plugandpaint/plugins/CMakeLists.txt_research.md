# Research: sources/desktop/qtbase/tests/manual/examples/widgets/tools/plugandpaint/plugins/CMakeLists.txt

Source group: `group-017144-5080bfddcf18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/tools/plugandpaint/plugins/CMakeLists.txt`

**Purpose**
- Declares plugin subprojects for the `plugandpaint` manual example when building with CMake.

**Important symbols/configuration**
- `add_subdirectory(basictools)`
- `add_subdirectory(extrafilters)`
- SPDX header indicates dual licensing (`LicenseRef-Qt-Commercial OR BSD-3-Clause`) and Qt ownership metadata.

**Dependencies**
- Requires sibling directories `basictools/` and `extrafilters/` to exist and contain valid CMake project files.
- Depends on the surrounding Qt example/test build context to include this directory.

**Integration role**
- Acts as the CMake entry point for plugin aggregation: it wires both plugin modules into the example build graph.
- Mirrors qmake-era structure (see `plugins.pro`) to keep both build systems aligned.

**Risks**
- Directory rename/removal without updating this file will break configuration.
- If one subplugin has platform/toolchain constraints, this top-level file has no guards; failures propagate at configure/build time.

**Study notes**
- Compare plugin-specific `CMakeLists.txt` in `basictools` and `extrafilters` to understand exported plugin metadata, targets, and install/runtime placement.
- Check whether plugin loading in `plugandpaint` expects specific output paths/names that these subprojects must preserve.

---

### `sources/desktop/qtbase/tests/manual/examples/widgets/tools/plugandpaint/plugins/plugins.pro`

**Purpose**
- qmake equivalent of the plugin aggregator; defines this directory as a `subdirs` project containing the same two plugin modules.

**Important symbols/configuration**
- `TEMPLATE = subdirs`
- `SUBDIRS = basictools \ extrafilters`

**Dependencies**
- Requires qmake project files in `basictools/` and `extrafilters/`.
- Depends on legacy/parallel qmake build flow used by Qt examples/tests.

**Integration role**
- Provides backward/parallel build-system support so the same plugin layout builds under qmake.
- Keeps project topology consistent with CMake for cross-build-system parity.

**Risks**
- Drift risk: if CMake and qmake lists diverge (missing/extra subdir), behavior differs by build system.
- Minimal validation here; missing subprojects fail later in qmake processing.

**Study notes**
- Verify parity between `SUBDIRS` here and `add_subdirectory(...)` in CMake during changes.
- If deprecating qmake paths in future Qt versions, this file is a likely cleanup/migration point.

