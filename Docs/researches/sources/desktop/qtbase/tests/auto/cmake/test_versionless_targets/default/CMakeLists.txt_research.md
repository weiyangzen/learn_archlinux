# Research: sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/default/CMakeLists.txt

Source group: `group-015024-cab294f639af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_versionless_targets/default/CMakeLists.txt`

**Purpose**
- Defines a CMake-side regression test that validates Qt’s *default* behavior for versionless targets.
- Confirms both canonical (`Qt6::Core`) and versionless (`Qt::Core`) imported targets exist after `find_package(Qt6Core REQUIRED)`.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake version for this test.
- `find_package(Qt6Core REQUIRED)`: hard dependency; configuration must fail if Core package is unavailable.
- Target existence checks:
  - `if(NOT TARGET Qt6::Core) ... SEND_ERROR`
  - `if(NOT TARGET Qt::Core) ... SEND_ERROR`
- `check_versionless_targets()`: helper validation hook (defined elsewhere in the test framework, not in this file).

**Dependencies**
- CMake runtime and generator behavior.
- Qt 6 CMake package metadata for `Qt6Core`.
- External test helper/macro: `check_versionless_targets()` from surrounding test infrastructure.

**Integration role**
- Acts as a focused unit in `qtbase` CMake auto-tests for versionless target policy/compat behavior.
- Guards against regressions where alias target creation changes unintentionally.

**Risks / fragility**
- If Qt packaging/policies intentionally change versionless alias defaults, this test will fail.
- Relies on external macro definition (`check_versionless_targets()`); missing include/setup in parent harness breaks test independently of target behavior.
- Uses `SEND_ERROR` (non-fatal at parse point), so failure semantics depend on broader test driver expectations.

**Study notes**
- Core assertion is minimal and explicit: package discovery must expose both namespaced forms.
- Useful reference when auditing Qt’s CMake compatibility layer and migration path between versioned and versionless target usage.

