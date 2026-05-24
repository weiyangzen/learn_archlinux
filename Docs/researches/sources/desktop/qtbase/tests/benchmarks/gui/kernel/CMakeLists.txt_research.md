# Research: sources/desktop/qtbase/tests/benchmarks/gui/kernel/CMakeLists.txt

Source group: `group-016967-076b542d20de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/kernel/CMakeLists.txt`

### Purpose
This CMake file is a thin aggregator for GUI kernel benchmark tests in QtBase. It does not define targets directly; it composes benchmark coverage by including child benchmark directories.

### Important symbols / configuration
- `add_subdirectory(qguimetatype)`
- `add_subdirectory(qguivariant)`
- `add_subdirectory(qkeysequence)`

These calls are the only effective configuration: each delegates target creation and benchmark logic to the corresponding subdirectory.

### Dependencies
- Direct dependency: presence of the three child directories with valid `CMakeLists.txt` files.
- Indirect dependency: this node is only reachable when upper-level benchmark gating enables GUI benchmarks (parent `tests/benchmarks/CMakeLists.txt` adds `gui` only if `TARGET Qt::Gui` exists).

### Integration role
- Sits in the hierarchy:
  - `tests/benchmarks/CMakeLists.txt` → `gui/` (guarded by `Qt::Gui`)  
  - `gui/CMakeLists.txt` → `kernel/`  
  - `kernel/CMakeLists.txt` → specific benchmark suites (`qguimetatype`, `qguivariant`, `qkeysequence`)
- Acts as a stable composition point for GUI kernel benchmark modules; adding/removing kernel benchmarks is done here via additional/removal of `add_subdirectory(...)`.

### Risks
- Configuration-time failure if any listed subdirectory is missing or malformed.
- Silent benchmark coverage drift if a benchmark suite is removed from this list but still exists on disk.
- No local feature guards here; assumes parent-level `Qt::Gui` gating is sufficient for all included benchmarks.

### Study notes
- This file is intentionally minimal and pattern-consistent with Qt’s benchmark tree structure.
- For behavioral understanding, study each child directory’s `CMakeLists.txt` and benchmark source; this file only controls inclusion order and participation.

