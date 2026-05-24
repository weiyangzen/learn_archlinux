# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/CMakeLists.txt

Source group: `group-015266-2ab489595c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/CMakeLists.txt`

- **Purpose**: Top-level CMake dispatcher for `corelib/kernel` auto-tests in QtBase; it includes individual test subdirectories and gates some tests by platform/features/module availability.
- **Important symbols/configuration**:
  - `add_subdirectory(...)` entries define which test targets are part of the build.
  - Platform guards: `ANDROID`, `WIN32`, `UIKIT`.
  - Module/target guards: `TARGET Qt::Network`, `TARGET Qt::Gui`.
  - Feature guards: `QT_FEATURE_private_tests`, `QT_FEATURE_permissions`.
  - Explicit bug note: `# QTBUG-88135` tied to excluding `qeventdispatcher` on Android.
- **Dependency model**:
  - Depends on CMake target existence (`Qt::Network`, `Qt::Gui`) rather than only options, preventing inclusion when modules are not built.
  - Some tests require private-test mode (`QT_FEATURE_private_tests`), implying internal/private API coverage.
  - Android-specific JNI tests (`qjnienvironment`, `qjniobject`, `qjnitypes`, `qjniarray`) are only enabled on Android.
- **Integration role in repository**:
  - Acts as a selective test manifest for this test suite subtree.
  - Encodes CI/build-matrix behavior: different OS/configurations compile different test sets.
  - Connects corelib kernel testing with optional Qt modules (Network/Gui) and platform-specific facilities (Windows registry/event notifier, Android JNI).
- **Risks / maintenance concerns**:
  - Silent test coverage gaps when targets/features are missing (expected but easy to overlook in CI).
  - Condition complexity can drift from actual test requirements if subtests evolve.
  - Platform exclusions (e.g., Android/UIKIT cases) may hide regressions unless alternative coverage exists.
- **Study notes**:
  - To understand effective test coverage, evaluate this file under concrete CMake cache/platform combinations.
  - Cross-check each guarded subdirectory’s own `CMakeLists.txt` for additional constraints.
  - Private-test-only entries are key when comparing open/public CI vs internal/full CI behavior.

