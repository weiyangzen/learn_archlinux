# Research: sources/input/fcitx5/src/lib/fcitx-wayland/CMakeLists.txt

Source group: `group-022578-6dd5a9fd4fc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/lib/fcitx-wayland/CMakeLists.txt`

**Purpose**
- Top-level build manifest for the `fcitx-wayland` library subtree.
- Assembles protocol-specific submodules by including their individual CMake projects.

**Important symbols / configuration**
- Repeated `add_subdirectory(...)` calls define which protocol components are built as part of this target area.
- Active subdirectories:
  - `core`
  - `input-method`
  - `input-method-v2`
  - `wlr-data-control`
  - `ext-data-control`
  - `blur`
  - `plasma-window-management`
  - `wlr-foreign-toplevel-management-unstable-v1`
  - `fractional-scale-v1`
  - `viewporter`
  - `tablet-v2` (comment says currently unused, added due to `cursor-shape` dependency)
  - `cursor-shape`
- Inactive/disabled:
  - `#add_subdirectory(input-method-v3)`

**Dependencies**
- Build-time dependency graph is structured through subdirectory inclusion.
- Explicit local dependency hint: `cursor-shape` currently relies on `tablet-v2` being present, even if `tablet-v2` is otherwise unused.

**Integration role**
- Acts as the entry point that determines which Wayland protocol bindings/components are compiled and linked into the broader `fcitx-wayland` portion of the repo.
- Any protocol support enable/disable decision at this layer propagates to downstream targets.

**Risks / maintenance concerns**
- Commented-out `input-method-v3` suggests pending or incomplete support; re-enabling without validation may break builds/runtime behavior.
- Keeping “unused” modules for transitive dependency (`tablet-v2`) can obscure real required vs optional components.
- Order of subdirectories can matter if subprojects assume prior target definitions.

**Study notes**
- Next useful inspection points: each listed subdirectory’s own `CMakeLists.txt` to map exact targets and linkage.
- Clarify whether `input-method` vs `input-method-v2` are both required for compatibility or transitional legacy support.

