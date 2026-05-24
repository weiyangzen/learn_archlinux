# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsview/tst_qgraphicsview.cpp

Source group: `group-016733-80041b81f6e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsview/.gitignore`
- **Purpose**: ignores the built test binary `tst_qgraphicsview`.
- **Important symbols/config**: single entry `tst_qgraphicsview`.
- **Dependencies**: none.
- **Integration role**: keeps test build artifacts out of source control for this test dir.
- **Risks**: if test binary name changes, stale artifacts may be tracked unless ignore is updated.
- **Study notes**: trivial file; mainly confirms expected test target name.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsview/BLACKLIST`
- **Purpose**: marks known failing/unstable test cases by platform.
- **Important symbols/config**: sectioned by test function name (`[cursor2]`, `[resizeAnchor]`, etc.), with platform tags (`android`, `osx`, `rhel`) and bug references like `QTBUG-87397`.
- **Dependencies**: Qt test runner’s blacklist mechanism.
- **Integration role**: allows CI signal on stable coverage while documenting expected failures.
- **Risks**: blacklist drift (fixed bugs staying blacklisted), under-testing on Android, possible hidden regressions.
- **Study notes**: prioritize reviewing Android-skipped graphicsview behaviors (mapping/update/focus/scroll cases).

### FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsview/CMakeLists.txt`
- **Purpose**: defines and links the `tst_qgraphicsview` auto-test target.
- **Important symbols/config**: `qt_internal_add_test(tst_qgraphicsview ...)`, `QT_NO_CAST_TO_ASCII` define, conditional OpenGL linkage via `qt_internal_extend_target(... CONDITION QT_FEATURE_opengl)`.
- **Dependencies**: `Qt::CorePrivate`, `Gui/GuiPrivate`, `TestPrivate`, `Widgets/WidgetsPrivate`; optional `OpenGL` + `OpenGLWidgets`.
- **Integration role**: wires this test into Qt’s internal test infrastructure and standalone mode fallback.
- **Risks**: reliance on private Qt libs makes test sensitive to internal API churn; OpenGL branch can diverge from non-GL behavior.
- **Study notes**: confirms this is an internal-behavior-heavy test, not just public API smoke coverage.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsview/tst_qgraphicsview.cpp`
- **Purpose**: comprehensive behavioral/regression suite for `QGraphicsView` interaction with scene, input, transforms, painting, update regions, scrollbars, and historical bug fixes.
- **Important symbols/config**:
  - Helpers: `sendMousePress/Move/Release`, `isPlatformEGLFS`, `COMPARE_REGIONS`.
  - Utility classes: `EventSpy`, `CustomView`, `TestItem`, `CountPaintItem`, `LodItem`, `RenderTester`, and many local test-specific subclasses.
  - Internal/private API use under guards: `QGraphicsScenePrivate`, `QGraphicsViewPrivate`, `qt_widget_private`, `QT_BUILD_INTERNAL`.
  - Data-driven stress suites: especially `scrollBarRanges_addTestData()` matrix (style/policy/transform/frame combinations).
  - Platform/capability guards: skips for EGLFS, Wayland, missing window activation/OpenGL.
- **Dependencies**:
  - Core Qt test stack: `QTest`, `QSignalSpy`, widgets/gui modules.
  - Private/internal headers: `qgraphicsscene_p.h`, `qgraphicsview_p.h`, input method internals, platform integration internals.
  - Optional OpenGL viewport path via `QOpenGLWidget`.
- **Integration role**:
  - Acts as regression firewall for graphics view semantics (event forwarding, item picking order, mapping precision, update clipping, focus/input method lifecycle, scroll behavior, embedded view focus, optimization flags).
  - Encodes cross-style and cross-policy scrollbar math expectations.
- **Risks**:
  - High flakiness potential from timing/event-loop sequencing (`QTRY_*`, waits, activation dependence).
  - Platform variance is significant; many skips/blacklisted tests indicate unstable portability edges.
  - Private API coupling can break tests during internal refactors even when public behavior is unchanged.
  - Massive table-driven expectations are hard to maintain and easy to desync with style/pixel metric changes.
- **Study notes**:
  - Read in passes by concern: construction/state, geometry mapping (`mapTo/FromScene*`), selection/hit-tests (`items*`, `itemAt*`), repaint/update logic (`viewportUpdateMode`, `update*`, `exposeRegion`), then legacy `task*/QTBUG_*` regressions.
  - For debugging failures, first classify as platform capability issue vs. real behavior regression.
  - `scrollBarRanges_*` and update-region tests are the most logic-dense and likely to expose off-by-one/metric regressions.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsview/tst_qgraphicsview.h`
- **Purpose**: shared data structs for scrollbar range expectation modeling in tests.
- **Important symbols/config**:
  - `ExpectedValueDescription { value, scrollBarExtentsToAdd, spacingsToAdd }`
  - `ScrollBarCount { left, top, right, bottom }`
- **Dependencies**: used by `scrollBarRanges_data()`/`scrollBarRanges()` in the `.cpp`.
- **Integration role**: abstracts style-dependent scrollbar extent/spacing math so test vectors remain readable.
- **Risks**: semantic misuse can silently produce wrong expected values across styles.
- **Study notes**: understand these structs before interpreting the large `scrollBarRanges_addTestData()` matrix.

