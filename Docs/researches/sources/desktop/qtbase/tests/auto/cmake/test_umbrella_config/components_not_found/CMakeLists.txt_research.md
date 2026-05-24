# Research: sources/desktop/qtbase/tests/auto/cmake/test_umbrella_config/components_not_found/CMakeLists.txt

Source group: `group-015022-d24cc4da2b89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/cmake/test_umbrella_config/components_not_found/CMakeLists.txt`

**Purpose**
- CMake regression test for Qt6 umbrella package behavior when one requested component is invalid.
- Verifies mixed outcomes: umbrella package should fail overall, while valid component discovery (`Core`) still succeeds.

**Important symbols / configuration**
- `find_package(Qt6 COMPONENTS Core DoesNotExist)`: requests one real and one fake component.
- `Qt6_FOUND`: expected to be `FALSE` because at least one requested component is missing.
- `Qt6Core_FOUND`: expected to be `TRUE` (valid component still resolved).
- `Qt6DoesNotExist_FOUND`: expected to be `FALSE`.
- `message(SEND_ERROR "...")`: marks test failure when expectations are violated.

**Dependencies**
- CMake `find_package` mechanics.
- Installed/available Qt6 CMake package metadata, especially component-resolution logic in umbrella config.

**Integration role**
- Part of QtBase auto-tests for CMake package config correctness.
- Guards contract of umbrella discovery semantics used by downstream CMake consumers.

**Risks**
- Environment sensitivity: if Qt6 package files are not correctly available in test setup, failures may be misleading.
- Behavior assumptions tied to CMake/Qt package implementation details; upstream changes to component failure policy could invalidate expected assertions.

**Study notes**
- This test encodes a subtle rule: “umbrella fail does not imply all component flags fail.”
- Useful reference when debugging consumer projects that rely on `Qt6_FOUND` vs per-component `Qt6<Comp>_FOUND` checks.

