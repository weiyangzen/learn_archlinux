# Research: sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/force_off/CMakeLists.txt

Source group: `group-015025-89b5b9bf8dfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/force_off/CMakeLists.txt`

### Purpose
This CMake test verifies that Qt **does not** create versionless imported targets when `QT_NO_CREATE_VERSIONLESS_TARGETS` is explicitly set to `ON`.

### Important symbols / configuration
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake version for the test.
- `set(QT_NO_CREATE_VERSIONLESS_TARGETS ON)`: key switch under test.
- `find_package(Qt6Core REQUIRED)`: loads Qt 6 Core package and its imported targets.
- Assertions:
  - `if(NOT TARGET Qt6::Core) ... SEND_ERROR`: ensures versioned target exists.
  - `if(TARGET Qt::Core) ... SEND_ERROR`: ensures versionless alias/target is absent.

### Dependencies
- CMake package config for `Qt6Core`.
- Imported target naming behavior from Qt’s CMake integration layer.

### Integration role
Part of QtBase’s CMake auto-tests for target naming policy. It acts as a regression guard so projects can rely on disabling versionless targets in controlled build environments.

### Risks / edge cases
- If Qt packaging logic changes target creation semantics, this test may fail and flag compatibility shifts.
- Environment/package discovery issues (`find_package`) can cause failures unrelated to versionless-target policy.
- `SEND_ERROR` reports configuration-time errors but may allow configure flow to continue depending on harness behavior.

### Study notes
- This is a **negative test** for `Qt::Core` presence and a **positive test** for `Qt6::Core`.
- The test is minimal and intentionally isolates only one toggle (`QT_NO_CREATE_VERSIONLESS_TARGETS`).

