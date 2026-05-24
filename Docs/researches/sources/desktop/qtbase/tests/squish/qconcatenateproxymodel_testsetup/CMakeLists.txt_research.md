# Research: sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/CMakeLists.txt

Source group: `group-017408-dba616718419`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/CMakeLists.txt`

### Purpose
Configures part of the Qt `qtbase` Squish test setup for `qconcatenateproxymodel` by:
- Including a subdirectory build target.
- Copying the Squish suite directory into the build tree for out-of-source builds.

### Important Symbols / Configuration
- `add_subdirectory(qconcatenatetablesproxymodel)`
  - Pulls in the nested CMake project for the `qconcatenatetablesproxymodel` test component.
- `if(NOT CMAKE_CURRENT_BINARY_DIR STREQUAL CMAKE_CURRENT_SOURCE_DIR)`
  - Detects out-of-source build mode.
- `file(COPY ... DESTINATION ...)`
  - Copies `suite_qconcatenateproxymodel` from source dir to build dir.

### Dependencies
- CMake built-ins: `add_subdirectory`, `if`, `file(COPY)`.
- Requires source tree paths:
  - `qconcatenatetablesproxymodel/`
  - `suite_qconcatenateproxymodel/`

### Integration Role
Acts as a test setup bridge:
- Ensures nested test project is part of configuration.
- Ensures Squish runtime assets (`suite_*`) are present in build output when source and build dirs differ.

### Risks / Fragility
- No explicit existence checks for `suite_qconcatenateproxymodel`; missing directory could break configure/build flow.
- `file(COPY ...)` can leave stale copied content across incremental builds if source contents are removed/renamed.
- In-source builds skip copy step, so behavior differs between in-source vs out-of-source workflows.

### Study Notes
- This pattern indicates Squish tests rely on filesystem-relative suite assets, not only compiled artifacts.
- Compare with sibling Squish setup `CMakeLists.txt` files to confirm whether stale-copy handling or explicit validation is implemented elsewhere.

