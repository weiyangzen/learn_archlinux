# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/CMakeLists.txt

Source group: `group-016715-7d819ccf3ac6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for `widgets/graphicsview` auto-tests in QtBase. It defines which test subdirectories are built, and conditionally includes private-API tests.

### Important symbols / configuration
- `if(QT_FEATURE_private_tests) ... endif()`
  - Gates tests that rely on Qt private test features/internal APIs.
  - Conditionally includes:
    - `qgraphicsanchorlayout`
    - `qgraphicsanchorlayout1`
    - `qgraphicsitem`
    - `qgraphicsscene`
    - `qgraphicssceneindex`
- Unconditional `add_subdirectory(...)` entries include the broader public-facing graphics view test set:
  - `qgraphicseffectsource`, `qgraphicsgridlayout`, `qgraphicsitemanimation`, `qgraphicslayout`, `qgraphicslayoutitem`, `qgraphicslinearlayout`, `qgraphicsobject`, `qgraphicspixmapitem`, `qgraphicspolygonitem`, `qgraphicstransform`, `qgraphicsproxywidget`, `qgraphicswidget`, `qgraphicsview`.

### Dependencies
- CMake build system and Qt feature flag plumbing (`QT_FEATURE_private_tests`).
- Each listed subdirectory must contain valid CMake test targets; this file depends on their presence and correctness.

### Integration role
- Acts as a test-suite composition node for the Graphics View area.
- Connects feature configuration (private tests on/off) to concrete test target inclusion.
- Impacts CI/build matrix behavior by enabling extra coverage when private tests are available.

### Risks
- Missing/renamed subdirectories will break configure/build at this level.
- Divergence between private/public test coverage if `QT_FEATURE_private_tests` is often disabled in CI.
- No per-test granularity here; all included directories are pulled in when conditions match.

### Study notes
- To understand actual coverage and APIs exercised, inspect each subdirectory’s own `CMakeLists.txt` and test sources.
- `qgraphicsanchorlayout` and `qgraphicsanchorlayout1` likely represent variant/regression suites; compare both for historical behavior differences.
- For build/debug issues, this file is the first checkpoint for whether a graphicsview test is expected to be part of the build.

