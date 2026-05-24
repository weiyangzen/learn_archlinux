# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguitimer/CMakeLists.txt

Source group: `group-016202-c94dd3c8c723`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguitimer/CMakeLists.txt`

**Purpose**
- Defines GUI-context variants of the `QTimer` autotest by reusing the corelib test source and rebinding symbols via preprocessor defines.
- Supports both in-tree Qt builds and standalone test builds.

**Important symbols / configuration**
- Standalone guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Helper function:
  - `addGuiTimerTest(test)` wraps `qt_internal_add_test(...)` to avoid duplication.
  - Shared source: `../../../corelib/kernel/qtimer/tst_qtimer.cpp`.
- Main target:
  - `addGuiTimerTest(tst_qguitimer)`.
  - `qt_internal_extend_target(... DEFINES tst_QTimer=tst_QGuiTimer)` renames the test class expected by reused source.
- Optional non-GLib variant:
  - Enabled only when `QT_FEATURE_glib AND UNIX`.
  - Adds `tst_qguitimer_no_glib` with defines:
    - `DISABLE_GLIB`
    - `tst_QTimer=tst_QGuiTimer_no_glib`.

**Dependencies**
- Build tooling: `Qt6BuildInternals` (standalone mode).
- Linked libs for each test target:
  - `Qt::CorePrivate`
  - `Qt::Gui`
  - `Qt::TestPrivate`.
- Platform/feature condition: `UNIX` + `QT_FEATURE_glib` for the extra variant.

**Integration role**
- Bridges core timer test logic into GUI test suite without duplicating test code.
- Validates behavior under default event dispatcher and explicitly without GLib integration (on eligible Unix builds).

**Risks / caveats**
- Relative source path to corelib test is brittle to directory moves.
- Macro-based class renaming (`tst_QTimer=...`) is easy to break if upstream test class naming changes.
- Uses private Qt libs, so internal API churn can break build/tests.
- Feature-gated variant may hide regressions on non-Unix or non-GLib configurations.

**Study notes**
- Cross-read reused source: `corelib/kernel/qtimer/tst_qtimer.cpp` to understand what behavior is being revalidated in GUI context.
- Track `DISABLE_GLIB` handling in test code to see which codepaths differ.
- Compare this pattern with other Qt “reuse test source + redefine class name” CMake test setups for consistency.

