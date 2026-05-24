# Research: sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/tst_qstylesheetstyle.cpp

Source group: `group-016782-fccca139879a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qstylesheetstyle` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qstylesheetstyle`.
- **Dependencies:** Depends on local build artifacts naming convention.
- **Integration role:** Keeps repo clean when building this autotest out-of-source/in-source.
- **Risks:** If binary name changes, stale artifacts may be tracked unless ignore list is updated.
- **Study notes:** Minimal file; mainly confirms expected test target name.

## `sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/BLACKLIST`
- **Purpose:** Declares platform/CI exclusions for known-fragile or known-bug test cases.
- **Important symbols/config:** Test-case blocks like `[widgetStylePropagation]`, `[focusColors]`, with qualifiers (`macos`, `ci b2qt 32bit`) and bug references (e.g., `QTBUG-75786`, `QTBUG-21468`).
- **Dependencies:** Qt test blacklist mechanism; CI labels/environment naming.
- **Integration role:** Stabilizes CI by suppressing expected failures on specific environments.
- **Risks:** Can mask regressions if entries persist after fixes; duplicate entry for `task232085_spinBoxLineEditBg` (osx + ci b2qt 32bit) requires maintenance discipline.
- **Study notes:** Cross-check blacklist entries against active QTBUG status during triage.

## `sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/CMakeLists.txt`
- **Purpose:** Defines build/test target `tst_qstylesheetstyle`.
- **Important symbols/config:**
  - Standalone-test bootstrap guard (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).
  - `qt_internal_add_test(tst_qstylesheetstyle ...)`.
  - Links both public/private modules: `Qt::GuiPrivate`, `Qt::WidgetsPrivate`, `Qt::TestPrivate`.
  - Test data: `images/testimage.png`, `images/testimage@2x.png`, `BUILTIN_TESTDATA`.
- **Dependencies:** Qt internal CMake APIs and private test infrastructure.
- **Integration role:** Registers the autotest in QtBase’s test matrix with embedded runtime assets.
- **Risks:** Private module linkage makes this test sensitive to internal API churn.
- **Study notes:** `resources.qrc` exists but build uses `TESTDATA/BUILTIN_TESTDATA`; verify runtime lookup assumptions when modifying resource handling.

## `sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/resources.qrc`
- **Purpose:** Qt resource collection listing two image assets.
- **Important symbols/config:** `<file>images/testimage.png</file>`, `<file>images/testimage@2x.png</file>`.
- **Dependencies:** Qt RCC resource system.
- **Integration role:** Documents resource namespace (`:/images/...`) used by stylesheet image tests (notably HiDPI behavior).
- **Risks:** If CMake embedding strategy changes, this file can drift into partial redundancy.
- **Study notes:** Ensure resource path conventions stay consistent with `highdpiImages()` URL usage.

## `sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/tst_qstylesheetstyle.cpp`
- **Purpose:** Comprehensive regression/behavior test suite for Qt Widgets stylesheet engine (`QStyleSheetStyle`) and style propagation semantics.
- **Important symbols/config:**
  - Test class: `tst_QStyleSheetStyle` with many slots covering app/widget/window stylesheet interactions, repolish/unpolish, palette/font propagation, pseudo states, dynamic properties, enum selectors, tooltip styling, icon sizing, high-DPI images, and crash regressions (multiple `QTBUG_*` cases).
  - Internal/private API reliance: `#include <private/qstylesheetstyle_p.h>`, `qhighdpiscaling_p.h`, `qapplication_p.h`.
  - Helper accessors/macros: `COLOR`, `BACKGROUND`, `FONTSIZE`, `testForColors(...)`.
  - Utility fixtures: `TestDialog`, `ButtonDialog`, custom `ProxyStyle`, `ApplicationStyleSetter`.
  - State control: `init()` resets app stylesheet and `Qt::AA_UseStyleSheetPropagationInWidgetStyles`; `cleanup()` asserts no leaked top-level widgets.
- **Dependencies:**
  - Heavy Qt Widgets/Gui/Test stack, platform behavior, active window/focus/mouse simulation (`QTest::mouseMove`, `qWaitForWindowActive/Exposed`).
  - Style backend availability from `QStyleFactory::keys()` (Windows/Fusion/macOS differences).
  - Pixel rendering checks (`QImage` comparisons) and color tolerance heuristics.
- **Integration role:** Acts as a high-surface-area guardrail for stylesheet correctness and lifetime management across Qt’s style system and private proxy style wrapping.
- **Risks:**
  - **Flakiness/platform variance:** Many tests depend on focus/hover timing, anti-aliasing, color depth, and style-specific geometry.
  - **Private API coupling:** Internal class/behavior changes can break tests without public API regressions.
  - **Global state sensitivity:** Extensive use of global app stylesheet/style requires strict cleanup; leaks can cascade failures.
  - **Pixel-diff fragility:** Rendering thresholds and style differences can cause intermittent failures.
- **Study notes:**
  - Read by thematic clusters: propagation (`palettePropagation`, `fontPropagation`, `widgetStylePropagation`), style ownership/lifetime (`widgetStyle`, `appStyle`, `numinstances`), rendering/pseudo states (`focusColors`, `hoverColors`, `complexWidgetFocus`), and bug regressions (`QTBUG*` slots).
  - Pay attention to explicit skips/`QEXPECT_FAIL` and blacklist alignment; they encode known limitations and expected instability zones.


