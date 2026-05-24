# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsanchorlayout/tst_qgraphicsanchorlayout.cpp

Source group: `group-016716-c82db4b22c02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsanchorlayout/BLACKLIST`

- **Purpose**: Declares expected test exclusion(s) for this test target on specific environments.
- **Important configuration**:
  - `[layoutDirection]` section marks the `layoutDirection` test as blacklisted on `ubuntu-22.04`.
- **Dependencies**: Consumed by Qt test infrastructure (platform/CI test runner behavior), not by runtime product code.
- **Integration role**: Prevents known-failing/flaky platform-specific case from failing CI for this test suite.
- **Risks**:
  - Can mask real regressions if blacklist outlives underlying issue.
  - Granularity is coarse (platform-level), so all runs on that distro skip the case.
- **Study notes**:
  - Cross-check with `layoutDirection()` test logic in the cpp file to understand why Ubuntu 22.04 differs (timing, style backend, RTL geometry precision, etc.).

---

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsanchorlayout/CMakeLists.txt`

- **Purpose**: Builds the `tst_qgraphicsanchorlayout` auto-test target.
- **Important symbols/configuration**:
  - Standalone-test bootstrap when not building inside full Qt tree (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `qt_internal_add_test(tst_qgraphicsanchorlayout ...)`.
  - Links both public and private Qt modules: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**:
  - CMake >= 3.16 for standalone mode.
  - Qt internal/private APIs due to direct private-header usage in tests.
- **Integration role**: Wires the single source test file into Qt’s automated test matrix, including private-behavior verification.
- **Risks**:
  - Private module linkage increases churn risk when internals change.
  - Standalone path can diverge from in-tree behavior if build internals evolve.
- **Study notes**:
  - Private linkage is intentional because tests assert solver internals (`hasConflicts`, simplex usage).

---

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsanchorlayout/tst_qgraphicsanchorlayout.cpp`

- **Purpose**: Comprehensive behavioral/regression suite for `QGraphicsAnchorLayout`, validating geometry solving, size hints, spacing, conflict detection, simplification, RTL mirroring, and anchor lifecycle.
- **Important symbols/configuration**:
  - `tst_QGraphicsAnchorLayout` test class with many scenario-specific slots.
  - `hasSimplification` toggled by env var `QT_ANCHORLAYOUT_NO_SIMPLIFICATION` (inverted: simplification is considered enabled when var is empty).
  - Helper utilities:
    - `createItem(...)` creates configured `QGraphicsWidget` test nodes.
    - `setAnchor(...)` adds anchor + spacing.
    - `checkReverseDirection(...)` verifies LTR↔RTL mirrored geometry.
    - `layoutHasConflict(...)`, `usedSimplex(...)` use private API (`QGraphicsAnchorLayoutPrivate`).
  - Custom style fixture:
    - `CustomLayoutStyle` overrides `layoutSpacing` and `pixelMetric` to test style-driven defaults.
- **Dependencies**:
  - Qt Test (`QTest`, `QCOMPARE`, `QVERIFY`, `QTRY_COMPARE`, `QEXPECT_FAIL`, `QSKIP`).
  - Widgets/Graphics View stack (`QGraphicsWidget`, `QGraphicsAnchorLayout`, `QGraphicsScene/View`, `QGraphicsAnchor`).
  - Private header `qgraphicsanchorlayout_p.h` for internal-state assertions.
- **Integration role**:
  - Guards correctness of anchor solver across many graph topologies:
    - simple/center/semifloat/diagonal/parallel/snake/fair-distribution/proportional layouts,
    - spacing/global spacing/style defaults,
    - conflict and floating-item handling,
    - stability in ambiguous solutions,
    - lifecycle cases (deleting anchors/layout, hierarchy checks).
  - Acts as regression net for prior solver/simplification bugs.
- **Risks**:
  - Heavy reliance on exact geometry values can be sensitive to platform/style/timing differences (reflected by blacklist).
  - Private API assertions may break on internal refactors without public behavior changes.
  - Some tests branch on simplification availability, reducing deterministic coverage across configs.
- **Study notes**:
  - Core conceptual axis is **solver path**: simplified graph vs simplex fallback.
  - `createAmbiguousS60Layout()` + `stability()` are key for nondeterminism/ambiguity analysis.
  - `styleDefaults()` and `globalSpacing()` are key for understanding spacing precedence (anchor/layout/style).
  - `graphicsAnchorHandling()` documents ownership/lifetime expectations for public `QGraphicsAnchor` wrappers.

