# Research: sources/desktop/plasma-workspace/doc/CMakeLists.txt

Source group: `group-012517-2ca06d573b0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/doc/CMakeLists.txt`

### Purpose
This CMake file defines which documentation subdirectories are included in the build, using optional inclusion so docs are built only when each submodule is present/eligible.

### Important symbols / configuration
- `ecm_optional_add_subdirectory(klipper)`
- `ecm_optional_add_subdirectory(kcontrol)`
- `ecm_optional_add_subdirectory(PolicyKit-kde)`

`ecm_optional_add_subdirectory(...)` is an Extra CMake Modules (ECM) helper that conditionally adds a subdirectory instead of hard-failing when it is missing or disabled.

### Dependencies
- Requires ECM macros to be available in the parent CMake configuration.
- Depends on doc subtrees existing and containing valid `CMakeLists.txt`:
  - `doc/klipper`
  - `doc/kcontrol`
  - `doc/PolicyKit-kde`

### Integration role
This file acts as a lightweight dispatcher for the `doc/` area of `plasma-workspace`, wiring optional doc components into the broader project build/install flow.

### Risks
- Silent omission: optional adds can hide missing docs or packaging mistakes unless CI explicitly checks doc coverage.
- Legacy naming/version drift: `PolicyKit-kde` and `kcontrol` paths may lag modern component naming, causing confusion during refactors.
- Macro availability: if ECM setup changes upstream, this file will fail at configure time.

### Study notes
- Verify where ECM is imported in parent `CMakeLists.txt` to confirm macro scope.
- Check each listed subdirectory for install targets and whether docs are translated/generated.
- In CI/release pipelines, confirm whether docs are required artifacts or intentionally optional.

