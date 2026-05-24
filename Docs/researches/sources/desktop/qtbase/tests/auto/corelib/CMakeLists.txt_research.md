# Research: sources/desktop/qtbase/tests/auto/corelib/CMakeLists.txt

Source group: `group-015059-d4a6c6d5f92b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for Qt `corelib` auto-tests. It organizes which test submodules are included in the build and gates a large subset of tests behind a platform condition.

### Important Symbols / Configuration
- `add_subdirectory(...)`: Registers each test area as a child CMake project.
- `if(NOT UIKIT) ... endif()`: Conditional gate that excludes many corelib test areas when `UIKIT` is enabled.
- Always included:
  - `kernel`
  - `platform`
- Included only when `NOT UIKIT`:
  - `animation`, `global`, `io`, `ipc`, `itemmodels`, `mimetypes`, `plugin`, `serialization`, `text`, `thread`, `time`, `tools`

### Dependencies
- Depends on each listed subdirectory containing valid CMake test definitions.
- Depends on `UIKIT` being defined consistently by the parent/toolchain configuration.
- Implicit dependency on Qt’s test infrastructure conventions in `qtbase/tests/auto`.

### Integration Role
- Acts as a central aggregation point for `corelib` test coverage.
- Encodes platform/profile-specific test matrix behavior (UIKit vs non-UIKit).
- Influences CI/build scope by enabling/disabling broad test families through one condition.

### Risks
- Misconfigured `UIKIT` can silently drop major test coverage.
- Adding/removing subdirectories here directly changes what gets built/tested; omissions can lead to untested modules.
- Coarse gating (`NOT UIKIT`) may hide regressions if UIKit-compatible subsets are not separately maintained.

### Study Notes
- This file is orchestration-only: no test logic, only inclusion policy.
- The ordering suggests `kernel` and `platform` are considered foundational or universally relevant.
- For deeper research, inspect child `CMakeLists.txt` files to map exact test binaries and platform guards per module.

