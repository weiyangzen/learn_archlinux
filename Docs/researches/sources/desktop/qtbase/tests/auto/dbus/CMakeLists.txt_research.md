# Research: sources/desktop/qtbase/tests/auto/dbus/CMakeLists.txt

Source group: `group-016086-435e1c196592`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/dbus/CMakeLists.txt`

### Purpose
Top-level CMake test aggregator for QtBase DBus auto-tests. It organizes which DBus test subdirectories are built based on feature/target availability.

### Important symbols / configuration
- Unconditional test dirs:
  - `qdbusconnection*`, `qdbuscontext`, `qdbuslocalcalls`, `qdbusmessage`, `qdbusmetaobject`, `qdbusmetatype`, `qdbuspending*`, `qdbusreply`, `qdbusservicewatcher`, `qdbustype`, `qdbusthreading`.
- Feature-gated:
  - `if(QT_FEATURE_process)`:
    - `qdbusabstractadaptor`
    - `qdbusabstractinterface`
    - `qdbusinterface`
  - `if(QT_FEATURE_private_tests AND QT_FEATURE_process)`:
    - `qdbusmarshall`
- Target-gated:
  - `if(TARGET Qt::Xml)`:
    - `qdbusxmlparser`

### Dependencies
- CMake feature flags exported by Qt build config:
  - `QT_FEATURE_process`
  - `QT_FEATURE_private_tests`
- Optional CMake target:
  - `Qt::Xml`
- Each `add_subdirectory(...)` depends on a corresponding test directory existing and being CMake-configured.

### Integration role
Acts as the entry point for DBus-related auto-tests under QtBase: CI/build invokes this file, which conditionally includes compatible tests for the current platform/toolchain/features.

### Risks / edge cases
- Silent coverage reduction when features are off (`process`, `private_tests`, or `Qt::Xml` missing).
- Build break risk if any referenced subdirectory is renamed/removed without updating this list.
- Platform/package variance may cause inconsistent test matrices across environments.

### Study notes
- To understand effective test coverage, inspect resolved values of `QT_FEATURE_process`, `QT_FEATURE_private_tests`, and whether `Qt::Xml` target is present in the configure/build logs.
- Next-level detail lives in each subdirectory’s own `CMakeLists.txt` and test sources.

