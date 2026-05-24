# Research: sources/desktop/qtbase/tests/auto/gui/CMakeLists.txt

Source group: `group-016116-6faa0495e3ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/CMakeLists.txt`

### Purpose
Top-level test build manifest for QtBase GUI auto-tests. It conditionally includes GUI test subdirectories based on platform (`UIKIT`) and feature flags (OpenGL, Vulkan).

### Important Symbols / Configuration
- `add_subdirectory(...)`: Registers test suites under `tests/auto/gui/`.
- `if(NOT UIKIT)`: Excludes multiple GUI test areas on UIKit targets.
- `if(QT_FEATURE_opengl AND NOT UIKIT)`: Enables OpenGL-related test suites only when OpenGL is available and not UIKit.
- `if(QT_FEATURE_vulkan AND NOT UIKIT)`: Enables Vulkan tests only with Vulkan feature and non-UIKit.
- Always included:
  - `kernel`
  - `platform`
- Conditionally included when `NOT UIKIT`:
  - `image`, `math3d`, `painting`, `text`, `util`, `itemmodels`, `rhi`
- Additional conditional groups:
  - OpenGL: `qopenglconfig`, `qopengl`
  - Vulkan: `qvulkan`

### Dependencies
- CMake build system semantics.
- Qt feature detection variables:
  - `QT_FEATURE_opengl`
  - `QT_FEATURE_vulkan`
- Platform variable:
  - `UIKIT` (likely iOS/UIKit-related build target gating).

### Integration Role
Acts as an orchestration layer for GUI auto-test coverage in QtBase:
- Centralizes which GUI test modules are active for a given build configuration.
- Prevents unsupported/irrelevant tests from being built on UIKit or when graphics backends are unavailable.

### Risks / Caveats
- Feature-flag drift: if feature variables change naming/behavior elsewhere, tests may silently stop building.
- Platform gating broadness: `NOT UIKIT` excludes many suites; potential for reduced coverage on UIKit builds.
- Adding new GUI test modules requires updating this file, otherwise tests won’t be part of CI/build.

### Study Notes
- Start from this file to map GUI test coverage by platform/feature.
- For missing test execution in CI, first verify the relevant `QT_FEATURE_*` and `UIKIT` values in configure output.
- Follow each listed subdirectory’s own `CMakeLists.txt` for granular test target definitions.

