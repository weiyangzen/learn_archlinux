# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/tst_qgraphicsscene.cpp

Source group: `group-016729-7c048ffc3025`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/.gitignore`
- **Purpose:** Ignore the built test binary `tst_qgraphicsscene` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qgraphicsscene`.
- **Dependencies:** None.
- **Integration role:** Keeps local build artifacts out of source control for this auto-test target.
- **Risks:** Minimal; name drift risk if binary naming changes.
- **Study notes:** Standard per-test `.gitignore` pattern in Qt test trees.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/Ash_European.jpg`
- **Purpose:** JPEG test asset used by graphics-scene image/pixmap-related tests.
- **Important symbols/config:** Binary JPEG payload (not source code).
- **Dependencies:** Loaded via Qt resource system (`:/Ash_European.jpg`).
- **Integration role:** Supports `addPixmap()` and `exposedRect()` style tests in `tst_qgraphicsscene.cpp`.
- **Risks:** Binary asset corruption or unintended replacement can silently break visual/geometry expectations.
- **Study notes:** Treat as golden input; updates should be intentional and validated against affected tests.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/BLACKLIST`
- **Purpose:** Declares known platform exclusion for a test scope.
- **Important symbols/config:** Section `[isActive]` with `wayland` exclusion.
- **Dependencies:** Qt test blacklist mechanism.
- **Integration role:** Prevents `isActive` test from running on Wayland where behavior is known incompatible/unstable.
- **Risks:** Can hide regressions if kept longer than needed; needs periodic reevaluation.
- **Study notes:** This maps directly to the `isActive()` slot in the test source.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/CMakeLists.txt`
- **Purpose:** Build definition for `tst_qgraphicsscene` and its test data.
- **Important symbols/config:**
  - `qt_internal_add_test(tst_qgraphicsscene ...)`
  - `LOWDPI`, `QT_NO_CAST_TO_ASCII`
  - Large `TESTDATA` list of render baselines (`testData/render/*.png`) + `Ash_European.jpg`
  - `BUILTIN_TESTDATA`
  - Windows extension links `user32`
- **Dependencies:**
  - Public/private Qt libs: `Qt::Gui`, `Qt::Widgets`, `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::WidgetsPrivate`
  - Standalone test bootstrap via `Qt6BuildInternals` when out-of-tree.
- **Integration role:** Wires data-driven visual regression suite and private-API-dependent behavior tests into QtBase CI.
- **Risks:** Private library dependency makes tests sensitive to internals; visual baseline files must stay in sync with render expectations.
- **Study notes:** `BUILTIN_TESTDATA` + explicit `TESTDATA` is central for reproducible image-comparison tests.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/images.qrc`
- **Purpose:** Resource collection for embedding local test image asset(s).
- **Important symbols/config:** Single `<file>Ash_European.jpg</file>` in default `qresource`.
- **Dependencies:** Qt Resource Compiler (RCC), consumed by runtime `:/...` paths.
- **Integration role:** Makes the JPEG reliably available regardless of working directory during test runs.
- **Risks:** If asset path/name changes without qrc update, pixmap tests fail at runtime (`QPixmap` null).
- **Study notes:** Small, targeted qrc; only one image is embedded.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/tst_qgraphicsscene.cpp`
- **Purpose:** Comprehensive automated regression/behavior test suite for `QGraphicsScene` and scene/view/item interactions.
- **Important symbols/config:**
  - Test class: `tst_QGraphicsScene` with many slots covering geometry queries, indexing, event routing, focus, selection, rendering, drag-drop, caching, style, activation, and historical bug regressions.
  - Helpers:
    - `HoverItem`, `EventSpy`, `EventTester`, `DndTester`, `CustomView`, `FocusWidget`, `ChangedListener`, etc.
    - `itemAt()` helper for top-item hit checks.
  - Platform gating:
    - `Q_CHECK_PAINTEVENTS` on Windows desktop-session availability.
    - Multiple `QSKIP` conditions (Android/EGLFS/window activation capability).
    - Wayland-specific skip externally via `BLACKLIST`.
  - Data-driven tests: `*_data()` tables (notably `render_data`) with golden-image comparison and 95% similarity threshold.
  - Private API usage: includes `qgraphicsscene_p.h`, `qgraphicssceneindex_p.h`, `qinputmethod_p.h`, `qapplication_p.h`.
- **Dependencies:**
  - Core Qt modules (`Widgets`, `Gui`, `Core`, `TestLib`) and private headers.
  - Shared test helper headers: `pathcompare.h`, `platforminputcontext.h`.
  - Embedded + filesystem test assets (`:/Ash_European.jpg`, `testData/render/*.png`).
- **Integration role:** Acts as a high-value guardrail for scene graph correctness, event semantics, focus/activation behavior, and regressions tied to prior QTBUG/task IDs.
- **Risks:**
  - **Flakiness risk:** Timing/event-loop sensitivity (`QTRY_*`, window exposure/activation, mouse/touch synthesis).
  - **Platform variance:** Different compositor/input/backends can alter focus/activation/render behavior.
  - **Visual tolerance drift:** 95% threshold may hide subtle regressions or fail on rendering backend changes.
  - **Internal coupling:** Private headers make test behavior sensitive to internal refactors.
- **Study notes:**
  - Read by functional clusters: querying/indexing → events/propagation → focus/tab chain → rendering/caching → bug-specific regressions.
  - Historical bug slots (`task...`, `taskQTBUG...`) are useful entry points for understanding fragile engine paths.
  - `cleanup()` hard-resets input method test context and enforces no leaked top-level widgets; this is critical for suite isolation.

