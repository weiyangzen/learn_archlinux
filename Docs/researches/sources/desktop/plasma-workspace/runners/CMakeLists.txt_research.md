# Research: sources/desktop/plasma-workspace/runners/CMakeLists.txt

Source group: `group-013106-02bfd725f830`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/runners/CMakeLists.txt`

### Purpose
Top-level build orchestration for Plasma Workspace “runners” modules. It conditionally includes runner subdirectories based on detected dependencies and always includes core runner components.

### Important Symbols / Configuration
- `if(KF6Baloo_FOUND)` → enables `baloo` runner.
- `if(QALCULATE_FOUND)` → enables `calculator` runner.
- `if(AppStreamQt_FOUND)` → enables `appstream` runner.
- `if(KSysGuard_FOUND)` → enables `kill` runner.
- Unconditional `add_subdirectory(...)` entries:
  - `bookmarks`, `helprunner`, `locations`, `places`, `services`, `recentdocuments`, `shell`, `webshortcuts`, `sessions`.

### Dependencies
- Build-time feature gates rely on CMake variables from earlier `find_package(...)` calls elsewhere in the project:
  - `KF6Baloo_FOUND`
  - `QALCULATE_FOUND`
  - `AppStreamQt_FOUND`
  - `KSysGuard_FOUND`

### Integration Role
- Acts as the aggregation point for all runner plugins in this subtree.
- Controls which runner targets are present in the final build by dependency availability.
- Keeps optional functionality modular without failing the whole build when optional libs are missing.

### Risks / Maintenance Concerns
- Feature variability across systems: missing optional deps silently drops corresponding runners.
- Packaging/testing drift: CI or distro builds may not notice regressions in disabled-by-default runners unless matrices include these deps.
- Coupling to parent CMake logic: if `find_package` definitions are renamed/removed upstream, these gates stop behaving as intended.

### Study Notes
- Confirm where each `_FOUND` variable is defined (likely parent CMake files) to understand full dependency chain.
- Compare with installed plugin metadata to verify expected runner set per build profile.
- For reproducible research, record dependency matrix used during configure to explain runner availability differences.

