# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguieventloop/CMakeLists.txt

Source group: `group-016200-3b7d24c7203e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguieventloop/CMakeLists.txt`

### Purpose
Defines the `tst_qguieventloop` Qt autotest target for GUI/kernel event loop behavior, using a shared test source from corelib (`qeventloop` test file).

### Important symbols / configuration
- Bootstrap guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up standalone test project metadata and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- Test target:
  - `qt_internal_add_test(tst_qguieventloop ...)`
  - `SOURCES`: `../../../corelib/kernel/qeventloop/tst_qeventloop.cpp`
- Conditional extensions:
  - `WIN32`: links `user32`.
  - `QT_FEATURE_glib`: adds compile define `HAVE_GLIB`.

### Dependencies
- Qt/private/public libs:
  - `Qt::CorePrivate`
  - `Qt::Gui`
  - `Qt::Network`
- Platform/system:
  - `user32` on Windows.
- Build tooling:
  - `Qt6BuildInternals` for standalone test mode.

### Integration role
- Lives under GUI test tree but reuses a corelib event loop test source, indicating cross-module validation of event loop behavior in a GUI-linked environment.
- Hooks into Qt’s internal test build system (`qt_internal_add_test`, `qt_internal_extend_target`).

### Risks / caveats
- Shared source via relative path can create maintenance coupling (changes in corelib test may affect GUI test unexpectedly).
- Behavior divergence by platform/features (`WIN32`, `QT_FEATURE_glib`) may hide regressions on untested configs.
- Use of `Qt::CorePrivate` implies sensitivity to internal API changes.

### Study notes
- Read `tst_qeventloop.cpp` to identify which cases are GUI-relevant vs generic core event loop checks.
- Track when `HAVE_GLIB` changes test code paths.
- Confirm CI matrix covers both GLib-enabled and non-GLib, plus Windows (`user32`) paths.

