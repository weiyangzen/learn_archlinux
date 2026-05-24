# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicswidget/tst_qgraphicswidget.cpp

Source group: `group-016734-08d538dc8645`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicswidget/.gitignore`
- **Purpose**: Keeps the test binary `tst_qgraphicswidget` out of version control.
- **Important symbols/config**: Single ignore entry: `tst_qgraphicswidget`.
- **Dependencies**: None.
- **Integration role**: Local build hygiene for this test directory.
- **Risks**:
  - If test executable name changes, stale artifacts may become tracked unless `.gitignore` is updated.
- **Study notes**:
  - Confirms this folder is meant to build/run a standalone QtTest binary.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicswidget/BLACKLIST`
- **Purpose**: Declares platform-specific expected exclusions for flaky/failing tests.
- **Important symbols/config**:
  - `[initStyleOption]` blacklisted on `android`, `b2qt` (with `QTBUG-100930` note).
  - `[updateFocusChainWhenChildDie]` blacklisted on `b2qt`, `qnx`.
- **Dependencies**: Qt test infrastructure that consumes blacklist metadata.
- **Integration role**: Stabilizes CI across platforms by disabling known-problem cases.
- **Risks**:
  - Blacklists can hide regressions if not periodically revalidated.
  - Bug reference may become stale after fix.
- **Study notes**:
  - Two tests are known platform-sensitive: style option state setup and focus-chain behavior after child deletion.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicswidget/CMakeLists.txt`
- **Purpose**: Build definition for the `tst_qgraphicswidget` auto-test.
- **Important symbols/config**:
  - Conditional standalone setup when not building full Qt (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `qt_internal_add_test(tst_qgraphicswidget ...)`.
  - Links private and public modules: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**:
  - Qt internal test macros and private APIs.
  - Source file: `tst_qgraphicswidget.cpp`.
- **Integration role**: Hooks this test into QtBase test build/runner.
- **Risks**:
  - Private module linkage means tighter coupling to Qt internals; breakage likely on internal refactors.
- **Study notes**:
  - This is explicitly an internal behavioral regression suite, not a strict public-API-only test.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicswidget/tst_qgraphicswidget.cpp`
- **Purpose**: Comprehensive behavioral/regression suite for `QGraphicsWidget` in Graphics View.
- **Important symbols/config**:
  - **Harness classes**:
    - `EventSpy`: event-filter counter utility.
    - `SubQGraphicsWidget`: exposes protected `QGraphicsWidget` methods for direct testing (`initStyleOption`, `focusNextPrevChild`, `itemChange`, `windowFrameSectionAt`, etc.).
    - `SizeHinter`: controllable `sizeHint()` provider.
  - **High-value test groups**:
    - Core defaults/state: `qgraphicswidget`, `boundingRect`, `geometry`, `width`, `height`, `resize`, `windowFlags`.
    - Focus and tab chain: `focusWidget*`, `setTabOrder*`, `verifyFocusChain`, `updateFocusChainWhenChildDie`, `tabFocus`, `QT_BUG_6544`, `QT_BUG_12056`.
    - Style/palette/font propagation: `initStyleOption`, `setStyle`, `palettePropagation`, many `fontPropagates*` and `fontPropagation*` tests.
    - Layout/size constraints: `layout`, `sizeHint`, `consistentPosSizeGeometry`, `setSizes`, `respectHFW`.
    - Mouse grab semantics: `explicitMouseGrabber`, `implicitMouseGrabber`, `popupMouseGrabber`, `doubleClickAfterExplicitMouseGrab`.
    - Paint/lifecycle/polish: `painterStateProtectionOnWindowFrame`, `polishEvent*`, `initialShow`, `autoFillBackground`.
    - Regression task tests: `task236127_*`, `task243004_*`, `task250119_*`, `QTBUG_45867_*`.
  - **Environment sensitivity**:
    - Uses `QGuiApplicationPrivate::platformIntegration()->hasCapability(WindowActivation)` gating.
    - Heavy use of `QGraphicsView` show/activate/focus and `QTest::qWaitForWindowExposed/Active`.
- **Dependencies**:
  - QtTest (`QTest`, `QSignalSpy`, `QTRY_*` macros).
  - Widgets/Graphics View stack (`QGraphicsScene`, `QGraphicsView`, `QGraphicsWidget`, layouts, style system, actions/shortcuts).
  - Private API include: `QtWidgets/private/qapplication_p.h`.
- **Integration role**:
  - Guards behavioral contracts across focus handling, style/font/palette propagation, geometry notifications, window/popup semantics, and historical crash regressions.
  - Acts as a regression net for internals that are easy to break during refactors.
- **Risks**:
  - UI timing and activation dependence can cause platform flakiness.
  - Cursor movement/global position assertions (`QCursor::setPos`) may fail in constrained/headless environments.
  - Private API usage (`qapplication_p.h`) increases maintenance burden with internal changes.
  - Large monolithic test file may obscure ownership and increase triage cost.
- **Study notes**:
  - Prioritize understanding focus-chain tests and mouse-grabber stack behavior; these encode subtle scene-level invariants.
  - Font/palette resolve-mask checks are critical for inheritance semantics.
  - The “task/QTBUG” slots map directly to historical crash/regression surfaces; useful starting points when debugging similar issues.

