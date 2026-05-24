# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguichronotimer/CMakeLists.txt

Source group: `group-016198-e9b266a96826`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguichronotimer/CMakeLists.txt`

### Purpose
Defines Qt autotest targets for GUI-side chrono timer testing by reusing the core chrono timer test source and compiling it with GUI/private test linkage and test-specific preprocessor aliases.

### Important symbols / configuration
- `addGuiChronoTimerTest(test)`:
  - Local helper CMake function wrapping `qt_internal_add_test(...)`.
  - Always uses source: `../../../corelib/kernel/qchronotimer/tst_qchronotimer.cpp`.
  - Links: `Qt::CorePrivate`, `Qt::Gui`, `Qt::TestPrivate`.
- Standalone gating:
  - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it bootstraps a standalone test project:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qguichronotimer LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Targets:
  - `tst_qguichronotimer` with define alias:
    - `tst_QChronoTimer=tst_QGuiChronoTimer`
  - Conditional variant when `QT_FEATURE_glib AND UNIX`:
    - `tst_qguichronotimer_no_glib`
    - Defines: `DISABLE_GLIB` and `tst_QChronoTimer=tst_QGuiChronoTimer_no_glib`

### Dependencies
- Qt internal CMake APIs:
  - `qt_internal_add_test`
  - `qt_internal_extend_target`
- Qt modules/private libs:
  - `Qt::CorePrivate`, `Qt::Gui`, `Qt::TestPrivate`
- Optional environment dependency:
  - GLib feature availability (`QT_FEATURE_glib`) on UNIX to build no-GLib variant.

### Integration role
- Bridges a core test implementation into GUI test coverage without duplicating test code.
- Produces two runtime configurations (with and without GLib event loop integration) to validate behavior across backend/event-dispatch differences.
- Uses class-name macro remapping so one source file can define distinct test classes per target.

### Risks / maintenance concerns
- Heavy reliance on private Qt libs/APIs (`CorePrivate`, `TestPrivate`) increases churn risk with internal refactors.
- Relative source path coupling (`../../../...`) is brittle if test tree layout changes.
- Macro aliasing (`tst_QChronoTimer=...`) can obscure symbol identity and complicate debugging if class-name assumptions change.
- Conditional no-GLib coverage only exists on `UNIX` + feature-enabled builds, leaving matrix gaps on other platforms/configs.

### Study notes
- Compare with `corelib/kernel/qchronotimer` test CMake to understand how shared source is specialized per module.
- Inspect `tst_qchronotimer.cpp` for `DISABLE_GLIB` and `tst_QChronoTimer` macro usage patterns; this file’s behavior depends on those compile-time hooks.
- Verify how CI selects/executes both targets to ensure no-GLib variant actually contributes coverage.

