# Research: sources/desktop/plasma-workspace/doc/kcontrol/CMakeLists.txt

Source group: `group-012521-2576798d6ebd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/doc/kcontrol/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for KControl documentation modules in `plasma-workspace`. It conditionally includes multiple doc subdirectories so each module can build/install docs when available.

### Important Symbols / Configuration
- `ecm_optional_add_subdirectory(...)` (repeated): KDE ECM macro that adds a subdirectory only if it is present and/or buildable, avoiding hard failure when optional doc parts are missing.
- Submodules listed:
  - `lookandfeel`, `desktopthemedetails`, `formats`, `icons`, `screenlocker`, `translations`, `colors`, `cursortheme`, `fontinst`, `fonts`, `kcmstyle`, `autostart`, `notifications`, `componentchooser`, `region_language`.

### Dependencies
- Requires KDE Extra CMake Modules (ECM), specifically the macro provider for `ecm_optional_add_subdirectory`.
- Implicit dependency on each listed folder containing valid CMake/doc build definitions.

### Integration Role
- Acts as the aggregation point for per-KCM documentation under `doc/kcontrol`.
- Keeps documentation build modular: individual KCM docs can be added/removed without breaking the whole doc tree.
- Supports packaging/build profiles where only a subset of modules is present.

### Risks
- Silent omission risk: optional inclusion can hide missing/renamed doc directories unless CI validates expected coverage.
- Drift risk: list can become stale if KCM modules are added/removed elsewhere but not mirrored here.
- Discoverability risk: no comments or grouping, so maintenance intent is implicit.

### Study Notes
- Verify behavior of `ecm_optional_add_subdirectory` in the project’s ECM version (exact conditions for skipping vs warning).
- Cross-check this list against actual KCM modules shipped in the same Plasma version to detect doc coverage gaps.
- In research follow-up, inspect one child doc directory to confirm output targets/install paths and translation/doc tooling flow.

