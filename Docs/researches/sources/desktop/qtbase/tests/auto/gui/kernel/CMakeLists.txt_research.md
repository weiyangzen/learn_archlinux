# Research: sources/desktop/qtbase/tests/auto/gui/kernel/CMakeLists.txt

Source group: `group-016180-2edc02b31062`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/CMakeLists.txt`

### Purpose
This CMake file is the test-suite router for `qtbase` GUI kernel auto-tests. It conditionally includes test subdirectories based on enabled Qt features, platform guards, and available module targets.

### Important Symbols / Configuration
- `QT_FEATURE_action`, `QT_FEATURE_draganddrop`, `QT_FEATURE_shortcut`, `QT_FEATURE_opengl`, `QT_FEATURE_private_tests`:
  - Feature flags gating related test folders.
- Platform guards:
  - `NOT ANDROID AND NOT WASM` for `qhighdpi`.
  - `NOT UIKIT` for `qclipboard`.
  - `WIN32` for `noqteventloop` (with Network target).
- Target existence checks:
  - `if(TARGET Qt::Network)` enables `qguieventloop` and, on Windows, `noqteventloop`.
  - `if(TARGET Qt::Widgets)` enables widget-dependent tests (`qmouseevent_modal`, `qtouchevent`).
- Core build primitive:
  - `add_subdirectory(...)` for each test module.

### Dependencies
- Build-system dependency on Qt feature configuration (`QT_FEATURE_*`).
- Module-level dependencies inferred via target checks:
  - `Qt::Network`, `Qt::Widgets`.
- Platform/toolchain context affects inclusion (`ANDROID`, `WASM`, `UIKIT`, `WIN32`).

### Integration Role
- Sits at aggregation level for `tests/auto/gui/kernel`.
- Encodes matrix-aware inclusion logic so CI/builds only compile/run relevant tests for the current Qt configuration and platform.
- Prevents impossible test builds when required modules/features are absent.

### Risks
- Feature-gate drift: new tests may be added without correct guards, causing build failures on constrained platforms.
- Silent coverage gaps: disabled features/targets skip tests, potentially hiding regressions if CI matrix is narrow.
- Platform-condition complexity can lead to accidental exclusion/inclusion mismatches (especially cross-platform paths like WASM/UIKIT/WIN32).

### Study Notes
- To understand effective test coverage, cross-check this file against:
  - Qt configure feature set (`QT_FEATURE_*` values),
  - built module targets (`Qt::Network`, `Qt::Widgets`),
  - CI platform matrix.
- Each listed subdirectory is a distinct test unit; reviewing their own `CMakeLists.txt` reveals exact test binaries and finer-grained dependencies.

