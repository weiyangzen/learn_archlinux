# Research: sources/desktop/qtbase/src/testlib/doc/src/cmake/cmake-properties.qdoc

Source group: `group-014711-bf81b2113816`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/testlib/doc/src/cmake/cmake-properties.qdoc`

- **Purpose**: Defines Qt Test’s CMake *target property* docs, specifically `QT_SKIP_DEFAULT_TESTCASE_DIRS`, including behavior, defaults, and usage example.
- **Important symbols/configuration**:
  - QDoc group/page anchors: `cmake-target-properties-qttest`, `cmake-target-property-QT_SKIP_DEFAULT_TESTCASE_DIRS`.
  - Property: `QT_SKIP_DEFAULT_TESTCASE_DIRS` (`\cmakepropertysince 6.9`, preliminary).
  - Affected compile definitions: `QT_TESTCASE_SOURCEDIR`, `QT_TESTCASE_BUILDDIR`.
  - Defaulting rule: property defaults to CMake variable `QT_SKIP_DEFAULT_TESTCASE_DIRS`.
- **Dependencies**:
  - `Qt6::Test` linkage (`target_link_libraries(... Qt6::Test)`).
  - Cross-doc links to the variable page and `QFINDTESTDATA`.
  - CMake property reference conventions via QDoc macros.
- **Integration role**:
  - Documents a per-target opt-out for test directory macros.
  - Explains build-system impact: removing target-specific defines can improve precompiled-header sharing with other targets.
- **Risks / caveats**:
  - Marked preliminary in 6.9, so semantics may evolve.
  - Tests or helpers relying on `QT_TESTCASE_SOURCEDIR/BUILDDIR` being defined may break when enabled.
  - Doc/implementation drift risk if defaulting or define-injection logic changes in CMake helpers.
- **Study notes**:
  - Verify actual define emission conditions in Qt Test CMake helper scripts.
  - Validate practical interaction with `QFINDTESTDATA` when macros are undefined.

### FILE: `sources/desktop/qtbase/src/testlib/doc/src/cmake/cmake-variables.qdoc`

- **Purpose**: Defines Qt Test’s CMake *module variable* docs for `QT_SKIP_DEFAULT_TESTCASE_DIRS`, which sets default behavior for relevant test targets.
- **Important symbols/configuration**:
  - QDoc group/page anchors: `cmake-variables-qttest`, `cmake-variable-QT_SKIP_DEFAULT_TESTCASE_DIRS`.
  - Variable: `QT_SKIP_DEFAULT_TESTCASE_DIRS` (`\cmakevariablesince 6.9`, preliminary).
  - Explicit support note: CMake `>= 3.23`.
  - Behavioral link: controls default of target property `QT_SKIP_DEFAULT_TESTCASE_DIRS`.
- **Dependencies**:
  - Activated after `find_package(Qt6 REQUIRED COMPONENTS Test)`.
  - Tied to targets created and linked against `Qt6::Test`.
  - Cross-reference dependency on the target-property doc and `QFINDTESTDATA`.
- **Integration role**:
  - Provides a global/default switch affecting multiple test executables without per-target `set_property`.
  - Supports consistent configuration across a test suite.
- **Risks / caveats**:
  - Preliminary status implies potential API/doc churn.
  - Global setting can unintentionally affect all subsequent test targets.
  - If consumers expect testcase-dir macros, enabling this variable may cause path-resolution regressions.
- **Study notes**:
  - Confirm variable scope/timing expectations (set before target creation/linking).
  - Check whether mixed usage (global default + per-target override) is documented and implemented consistently.

