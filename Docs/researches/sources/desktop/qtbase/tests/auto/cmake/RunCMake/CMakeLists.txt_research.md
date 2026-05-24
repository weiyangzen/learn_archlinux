# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/CMakeLists.txt

Source group: `group-014901-fca927d38def`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/CMakeLists.txt`

**Purpose**
- Registers Qt’s CMake `RunCMake`-style test suites for this directory.
- Gates certain tests by platform/features so only applicable scenarios run.

**Important symbols/configuration**
- `qt_internal_add_RunCMake_test(...)`: central helper used to declare each test suite.
- `extra_run_cmake_args`: shared argument list passed into multiple tests.
  - Feature flags derived from available targets:
    - `-DHAS_GUI=TRUE` if `TARGET Qt::Gui`
    - `-DHAS_DBUS=TRUE` if `TARGET Qt::DBus`
    - `-DHAS_WIDGETS=TRUE` if `TARGET Qt::Widgets`
    - `-DHAS_OPENGL=TRUE` if `TARGET Qt::OpenGL`
- Apple-specific gating:
  - `AppleFrameworkDeduplication` only if `APPLE` and `Qt::Gui` exist.
  - `ApplePlistI18n` only if `APPLE`.
- SBOM gating:
  - If `TARGET Qt6::Platform`, reads `_qt_sbom_spdx_id` via `get_target_property`.
  - Adds `Sbom` test only when that property is present/non-empty.
- Packaging/version context passed to `StandaloneToolsPackage`:
  - `-DQT_WILL_INSTALL=${QT_WILL_INSTALL}`
  - `-DQT_REPO_MODULE_VERSION=${QT_REPO_MODULE_VERSION}`

**Dependencies**
- Internal Qt CMake test helper module providing `qt_internal_add_RunCMake_test`.
- CMake target graph (`Qt::...`, `Qt6::Platform`) must already exist at configure time.
- Variables `QT_WILL_INSTALL`, `QT_REPO_MODULE_VERSION` expected from surrounding Qt build config.

**Integration role**
- Acts as the test registration hub for `tests/auto/cmake/RunCMake`.
- Bridges global build feature detection into per-test `-D` flags so test scripts can branch reliably.

**Risks / caveats**
- Coverage is environment-dependent: missing targets skip related scenarios silently.
- Reusing and appending `extra_run_cmake_args` across later tests can accidentally propagate flags if not carefully ordered.
- SBOM test enablement is tied to a private property (`_qt_sbom_spdx_id`), which is fragile if internals change.

**Study notes**
- Trace each named test directory/script (`Qt6DirConfiguration`, `StandaloneToolsPackage`, `Sbom`, etc.) to see how these `-D` flags are consumed.
- Confirm where `qt_internal_add_RunCMake_test` is defined to understand pass/fail expectations and fixture setup.

---

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/README.md`

**Purpose**
- Documents that this test area is based on upstream CMake’s `RunCMake` testing module, with Qt-specific adaptations.
- Provides maintenance guidance for syncing bundled upstream CMake test infrastructure.

**Important symbols/configuration**
- `add_RunCMake_test()` is moved to Qt module `QtRunCMakeTestHelpers` (not local `CMakeLists.txt`).
- Uses `CMAKE_COMMAND` instead of upstream’s `CMAKE_CMAKE_COMMAND`.
- `CMAKE_MODULE_PATH` is rooted via `RunCMakeDir`/`CMAKE_CURRENT_LIST_DIR` instead of `CMAKE_CURRENT_SOURCE_DIR`.
- Notes vendored source location/version: `/cmake/3rdparty/cmake`, last fetched from `v3.31.5`.
- Upstream reference link points to CMake’s canonical `RunCMake` README.

**Dependencies**
- Upstream `RunCMake` conventions and expected test layout.
- Qt’s helper module (`QtRunCMakeTestHelpers`) and local vendored CMake copy.

**Integration role**
- Serves as the policy/compatibility layer between upstream `RunCMake` docs and Qt’s local implementation details.
- Reduces onboarding friction for adding new tests in this directory.

**Risks / caveats**
- Drift risk between upstream `RunCMake` behavior and Qt’s vendored snapshot/custom adjustments.
- Contributors may accidentally follow upstream examples verbatim and miss Qt-specific substitutions (`CMAKE_COMMAND`, module path handling).

**Study notes**
- When adding tests, compare with upstream examples, then apply the three listed Qt adjustments.
- If odd harness behavior appears, verify vendored CMake version and helper module compatibility before debugging individual tests.

