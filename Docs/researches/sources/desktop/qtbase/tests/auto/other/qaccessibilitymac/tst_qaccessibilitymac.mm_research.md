# Research: sources/desktop/qtbase/tests/auto/other/qaccessibilitymac/tst_qaccessibilitymac.mm

Source group: `group-016438-48d0be626f9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/qaccessibilitymac/CMakeLists.txt`

- **Purpose:** Defines the `tst_qaccessibilitymac` auto-test target for macOS accessibility behavior in Qt Widgets/Gui.
- **Important configuration/symbols:**
  - Bootstraps standalone test mode when not building as part of full Qt (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).
  - Hard gate on `APPLE`; non-mac platforms return early.
  - `qt_internal_add_test(tst_qaccessibilitymac)` with source `tst_qaccessibilitymac.mm`.
  - Links `Qt::Gui`, `Qt::Widgets`, and macOS framework variables `${FWAppKit}`, `${FWApplicationServices}`, `${FWSecurity}`.
- **Dependencies:** Qt6 build internals (`STANDALONE_TEST`) plus Apple accessibility/AppKit-related frameworks resolved by Qt build system.
- **Integration role:** Registers this test into Qt’s internal auto-test suite only where macOS AX APIs are meaningful.
- **Risks:** If framework variables are not correctly provided upstream, linking will fail; test is silently unavailable on non-Apple.
- **Study notes:** This file is mostly gating/wiring; behavior is in the Objective-C++ test source.

---

## `sources/desktop/qtbase/tests/auto/other/qaccessibilitymac/tst_qaccessibilitymac.mm`

- **Purpose:** End-to-end validation of Qt macOS accessibility bridge by querying native AXUIElement APIs against real Qt widgets.
- **Important symbols/configuration:**
  - `TestAXObject` Objective-C helper wraps `AXUIElementRef` and exposes typed accessors for AX attributes/actions/parameterized attributes.
  - `AXErrorTag` + `operator<<` provide readable AX error diagnostics.
  - `observerCallback` maps native notifications to Qt accessible event enums in global `notificationList`.
  - `AccessibleTestWindow` provides controlled widget host and child lifecycle helpers.
  - Test slots in `tst_QAccessibilityMac`: `singleWidgetTest`, `lineEditTest`, `hierarchyTest`, `notificationsTest`, `checkBoxTest`, `tableViewTest`, `treeViewTest`, `tabBarTest`, `windowTest`.
  - Uses `QTEST_MAIN` test harness and macOS frameworks via Objective-C++ (`.mm`).
- **Dependencies:**
  - Qt: `QApplication`, Widgets, `QTest`, `QAccessible`, event processing/wait helpers.
  - macOS: `AppKit`, `ApplicationServices` accessibility API (`AXUIElement*`, AX attributes/constants, observers).
  - C/ObjC runtime details: manual retain/release patterns are used throughout.
- **Integration role:** Verifies that Qt widget accessibility objects are exposed with correct native roles, titles/values, hierarchy, focus/value notifications, table/tree/tab semantics, and window linkage.
- **Risks / fragility points:**
  - UI timing and async delivery (`qWait`, `QTRY_VERIFY`) can be flaky on slow/loaded CI.
  - Assumes one-window view of app AX tree in many tests (`windowList.count == 1`), which can be brittle if extra windows appear.
  - Global `notificationList` is shared mutable state; not explicitly reset in test init.
  - Heavy dependence on platform AX runtime behavior and accessibility permissions/state.
  - Mixed CoreFoundation ownership patterns increase leak/use-after-release risk if altered incorrectly.
- **Study notes:**
  - Good reference for mapping Qt widget semantics to NSAccessibility roles (`kAXTextFieldRole`, `kAXTableRole`, `kAXOutlineRole`, `kAXTabGroupRole`, etc.).
  - Parameterized text APIs (`kAXStringForRange...`, `kAXBoundsForRange...`) are tested with boundary ranges.
  - Tree view test documents that Qt exposes outline/tree as table-like AX structure with rows/columns.

