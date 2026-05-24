# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/CMakeLists.txt

Source group: `group-016751-4365bcdb4859`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/CMakeLists.txt`

### Purpose
Top-level CMake dispatcher for the `widgets/kernel` auto-test suite in Qt Base. It does not define targets directly; it includes test subdirectories that each contain their own test build logic.

### Important symbols / configuration
- `add_subdirectory(...)`: Registers individual test modules:
  - Always included: `qapplication`, layout tests (`qboxlayout`, `qformlayout`, `qgridlayout`, `qlayout`, `qstackedlayout`), widget behavior tests (`qwidget`, `qwidget_window`, etc.), and others.
- Platform gate:
  - `if(NOT APPLE) add_subdirectory(qgesturerecognizer) endif()`
  - Gesture recognizer test is excluded on Apple platforms.
- Feature gates:
  - `if(QT_FEATURE_shortcut) add_subdirectory(qshortcut) endif()`
  - `if(QT_FEATURE_action) add_subdirectory(qaction qactiongroup qwidgetaction) endif()`
  - These tests compile only when corresponding Qt features are enabled.

### Dependencies
- Depends on CMake and Qt’s feature-exported CMake variables (`QT_FEATURE_*`).
- Depends on each listed subdirectory existing and containing valid `CMakeLists.txt`.
- Implicitly tied to platform detection via `APPLE`.

### Integration role
- Acts as aggregation point for kernel-level widget tests under `tests/auto/widgets/kernel`.
- Ensures test coverage is feature- and platform-aware, avoiding invalid builds where features/platform support differ.

### Risks / maintenance concerns
- Drift risk if new kernel widget tests are added but not listed here.
- Conditional compilation can hide regressions:
  - Apple-specific gaps for `qgesturerecognizer`.
  - Feature-disabled builds skip shortcut/action test coverage.
- Renaming/removing subdirectories without updating this file causes CMake configure failures.

### Study notes
- To understand actual test behavior, inspect each subdirectory’s own `CMakeLists.txt` and test sources.
- For coverage analysis, compare enabled subdirectories across build matrices:
  - Apple vs non-Apple
  - `QT_FEATURE_shortcut` on/off
  - `QT_FEATURE_action` on/off

