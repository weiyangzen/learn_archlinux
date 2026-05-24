# Research: sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/force_old/CMakeLists.txt

Source group: `group-015026-2f3247c3316e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/force_old/CMakeLists.txt`

### Purpose
Validates Qt CMake behavior when legacy “versionless” targets are explicitly forced on.  
This test ensures both namespaced target forms exist after package discovery:
- Versioned: `Qt6::Core`
- Versionless: `Qt::Core`

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake version for test execution.
- `set(QT_USE_OLD_VERSION_LESS_TARGETS ON)`: key toggle under test; forces old versionless target behavior.
- `find_package(Qt6Core REQUIRED)`: loads Qt Core package and imported targets.
- Target existence assertions:
  - `if(NOT TARGET Qt6::Core) ... SEND_ERROR`
  - `if(NOT TARGET Qt::Core) ... SEND_ERROR`
- `check_versionless_targets()`: final shared verification helper (defined elsewhere in test infra).

### Dependencies
- CMake (>= 3.16).
- Qt6 Core package export (`Qt6Core`).
- Test helper function `check_versionless_targets()` from surrounding test framework/modules.

### Integration role
Part of Qt’s CMake autotest suite (`test_versionless_targets`), specifically the `force_old` scenario.  
It covers compatibility mode where consumers rely on historical `Qt::...` aliases while still expecting modern `Qt6::...` targets.

### Risks / failure modes
- If `QT_USE_OLD_VERSION_LESS_TARGETS` is ignored/regressed, `Qt::Core` may be missing.
- Packaging/export changes in Qt CMake files could break one or both imported targets.
- If helper wiring is missing, `check_versionless_targets()` may fail independently of target creation.

### Study notes
- `message(SEND_ERROR ...)` records configuration errors but may allow continued processing depending on context; useful for test diagnostics.
- This file is narrowly scoped: it verifies target presence, not link behavior or compile usage.
- Compare with sibling test variants (e.g., default/new behavior) to understand full matrix of versionless target policy.

