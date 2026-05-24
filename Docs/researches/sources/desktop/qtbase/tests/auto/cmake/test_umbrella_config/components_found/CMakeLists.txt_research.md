# Research: sources/desktop/qtbase/tests/auto/cmake/test_umbrella_config/components_found/CMakeLists.txt

Source group: `group-015021-5ad18d98e8de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_umbrella_config/components_found/CMakeLists.txt`

### Purpose
Validates Qt’s CMake umbrella package behavior: `find_package(Qt6 ...)` should locate required real components (`Core`) while safely ignoring missing optional ones (`DoesNotExist`) without failing discovery.

### Important symbols / configuration
- `find_package(Qt6 6.0.0 COMPONENTS Core OPTIONAL_COMPONENTS DoesNotExist)`
  - Requires Qt6 version `>= 6.0.0`.
  - Required component: `Core`.
  - Optional component: intentionally invalid `DoesNotExist` for negative-path testing.
- `Qt6_FOUND`: expected `TRUE`.
- `Qt6Core_FOUND`: expected `TRUE`.
- `Qt6DoesNotExist_FOUND`: expected `FALSE`.
- `message(SEND_ERROR ...)`: used as test assertion failures in CMake configure phase.

### Dependencies
- CMake `find_package` infrastructure.
- Installed Qt6 package config files, especially umbrella `Qt6Config.cmake` and component config for `Qt6Core`.
- Correct Qt package metadata wiring optional component handling.

### Integration role
Part of QtBase auto-tests for CMake package config correctness. Ensures umbrella package dependency resolution is robust and that optional, nonexistent components do not pollute `*_FOUND` variables or break required component resolution.

### Risks / failure modes
- Environment contamination (wrong `CMAKE_PREFIX_PATH`, mixed Qt installs) could cause false failures.
- Changes in Qt CMake config generation may accidentally set `Qt6DoesNotExist_FOUND` or fail to propagate `Qt6Core_FOUND`.
- If Qt6 umbrella package is missing/incompatible, this test fails early but does not isolate root cause beyond missing package/component.

### Study notes
- This is a configure-time contract test, not runtime.
- Key behavior under test: separation of required vs optional components in umbrella package resolution.
- Useful reference when debugging downstream user reports like “optional component breaks `find_package(Qt6 ...)`” or unexpected `*_FOUND` values.

