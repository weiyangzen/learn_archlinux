# Research: sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/CMakeLists.txt

Source group: `group-015023-bbbf32c7affe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/CMakeLists.txt`

### Purpose
Defines a CMake test project (`versionless_targets`) that validates Qt’s **versionless target aliases** (e.g., `Qt::Core`) are equivalent to explicit versioned targets (`Qt6::Core`) for key properties.

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.16)`: pins baseline CMake behavior.
- `project(versionless_targets)`: top-level test project.
- `function(check_versionless_targets)`:
  - `known_interface_properties`: interface-level properties compared via `INTERFACE_<PROP>`.
  - `known_qt_exported_properties`: Qt-specific exported metadata compared directly.
  - Per-config `IMPORTED_LOCATION` checks over `""`, `_RELEASE`, `_DEBUG`, `_RELWITHDEBINFO`, `_MINSIZEREL`.
- Comparison mechanism:
  - `get_target_property(...)` on both `Qt::Core` and `Qt6::Core`.
  - `message(SEND_ERROR ...)` on mismatch (collects configure-time errors).

### Dependencies
- Requires Qt CMake package exports that define both `Qt::Core` and `Qt6::Core`.
- Depends on CMake target-property model and imported target semantics.
- Subtest layout via:
  - `add_subdirectory(default)`
  - `add_subdirectory(force_off)`
  - `add_subdirectory(force_on)`
  - `add_subdirectory(force_old)`

### Integration role
Acts as a shared assertion helper in a multi-scenario test matrix (default/forced on/off/old behavior) to ensure aliasing behavior is stable across configuration modes and compatibility toggles.

### Risks / edge cases
- Property lists are allowlist-based: newly introduced relevant properties may go unverified until added.
- String equality can be sensitive to ordering/formatting differences in list-like properties.
- Skip condition (`if(NOT versionless_prop AND NOT versioned_prop)`) treats both unset/empty as equivalent; may hide subtle “defined but empty” vs “undefined” differences.
- Only validates `Core`; does not guarantee all modules behave identically unless similar checks exist elsewhere.

### Study notes
- `SEND_ERROR` is non-fatal immediately but fails configuration at end; good for reporting multiple mismatches at once.
- This file defines validation logic and scenario composition; actual invocation likely occurs in subdirectories.
- Useful reference for testing exported target ABI/metadata consistency in CMake package design.

