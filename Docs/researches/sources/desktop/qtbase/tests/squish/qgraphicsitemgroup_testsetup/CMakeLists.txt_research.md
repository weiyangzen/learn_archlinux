# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/CMakeLists.txt

Source group: `group-017417-14359cd1e3bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/CMakeLists.txt`

**Purpose**
- Defines build/setup behavior for the Squish test setup around `qgraphicsitemgroup`.
- Delegates core test logic to a subdirectory and ensures runtime test suite assets are available in out-of-source builds.

**Important symbols / configuration**
- `add_subdirectory(qgraphicsitemgroup)`: includes child CMake project where the actual test target/config likely lives.
- `if(NOT CMAKE_CURRENT_BINARY_DIR STREQUAL CMAKE_CURRENT_SOURCE_DIR)`: detects out-of-source builds.
- `file(COPY ... DESTINATION ...)`: copies `suite_qgraphicsitemgroup` from source tree to build tree so tests can run from build output.
- Uses `CMAKE_CURRENT_SOURCE_DIR` and `CMAKE_CURRENT_BINARY_DIR` for path resolution.

**Dependencies**
- CMake built-ins only (`add_subdirectory`, `if`, `file`).
- Relies on existence of:
  - `qgraphicsitemgroup/` subdirectory with valid CMake config.
  - `suite_qgraphicsitemgroup/` directory containing Squish test assets.

**Integration role**
- Acts as a thin orchestration layer for this test setup folder.
- Bridges source-tree test assets into build-tree execution context, which is important for CI and standard out-of-source workflows.

**Risks / caveats**
- `file(COPY ...)` is a configure-time copy; changes in `suite_qgraphicsitemgroup` may require reconfigure/rebuild to propagate.
- No explicit validation/error messaging for missing `suite_qgraphicsitemgroup`; failure behavior depends on CMake defaults.
- In-source builds skip copy logic, so test execution assumptions differ by build mode.

**Study notes**
- Confirm how `qgraphicsitemgroup` subdir defines test targets and how it references `suite_qgraphicsitemgroup` at runtime.
- Check whether Qt’s broader test infrastructure has a standardized helper for syncing suite assets (to avoid stale copied content).
- Compare with sibling Squish test setup `CMakeLists.txt` files for consistency patterns.

