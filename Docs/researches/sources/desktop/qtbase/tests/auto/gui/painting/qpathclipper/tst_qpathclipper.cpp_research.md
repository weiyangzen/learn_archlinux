# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpathclipper/tst_qpathclipper.cpp

Source group: `group-016251-7df3ec65022b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpathclipper/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qpathclipper` in this test directory.
- **Important config:** Single ignore entry, no patterns/wildcards.
- **Dependencies:** Build system output naming must match `tst_qpathclipper`.
- **Integration role:** Keeps local build artifacts out of version control for this test target.
- **Risks:** If binary naming changes, stale artifacts may stop being ignored.
- **Study notes:** Minimal file; mainly confirms expected test executable name.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpathclipper/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qpathclipper` auto-test target.
- **Important symbols/config:**
  - Guard for standalone test builds (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).
  - Early return when `QT_FEATURE_private_tests` is disabled.
  - `qt_internal_add_test(tst_qpathclipper ...)` with sources `paths.cpp`, `paths.h`, `tst_qpathclipper.cpp`.
  - Links `Qt::Gui` and `Qt::GuiPrivate`.
  - On Unix (non-Apple, non-Haiku, non-Integrity), links math library `m`.
- **Dependencies:** Qt internal build macros, QtGui private API availability.
- **Integration role:** Enables test compilation inside Qt’s internal/private test framework.
- **Risks:** Private API coupling (`Qt::GuiPrivate`) can break on internal refactors; platform-conditional linker differences may hide issues.
- **Study notes:** This test intentionally targets internals (`qpathclipper_p.h`), so it is not a public API stability signal.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpathclipper/pathcompare.h`
- **Purpose:** Provides tolerant path comparison utilities for geometric test assertions.
- **Important symbols/config:**
  - `precision = 8`, `epsilon = 1e-8`.
  - `fuzzyIsZero`, `fuzzyCompare` for relative/absolute float tolerance.
  - `isClosed` checks first/last element equivalence.
  - `comparePaths` compares shape equivalence independent of start index and traversal direction.
- **Dependencies:** `QPainterPath`, `QPointF`, Qt math helpers (`qPow`, `qAbs`, `qMax`).
- **Integration role:** Central assertion helper used by tests to avoid strict element-order dependence.
- **Risks:** O(n²) matching per candidate rotation; tolerance choice may reject valid near-equal paths or accept marginally different ones.
- **Study notes:** Comparison is element-sequence based, not area/topology based; path segmentation differences can still fail.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpathclipper/paths.cpp`
- **Purpose:** Supplies a large corpus of deterministic `QPainterPath` fixtures used across clipping/intersection tests.
- **Important symbols/config:**
  - Dozens of `Paths::...()` factories: primitives (`rect*`, `triangle*`), curves (`bezier*`, `simpleCurve*`), compound/hole/fill-rule cases (`windingFill`, `oddEvenFill`, `squareWithHole`, `circleWithHole`), and complex stress shapes (`deer`, `fire`, `lips`, `random*`).
  - `node()` builds rounded-rect + connector ellipses for intersection edge cases.
  - Fill-rule-sensitive fixtures explicitly set `Qt::WindingFill` / `Qt::OddEvenFill`.
- **Dependencies:** `QPainterPath`, `QRectF`, `Qt::RelativeSize`, fill rules, transforms applied later by tests.
- **Integration role:** Shared geometric test data backbone for boolean ops, containment, and intersection regression coverage.
- **Risks:** Large hardcoded coordinate sets are hard to audit; subtle numeric/path-order changes can impact expected behavior and platform precision sensitivity.
- **Study notes:** Shapes are intentionally diverse and include pathological geometry to exercise clipping robustness.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpathclipper/paths.h`
- **Purpose:** Declares the path-fixture factory API in namespace `Paths`.
- **Important symbols/config:** Function declarations mirror `paths.cpp` fixture set; no classes/state.
- **Dependencies:** `QPainterPath`.
- **Integration role:** Shared contract between test implementation and fixture definitions.
- **Risks:** Declaration/definition drift if new fixtures are added in one file only.
- **Study notes:** Namespace-only design keeps fixture usage simple and side-effect free.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpathclipper/tst_qpathclipper.cpp`
- **Purpose:** Comprehensive QtTest suite for `QPathClipper`, `QPainterPath` boolean ops/intersections, and regressions from historical bugs/tasks.
- **Important symbols/config:**
  - Includes private header `private/qpathclipper_p.h` and helper headers `paths.h`, `pathcompare.h`.
  - Test class `tst_QPathClipper` with data-driven and scenario tests.
  - `initTestCase()` loads all fixtures then recenters each path at origin via `QTransform`.
  - `clip_data()` defines canonical expected outputs (`samplePath*`) for `BoolAnd/BoolOr`.
  - `clip()` uses `QPathCompare::comparePaths`; skips when `qreal != double`.
  - `clipTest()` probabilistic validation: random points sampled away from edges using rasterized guard image, then compares `contains` logic against clip op truth table.
  - `clip2()/clip3()` broad pairwise fixture sweeps (full vs reduced subset for float compatibility).
  - `testIntersections1..9` covers many overlap/containment boundary cases.
  - `testWingedEdge()` validates `QWingedEdge` traversal semantics (`TraversalStatus`, direction/traversal flips, loop lengths).
  - Regression cases: `task204301`, `task209056`, `task251909`, `qtbug3778`, `qtbug60024`.
- **Dependencies:** QtTest, QtGui path primitives, Qt random generator, Qt private clipping internals (`QPathClipper`, `QWingedEdge`, `QPathEdge`), qScopeGuard.
- **Integration role:** Acts as regression and correctness gate for Qt path clipping/intersection internals across geometric edge cases and historical failures.
- **Risks:**
  - Precision/platform sensitivity (explicit skips for non-double `qreal`).
  - Randomized point sampling can create rare nondeterminism despite anti-edge filtering.
  - Heavy reliance on private internals may require updates during internal algorithm changes.
  - Very large polygon regression inputs increase maintenance/debug complexity.
- **Study notes:** Best file for understanding expected clipping semantics and known failure modes; `testWingedEdge` is key for internal topology traversal behavior.

