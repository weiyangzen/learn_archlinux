# Research: sources/desktop/qtbase/tests/squish/qlayout_testsetup/CMakeLists.txt

Source group: `group-017428-a8ffd4f7c827`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qlayout_testsetup/CMakeLists.txt`

### Purpose
Defines the Squish test setup entry point for Qt layout testing by:
1. Adding the `qlayout` subdirectory to the build.
2. Copying the `suite_qlayout` test suite into the build tree for out-of-source builds.

### Important Symbols / Configuration
- `add_subdirectory(qlayout)`: includes and configures additional CMake logic under `qlayout/`.
- `CMAKE_CURRENT_BINARY_DIR` vs `CMAKE_CURRENT_SOURCE_DIR`: used to detect in-source vs out-of-source build.
- `file(COPY ... DESTINATION ...)`: copies `suite_qlayout` into the binary dir only when source and build dirs differ.

### Dependencies
- CMake core commands: `add_subdirectory`, `if`, `file(COPY)`.
- Filesystem dependency on `suite_qlayout` existing at `${CMAKE_CURRENT_SOURCE_DIR}/suite_qlayout`.
- Implicit dependency on a valid `qlayout/CMakeLists.txt`.

### Integration Role
Acts as a thin orchestration layer for test setup:
- Delegates detailed build/test configuration to `qlayout/`.
- Ensures runtime test assets (`suite_qlayout`) are available in build output during out-of-source workflows, which is common in CI and packaging builds.

### Risks / Caveats
- `file(COPY ...)` may leave stale copied content if source files change after initial configure/copy (depending on reconfigure behavior).
- If `suite_qlayout` is missing or renamed, setup silently becomes incomplete or fails later in test execution.
- In-source builds skip copy step; assumes tests can run directly from source tree paths.

### Study Notes
- This file is intentionally minimal and build-topology-aware.
- Key follow-up for deeper understanding is the `qlayout/` subdirectory CMake and contents/consumers of `suite_qlayout` to see how Squish tests are invoked and where copied assets are referenced.

