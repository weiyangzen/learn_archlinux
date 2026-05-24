# Research: sources/desktop/qtbase/tests/auto/other/android/CMakeLists.txt

Source group: `group-016416-23ef77d2a160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for Android-related auto tests under `qtbase/tests/auto/other/android`. It includes specific test subprojects based on build configuration.

### Important symbols / configuration
- `add_subdirectory(permissions)`
- `add_subdirectory(package_source_dir)`
- `if(QT_USE_ANDROID_MODERN_BUNDLE)`
  - `add_subdirectory(dynamic_feature)`
- `elseif(QT_BUILD_STANDALONE_TESTS)`
  - `add_subdirectory(deployment_settings)`

Key gates:
- `QT_USE_ANDROID_MODERN_BUNDLE`: enables `dynamic_feature` test coverage path.
- `QT_BUILD_STANDALONE_TESTS`: fallback path enabling `deployment_settings` when modern bundle path is not active.

### Dependencies
- Hard dependency on existence of subdirectories:
  - `permissions`
  - `package_source_dir`
  - conditionally `dynamic_feature` or `deployment_settings`
- Depends on upstream Qt CMake configuration defining the two condition variables.

### Integration role
Acts as a routing layer in the Android test tree, ensuring baseline tests always build and feature-specific tests are selected according to Android packaging/test mode.

### Risks
- Configuration-sensitive coverage: only one of `dynamic_feature` or `deployment_settings` is included due to `if/elseif`, so mis-set flags can silently skip intended tests.
- Test matrix fragmentation across build modes may hide regressions unless CI runs both relevant configurations.
- Missing or renamed subdirectories would fail configure-time.

### Study notes
- Verify where `QT_USE_ANDROID_MODERN_BUNDLE` and `QT_BUILD_STANDALONE_TESTS` are defined and expected defaults.
- Inspect child `CMakeLists.txt` files to understand exact test targets and whether conditional paths are mutually exclusive by design or legacy fallback.

