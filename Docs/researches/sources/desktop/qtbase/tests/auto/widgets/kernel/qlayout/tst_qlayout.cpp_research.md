# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qlayout/tst_qlayout.cpp

Source group: `group-016763-b45520b2db64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qlayout/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qlayout` in this test directory.
- **Important symbols/config:** Single ignore entry `tst_qlayout`.
- **Dependencies:** None (git metadata only).
- **Integration role:** Keeps local test builds from polluting version control during Qt test runs.
- **Risks:** If build output name changes, ignore rule can become stale and artifacts may be committed accidentally.
- **Study notes:** Verify actual test artifact names for all generators/platforms if cleanup issues appear.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qlayout/CMakeLists.txt`
- **Purpose:** Defines build/test wiring for the `tst_qlayout` autotest.
- **Important symbols/config:**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps standalone mode with `Qt6BuildInternals` and `STANDALONE_TEST`.
- `file(GLOB_RECURSE ... baseline/*)` collects regression baseline data files.
- `qt_internal_add_test(tst_qlayout ...)` registers the test target.
- Linked libs: `Qt::Gui`, `Qt::TestPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies:** Qt internal test infra and private modules (`Qt::TestPrivate`, `Qt::WidgetsPrivate`), plus baseline testdata files.
- **Integration role:** Entry point for CI/buildsystem to compile and execute layout behavior regression tests.
- **Risks:** Recursive globbing can hide missing/renamed baseline files until runtime; private Qt libs make this tightly coupled to Qt internals.
- **Study notes:** Confirm baseline data completeness (especially `baseline/smartmaxsize`) when porting or bisecting failures.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qlayout/tst_qlayout.cpp`
- **Purpose:** Comprehensive regression/behavior test suite for `QLayout` sizing, geometry, parenting, margins, control types, widget removal, and size-constraint semantics (global + per-axis).
- **Important symbols/config:**
- `LayoutWithContent` (`QGridLayout` helper): deterministic content with min/max bounds; helpers to apply/clear size constraints and force `activate()`.
- `SizeHinterFrame`: controllable `sizeHint()` / `minimumSizeHint()` test double.
- `MyLayout`: minimal `QLayout` subclass to test invalidation and contents-margins reset behavior.
- `EventReceiver`: event filter capturing geometry on `QEvent::Show`.
- `tst_QLayout` slots include key coverage:
- `smartMaxSize()` regression-checks `qSmartMaxSize` against baseline file.
- `sizeConstraints()`, `checkVerticalSizeConstraint*`, `checkHorizontalSizeConstraint*` validate `SetFixedSize`, `SetMinimumSize`, `SetMaximumSize`, `SetMinAndMaxSize`, `SetDefaultConstraint`, `SetNoConstraint`.
- `removeWidget()` includes QTBUG-124151 inactive-layout child-removal scenario.
- Platform/style guards: `Q_OS_MACOS`, `Q_OS_ANDROID`, forced `Windows` style in `geometry()`.
- Uses private headers: `private/qlayoutengine_p.h`, `QtTest/private/qtesthelpers_p.h`.
- **Dependencies:** Qt Widgets/Test stack, Qt private APIs, baseline data file `baseline/smartmaxsize`, event loop (`processEvents`, window expose wait).
- **Integration role:** Protects layout engine behavior across regressions; acts as executable specification for size constraint contract and hidden-widget sizing semantics.
- **Risks:**
- Style/platform-dependent behavior may be brittle (Windows style assumption, macOS conditional path, Android skip).
- Timing-sensitive UI tests (`show()`, `processEvents()`, `qWaitForWindowExposed`) can be flaky on CI.
- Reliance on private APIs increases break risk during internal refactors.
- Baseline-driven assertions fail hard if data format/order changes.
- **Study notes:**
- Pay attention to distinction between `size`, `sizeHint`, `minimumSize`, `totalMinimumSize`, `totalSizeHint`.
- `SetDefaultConstraint` behavior differs for window vs non-window widgets; comments flag potential future semantic changes.
- Per-axis constraint tests intentionally combine with opposite-axis constraint to validate independence and interaction.

