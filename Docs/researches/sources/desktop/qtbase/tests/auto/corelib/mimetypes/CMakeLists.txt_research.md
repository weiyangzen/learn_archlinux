# Research: sources/desktop/qtbase/tests/auto/corelib/mimetypes/CMakeLists.txt

Source group: `group-015306-d2221e92f771`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/mimetypes/CMakeLists.txt`

### Purpose
Top-level CMake entry for Qt `corelib/mimetypes` auto-tests. It controls which MIME-related test subdirectories are included in the build.

### Important symbols / configuration
- `if(QT_FEATURE_private_tests) ... endif()`
  - Gates private-test-only content.
- `add_subdirectory(qmimetype)`
  - Included only when `QT_FEATURE_private_tests` is enabled.
- `add_subdirectory(qmimedatabase)`
  - Always included.

### Dependencies
- Depends on CMake configuration variable/feature flag: `QT_FEATURE_private_tests`.
- Depends on presence of child CMake projects in:
  - `qmimetype/`
  - `qmimedatabase/`

### Integration role
Acts as a dispatcher for MIME test modules under QtBase auto-tests:
- Ensures core public-facing MIME database tests (`qmimedatabase`) are always part of test configuration.
- Separates private API/internal behavior tests (`qmimetype`) behind a feature flag, aligning with Qt’s private-test policy.

### Risks / maintenance concerns
- Feature-flag mismatch: if CI or local configs differ on `QT_FEATURE_private_tests`, test coverage differs.
- Structural fragility: removing/renaming `qmimetype` or `qmimedatabase` dirs without updating this file breaks configure stage.
- Silent coverage gap risk: private tests may be unintentionally skipped when flag is off.

### Study notes
- This file is minimal and policy-oriented rather than logic-heavy.
- To understand actual test scope, inspect child `CMakeLists.txt` files under `qmimetype` and `qmimedatabase`.
- When auditing test completeness, verify how `QT_FEATURE_private_tests` is set across build presets/CI jobs.

