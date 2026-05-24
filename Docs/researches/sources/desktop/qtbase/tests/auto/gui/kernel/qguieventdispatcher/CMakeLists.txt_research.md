# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguieventdispatcher/CMakeLists.txt

Source group: `group-016199-8586931a5381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguieventdispatcher/BLACKLIST`

- **Purpose**: No blacklist entries are defined; this file currently does not suppress/disable any test cases for this test directory.
- **Important symbols/config**: None present (empty file).
- **Dependencies**: None directly.
- **Integration role**: Acts as the conventional place where flaky/platform-broken test exclusions would be declared, but currently contributes no behavior.
- **Risks**: If known platform-specific failures exist but are not documented here, CI noise/regressions may appear without a local hint.
- **Study notes**: Treat as intentionally empty unless broader Qt test infrastructure injects blacklist logic externally.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguieventdispatcher/CMakeLists.txt`

- **Purpose**: Defines and configures GUI event dispatcher autotests, reusing corelib dispatcher test source while linking against `Qt::Gui`.
- **Important symbols/configuration**:
  - `test_names` starts with `tst_qguieventdispatcher`.
  - Conditionally appends `tst_qguieventdispatcher_no_glib` when `QT_FEATURE_glib AND UNIX`.
  - `qt_internal_add_test(... NO_BATCH ...)` creates each test target from `../../../corelib/kernel/qeventdispatcher/tst_qeventdispatcher.cpp`.
  - Global test defines: `QTEST_THROW_ON_FAIL`, `QTEST_THROW_ON_SKIP`.
  - Target-specific rename define: `tst_QEventDispatcher=<target_name>` to avoid symbol/name collisions while reusing the same source.
  - Optional no-glib variant adds `DISABLE_GLIB`.
- **Dependencies**:
  - Build-system: CMake (min 3.16 only in standalone mode), `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Runtime/link: `Qt::Gui`.
  - Feature/platform gates: `QT_FEATURE_glib`, `UNIX`.
- **Integration role**:
  - Bridges core event dispatcher test logic into the GUI/kernel test suite.
  - Produces two behavioral variants (default and glib-disabled) on supported platforms, improving coverage of dispatcher backends.
- **Risks**:
  - Path-coupling risk: source is referenced via relative path into `corelib`; refactors can silently break this test.
  - Variant guard inconsistency: conditional checks `TARGET tst_qeventdispatcher_no_glib`, but created target name is `tst_qguieventdispatcher_no_glib`; this likely prevents extension block from running (missing `DISABLE_GLIB` and rename define for that variant).
  - `NO_BATCH` may increase CI time/cost.
- **Study notes**:
  - Verify whether the `if (TARGET ...)` name mismatch is intentional or a typo.
  - Confirm how `tst_QEventDispatcher` macro is used inside shared `tst_qeventdispatcher.cpp` to understand naming/isolation mechanics.


