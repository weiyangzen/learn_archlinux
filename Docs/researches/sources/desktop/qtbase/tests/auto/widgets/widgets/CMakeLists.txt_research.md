# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/CMakeLists.txt

Source group: `group-016789-80d8c2bf0dc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/CMakeLists.txt`

### Purpose
Top-level test aggregation CMake file for Qt Widgets auto-tests. It defines which widget test subdirectories are included in this test suite and gates some of them behind feature/platform conditions.

### Important Symbols / Configuration
- `add_subdirectory(...)`: Registers each widget-specific test target directory.
- `if(QT_FEATURE_private_tests)`: Enables tests that rely on Qt private APIs/internal behavior (`qabstractspinbox`, `qcombobox`, `qmainwindow`, `qtextedit`, `qtoolbar`).
- `if(QT_FEATURE_shortcut)`: Conditionally includes `qkeysequenceedit` tests.
- `if(NOT ANDROID)`: Excludes `qmdiarea` and `qmenubar` on Android, with bug references:
  - `QTBUG-87420` (`qmdiarea`)
  - `QTBUG-87421` (`qmenubar`)
- `if(QT_FEATURE_opengl)`: Conditionally includes `qopenglwidget`.
- `add_subdirectory(qrhiwidget)`: Always included here (not feature-gated in this file).

### Dependencies
- CMake build system and parent test infrastructure.
- Presence of each listed subdirectory with valid `CMakeLists.txt`.
- Qt feature configuration variables (`QT_FEATURE_*`) resolved by Qt’s configure/build system.
- Platform variable `ANDROID`.

### Integration Role
Acts as the suite orchestrator for `tests/auto/widgets/widgets`: it composes the full set of widget test modules and ensures build/test matrix correctness across feature flags and platforms.

### Risks / Maintenance Concerns
- Feature drift: if Qt feature flags change, this gate logic may become stale.
- Platform condition mismatch: Android exclusions are tied to specific bug IDs; once fixed, these conditions may need revisiting.
- Inconsistent coverage: unconditional inclusion of some tests (e.g., `qrhiwidget`) assumes broader availability than feature-gated peers.
- Fragility from missing subdirs/renames: any directory rename requires synchronized update here.

### Study Notes
- Use this file first to understand widget test coverage boundaries before inspecting individual test dirs.
- Pay attention to conditional blocks; they explain why CI coverage differs by build config/platform.
- Bug comments provide historical rationale and likely revalidation points for future cleanup.

