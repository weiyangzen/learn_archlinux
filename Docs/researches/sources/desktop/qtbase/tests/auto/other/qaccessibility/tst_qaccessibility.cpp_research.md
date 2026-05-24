# Research: sources/desktop/qtbase/tests/auto/other/qaccessibility/tst_qaccessibility.cpp

Source group: `group-016436-070971fb59e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/qaccessibility/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qaccessibility` in this test directory.
- **Important config**: Single ignore entry, no wildcard behavior.
- **Dependencies**: Tied to local build artifact naming from `qt_internal_add_test(tst_qaccessibility ...)`.
- **Integration role**: Keeps generated test executable out of source control during local/CI builds.
- **Risks**: If target name changes, ignore rule may become stale and binaries could be accidentally tracked.
- **Study notes**: Verify naming consistency with `CMakeLists.txt` target names in neighboring test dirs.

## `sources/desktop/qtbase/tests/auto/other/qaccessibility/BLACKLIST`
- **Purpose**: Disables specific test(s) on problematic platforms.
- **Important config**: `[listTest]` is blacklisted on `wayland`.
- **Dependencies**: Qt test blacklist mechanism and test function naming (`listTest` in `tst_qaccessibility.cpp`).
- **Integration role**: Stabilizes CI by skipping a known failing/flaky platform/test combination.
- **Risks**: Can hide regressions on Wayland long-term if not revisited.
- **Study notes**: Trace historical bug/CI failure reason for `listTest`+Wayland and check if still needed.

## `sources/desktop/qtbase/tests/auto/other/qaccessibility/CMakeLists.txt`
- **Purpose**: Build definition for `tst_qaccessibility` auto-test.
- **Important symbols/configuration**:
  - Early return when `QT_FEATURE_accessibility` is off.
  - Standalone-test bootstrap via `Qt6BuildInternals` when not in full Qt build.
  - `qt_internal_add_test(tst_qaccessibility ...)` with sources:
    - `accessiblewidgets.h`
    - `tst_qaccessibility.cpp`
  - Private/internal libs linked: `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::TestPrivate`, `Qt::WidgetsPrivate`.
  - Platform-specific link additions:
    - Unix (non-Apple/Haiku/Integrity): `m`
    - Windows: `ole32`, `oleacc`, `oleaut32`, `uuid`
- **Dependencies**: Strong dependence on Qt private APIs and platform accessibility stacks (especially Windows COM/UIA).
- **Integration role**: Ensures the test builds with required private internals and native accessibility libraries.
- **Risks**: Private module linkage increases churn risk when internals change; platform conditionals can drift.
- **Study notes**: Compare with other accessibility tests for consistent feature-gating and platform link logic.

## `sources/desktop/qtbase/tests/auto/other/qaccessibility/accessiblewidgets.h`
- **Purpose**: Test-only widget/interface fixtures used by `tst_qaccessibility.cpp` to validate custom accessibility behavior.
- **Important symbols**:
  - `QtTestAccessibleWidget`: simple widget with object name setup.
  - `QtTestAccessibleWidgetIface` (`QAccessibleWidgetV2`): overrides help text; provides `ifaceFactory`.
  - `QtTestAccessibleWidgetSubclass`: verifies subclass/interface resolution.
  - `KFooButton`: `QPushButton` subclass for inherited accessibility behavior checks.
  - `CustomTextWidget` + `CustomTextWidgetIface`:
    - Implements `QAccessibleTextInterface`.
    - Explicit `interface_cast` for `TextInterface`.
    - Uses `QAccessible::Value` text as backing store.
    - Special offset handling (`-2` => cursor position) for before/at/after text boundary tests.
- **Dependencies**: Qt Widgets accessibility APIs, interface factory registration via `QAccessible::installFactory`.
- **Integration role**: Supplies deterministic custom interfaces to test factory lookup, subclass handling, and base text-boundary algorithm behavior.
- **Risks**:
  - `text(int startOffset, int endOffset)` uses `mid(startOffset, endOffset)` (length vs end-index semantics can be subtle in tests).
  - Returning `0` instead of `nullptr` is legacy style but functionally fine.
- **Study notes**: Useful reference for writing minimal custom `QAccessibleInterface` + `QAccessibleTextInterface` implementations.

## `sources/desktop/qtbase/tests/auto/other/qaccessibility/tst_qaccessibility.cpp`
- **Purpose**: Comprehensive regression/behavior test suite for Qt Widgets accessibility interfaces, events, states, text APIs, hierarchy navigation, table/list/tree semantics, and platform bridge behavior.
- **Important symbols/configuration**:
  - Core helpers:
    - `verifyChild(...)` and `verifyHierarchy(...)` for structural/geometry checks.
    - `state(QWidget*)` convenience wrapper.
    - `initAccessibility()` activates platform accessibility via `QPlatformAccessibility`.
  - Test harness class `tst_QAccessibility` with broad `private slots` coverage (events, widgets, actions, text interfaces, model/view, focus handling, locale, parent change, crash regression).
  - Data-driven tests (`*_data`) for text boundary and attribute behavior.
  - Custom interface fixtures:
    - `FocusChildTestAccessibleInterface`
    - `FocusChildTestAccessibleWidget`
    - `InvalidDataChangeSignalEmittingModel` (QTBUG-143781 no-segfault regression)
  - Conditional compilation:
    - `QT_CONFIG(shortcut)`, `QT_CONFIG(calendarwidget)`, `QT_CONFIG(dockwidget)`
    - OS-specific branches (`Q_OS_WIN`, `Q_OS_ANDROID`, `Q_OS_MACOS`, `Q_OS_UNIX`, `Q_OS_OHOS`)
  - Windows bridge block (`bridgeTest`) validates UIA/COM interoperability and text range behavior.
- **Dependencies**:
  - Public + private Qt APIs: `qguiapplication_p.h`, `qaccessiblecache_p.h`, widgets private headers, `qaccessiblebridgeutils_p.h`.
  - Qt test internals (`QTestAccessibility`, `qtesthelpers_p.h`) and event assertions.
  - Native Windows COM/UI Automation headers/libs for bridge validation.
- **Integration role**:
  - Acts as a high-scope guardrail for accessibility correctness across many widget types and model/view patterns.
  - Verifies event emission contracts (`NameChanged`, `StateChanged`, selection/cursor/text events, dialog start/end, role changes).
  - Protects against cache/ID regressions (`uniqueIdTest`) and crash regressions on invalid model signals.
- **Risks / fragility points**:
  - Heavy reliance on timing (`qWait`, `processEvents`) and focus activation can cause cross-platform flakiness.
  - Private API usage increases maintenance burden with Qt internals refactors.
  - Large monolithic file makes failures harder to localize and increases coupling between unrelated cases.
  - Platform skips/blacklists (e.g., Wayland list test externally blacklisted) may mask unresolved issues.
- **Study notes**:
  - Prioritize understanding helper patterns (`verifyChild`, `verifyHierarchy`, `QTestAccessibility` event checks) before individual test cases.
  - For debugging failures, classify by subsystem: event delivery, hierarchy geometry, text boundary logic, or platform bridge.
  - Bridge-specific failures on Windows should be triaged separately from generic Qt accessibility interface failures.

