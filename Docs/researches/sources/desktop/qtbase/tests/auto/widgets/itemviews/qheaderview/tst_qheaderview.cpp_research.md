# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qheaderview/tst_qheaderview.cpp

Source group: `group-016740-399798bb83ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qheaderview/.gitignore`
- **Purpose**: Keeps the built test binary `tst_qheaderview` out of source control for this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qheaderview`.
- **Dependencies**: Git ignore behavior only; no runtime/build impact.
- **Integration role**: Prevents local build artifacts from polluting commits during Qt test development.
- **Risks**: Minimal; if binary naming changes, stale artifacts may start showing up.
- **Study notes**: Confirms this folder is intended for local in-tree test binary builds.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qheaderview/BLACKLIST`
- **Purpose**: Marks known failing test cases by platform/environment.
- **Important symbols/config**:
  - Commented bug links: `QTBUG-87406`, `QTBUG-126493`.
  - Blacklisted test function: `[stretchAndRestoreLastSection]`.
  - Disabled on `android` and `ubuntu-24.04`.
- **Dependencies**: Qt test blacklist mechanism in CI/test runner.
- **Integration role**: Stabilizes CI by excluding known-problematic test/platform combinations while bugs remain open.
- **Risks**: Can hide regressions if blacklist is not revisited after bug fixes.
- **Study notes**: `stretchAndRestoreLastSection` is a fragile area and should be reviewed first when touching resize/stretch behavior.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qheaderview/CMakeLists.txt`
- **Purpose**: Defines build rules for the `tst_qheaderview` auto test.
- **Important symbols/config**:
  - Standalone-test bootstrap when not inside full Qt build.
  - `qt_internal_add_test(tst_qheaderview ...)`.
  - Links against both public and private Qt modules: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Qt6 build internals and private widget/gui/core APIs.
- **Integration role**: Registers this test into Qt’s test suite with access to internals needed for deep behavior validation.
- **Risks**: Private module linkage increases brittleness across internal refactors.
- **Study notes**: Private dependency is intentional because tests probe internal header/view behavior and memory-mode internals.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qheaderview/tst_qheaderview.cpp`
- **Purpose**: Comprehensive regression and behavior test suite for `QHeaderView` across geometry, ordering, visibility, sort indicator, persistence, model mutations, style interaction, and memory-mode behavior.
- **Important symbols/config**:
  - Test classes/helpers: `tst_QHeaderView`, `protected_QHeaderView`, `QtTestModel`, `SimpleModel`, `TestStyle`, `TestHeaderViewStyle`, `StatusTipHeaderView`.
  - Uses data-driven `QTest` patterns (`*_data()` + test methods) for combinatorial scenarios.
  - Includes private headers: `qheaderview_p.h`, `qapplication_p.h`.
  - Persistence/compat checks via `saveState()/restoreState()` and hardcoded `qt5SavedSate`.
  - Memory behavior checks via serialized-state size deltas (`TableViewWithBasicModel`).
- **Dependencies**:
  - Qt Widgets/View stack: `QHeaderView`, `QTableView`, `QTreeWidget`, models/proxies/delegates.
  - Qt Test runtime/UI simulation: `QTest`, `QSignalSpy`, mouse/key events, window exposure/focus waits.
  - Platform/runtime conditions (QNX skips, EGLFS skip, style and layout direction behavior).
- **Integration role**:
  - Guards against regressions in model/view coordination (insert/remove/move/layoutChanged/reset).
  - Verifies signal semantics (`sectionPressed`, `sectionClicked`, `sortIndicatorChanged`).
  - Enforces UX/geometry invariants (index mapping, size/offset bounds, hidden-section behavior).
  - Exercises compatibility and state portability across versions/configurations.
- **Risks**:
  - GUI timing/flakiness risk from `qWaitForWindowExposed`, focus/activation dependencies, and async layout updates.
  - Platform/style variance (DPI, style metrics, backend limitations) can cause nondeterministic failures.
  - Heavy use of private APIs and implicit internal-state assumptions may break on refactors.
  - Large monolithic file makes maintenance and failure triage harder.
- **Study notes**:
  - High-value clusters to study first: `stretchAndRestoreLastSection`, save/restore compatibility tests, model move/layoutChanged tests, low-memory vs normal-memory transitions.
  - Many historical bug regressions (`QTBUG*`) are encoded as targeted reproductions; use these as behavior contracts when changing header internals.
  - Test coverage emphasizes both correctness and “no crash/assert” resilience under invalid/boundary input.

