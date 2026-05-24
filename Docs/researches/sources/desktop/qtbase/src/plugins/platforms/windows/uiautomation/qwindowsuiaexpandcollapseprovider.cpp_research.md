# Research: sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaexpandcollapseprovider.cpp

Source group: `group-014635-adfbde565e45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaaccessibility.cpp`
- **Purpose:** Entry point for Windows UIA bridge activation and event forwarding from Qt accessibility events.
- **Important symbols/config:** `QWindowsUiaAccessibility::handleWmGetObject`, `notifyAccessibilityUpdate`, static `m_accessibleActive`; gated by `QT_CONFIG(accessibility)`.
- **Dependencies:** `QGuiApplicationPrivate::platformIntegration()->accessibility()`, `QWindowsContext`, `QWindowsUiaMainProvider`, Windows UIA APIs (`UiaReturnRawElementProvider`, `UiaClientsAreListening`), registry + `PlaySound`.
- **Integration role:** Converts `WM_GETOBJECT` into UIA provider responses; maps Qt event types to UIA event/property notifications and optional system sounds.
- **Risks:** Global activation flag can hide early events; startup/shutdown ignores requests; sound behavior depends on registry alias availability.
- **Study notes:** Follow event flow: Qt event type -> `QWindowsUiaMainProvider::*notify*`; note explicit throttling (`UiaClientsAreListening`) for perf.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaaccessibility.h`
- **Purpose:** Declares platform accessibility bridge class for Windows UIA.
- **Important symbols/config:** `QWindowsUiaAccessibility : QPlatformAccessibility`, static `handleWmGetObject`, override `notifyAccessibilityUpdate`, static `m_accessibleActive`.
- **Dependencies:** `qt_windows.h`, `qwindowscontext.h`, `qplatformaccessibility.h`.
- **Integration role:** Interface surface used by Windows platform plugin to process UIA requests/events.
- **Risks:** Static global state (`m_accessibleActive`) affects all instances.
- **Study notes:** Pair with `.cpp` for activation and dispatch semantics.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiabaseprovider.cpp`
- **Purpose:** Shared provider base implementation for resolving Qt accessible object by stable ID.
- **Important symbols/config:** `m_id`, `accessibleInterface()`, `id()`.
- **Dependencies:** `QAccessible::accessibleInterface`, `QAccessible::Id`.
- **Integration role:** Base utility used by all UIA pattern providers to re-fetch live accessible interfaces.
- **Risks:** ID lookup may return stale/invalid interface; callers must handle null.
- **Study notes:** Core lifetime model is indirect (ID lookup), not raw pointer ownership.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiabaseprovider.h`
- **Purpose:** Declares common QObject-based base for UIA providers.
- **Important symbols/config:** `QWindowsUiaBaseProvider(QObject)`, `Q_DISABLE_COPY_MOVE`, private `QAccessible::Id`.
- **Dependencies:** Qt accessibility headers, `qwindowsuiautomation.h`, `qcomobject_p.h`.
- **Integration role:** Shared ancestor for all COM pattern providers in this directory.
- **Risks:** Misuse if subclass assumes persistent interface pointer instead of ID re-resolution.
- **Study notes:** Small but foundational; many provider classes are thin wrappers around this base.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaexpandcollapseprovider.cpp`
- **Purpose:** Implements UIA Expand/Collapse pattern for menu items, combo boxes, expandable tree items.
- **Important symbols/config:** `Expand`, `Collapse`, `get_ExpandCollapseState`, helper `isExpanded`.
- **Dependencies:** `QAccessibleActionInterface`, `showMenuAction`, state/role queries.
- **Integration role:** Pattern-specific COM endpoint created by main provider when role/state matches.
- **Risks:** `Collapse` also uses `showMenuAction` toggle-style behavior; correctness depends on widget semantics.
- **Study notes:** Menu item expansion is inferred via first child visibility (`PopupMenu` path).

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaexpandcollapseprovider.h`
- **Purpose:** Declares `IExpandCollapseProvider` implementation class.
- **Important symbols/config:** Multiple inheritance from `QWindowsUiaBaseProvider` and `QComObject<IExpandCollapseProvider>`.
- **Dependencies:** `qwindowsuiabaseprovider.h`.
- **Integration role:** Type used by `QWindowsUiaMainProvider::GetPatternProvider`.
- **Risks:** None beyond COM contract compliance.
- **Study notes:** Header confirms no extra state beyond base ID.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiagriditemprovider.cpp`
- **Purpose:** Implements UIA GridItem pattern for table/tree cells.
- **Important symbols/config:** `get_Row`, `get_Column`, `get_RowSpan`, `get_ColumnSpan`, `get_ContainingGrid`.
- **Dependencies:** `QAccessibleTableCellInterface`, `QWindowsUiaMainProvider`.
- **Integration role:** Exposes per-cell structural metadata and container provider.
- **Risks:** Returns `S_OK` with null provider if container lookup fails; consumers must handle null output.
- **Study notes:** Straight mapping from Qt table-cell interface to UIA properties.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiagriditemprovider.h`
- **Purpose:** Declares `IGridItemProvider` bridge class.
- **Important symbols/config:** Five UIA grid-item methods.
- **Dependencies:** Base provider + COM traits.
- **Integration role:** Instantiated by main provider for eligible cell/tree item roles.
- **Risks:** None in declaration.
- **Study notes:** Matches UIA GridItem contract directly.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiagridprovider.cpp`
- **Purpose:** Implements UIA Grid pattern for table/tree containers.
- **Important symbols/config:** `GetItem`, `get_RowCount`, `get_ColumnCount`.
- **Dependencies:** `QAccessibleTableInterface`, main provider factory for returned cells.
- **Integration role:** Container-level navigation endpoint for automation tools.
- **Risks:** Out-of-range `GetItem` returns `S_OK` with null output rather than explicit failure.
- **Study notes:** Bounds checks are explicit; no caching here.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiagridprovider.h`
- **Purpose:** Declares `IGridProvider` adapter.
- **Important symbols/config:** row/column count + item retrieval methods.
- **Dependencies:** Base provider.
- **Integration role:** Pattern type selected by main provider for table/tree roles.
- **Risks:** None in declaration.
- **Study notes:** Thin declaration; behavior entirely in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiainvokeprovider.cpp`
- **Purpose:** Implements UIA Invoke pattern (button-like activation).
- **Important symbols/config:** `Invoke()` calls `pressAction`.
- **Dependencies:** `QAccessibleActionInterface`.
- **Integration role:** Generic action trigger provider for controls exposing an action interface.
- **Risks:** Always maps invoke to `pressAction`; controls with non-press primary semantics may differ.
- **Study notes:** Minimal adapter; key behavior is in main provider’s eligibility logic.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiainvokeprovider.h`
- **Purpose:** Declares `IInvokeProvider` wrapper.
- **Important symbols/config:** single `Invoke` override.
- **Dependencies:** Base provider.
- **Integration role:** COM type returned by pattern query.
- **Risks:** None in declaration.
- **Study notes:** Simple one-method provider.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiamainprovider.cpp`
- **Purpose:** Core UIA provider implementing `IRawElementProviderSimple/Fragment/FragmentRoot`, property/pattern dispatch, navigation, and event emission helpers.
- **Important symbols/config:** `providerForAccessible` with cache, `GetPatternProvider`, `GetPropertyValue`, `Navigate`, `ElementProviderFromPoint`, static notification helpers (`notify*`, `raiseNotification`).
- **Dependencies:** Nearly all other pattern providers, provider cache, UIA utility conversion helpers, Qt accessibility interfaces, Windows UIA event/property APIs.
- **Integration role:** Central object every automation client interacts with; translates Qt role/state/text/relations/attributes to UIA control patterns and properties.
- **Risks:** Large switch-based mapping is maintenance-heavy; many paths return `S_OK` with empty output; role/state heuristics (focus/name filtering, top-level handling) can cause subtle behavior differences.
- **Study notes:** Most important file in group; read in order: cache creation -> pattern selection -> property mapping -> fragment navigation -> point/focus resolution -> event helpers.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiamainprovider.h`
- **Purpose:** Declares the central multi-interface UIA provider class.
- **Important symbols/config:** static notify methods, full COM interface method surface, helper methods for relations/ARIA/style mapping.
- **Dependencies:** `QComObject` multi-interface support, Qt accessible APIs.
- **Integration role:** Contract definition for core automation bridge behavior.
- **Risks:** Broad API surface increases regression risk when role/property mappings evolve.
- **Study notes:** Header is a useful checklist of all UIA interaction points Qt handles here.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaprovidercache.cpp`
- **Purpose:** Thread-safe singleton cache from `QAccessible::Id` to `QWindowsUiaMainProvider`.
- **Important symbols/config:** `instance()`, `providerForId`, `insert`, `remove(QObject*)`, mutex + forward/inverse hash tables.
- **Dependencies:** QObject lifetime signals (`destroyed`), `QMutexLocker`, `ComPtr`.
- **Integration role:** Ensures provider identity stability and reuse across UIA requests.
- **Risks:** Raw pointer tables rely on timely `destroyed` signal cleanup; direct connection + mutex discipline is critical.
- **Study notes:** Inverse table is key for safe removal during QObject destruction when dynamic type is already torn down.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaprovidercache.h`
- **Purpose:** Declares provider cache singleton.
- **Important symbols/config:** mutable mutex, `m_providerTable`, `m_inverseTable`, private slot `remove`.
- **Dependencies:** `qhash`, `qmutex`, main provider type.
- **Integration role:** Shared cache service used by `QWindowsUiaMainProvider::providerForAccessible`.
- **Risks:** Comment notes potential concurrency uncertainty.
- **Study notes:** Concurrency assumptions worth validating under multithreaded UIA client access.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiarangevalueprovider.cpp`
- **Purpose:** Implements UIA RangeValue pattern for numeric controls.
- **Important symbols/config:** `SetValue`, `get_Value`, `get_Minimum/Maximum`, `get_SmallChange/LargeChange`, `get_IsReadOnly`.
- **Dependencies:** `QAccessibleValueInterface`.
- **Integration role:** Numeric value read/write bridge for sliders/spinboxes/etc.
- **Risks:** Range checks only min/max; step semantics not enforced in `SetValue`.
- **Study notes:** `LargeChange` delegates to `SmallChange`, reflecting limited Qt-side granularity.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiarangevalueprovider.h`
- **Purpose:** Declares `IRangeValueProvider` adapter.
- **Important symbols/config:** full numeric property/mutation method set.
- **Dependencies:** Base provider.
- **Integration role:** Instantiated for controls with `valueInterface()`.
- **Risks:** None in declaration.
- **Study notes:** Interface list mirrors UIA RangeValue contract.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaselectionitemprovider.cpp`
- **Purpose:** Implements UIA SelectionItem pattern for selectable items (list items, tabs, radios).
- **Important symbols/config:** `Select`, `AddToSelection`, `RemoveFromSelection`, `get_IsSelected`, `get_SelectionContainer`.
- **Dependencies:** `QAccessibleSelectionInterface`, fallback `QAccessibleActionInterface` toggles/press.
- **Integration role:** Item-level selection control when queried via SelectionItem pattern.
- **Risks:** Fallback sibling toggling logic can be expensive/inexact for complex custom widgets; role-specific assumptions (tab focused == selected).
- **Study notes:** Dual-path design: preferred container selection interface, fallback manual action/state handling.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaselectionitemprovider.h`
- **Purpose:** Declares `ISelectionItemProvider` implementation.
- **Important symbols/config:** five selection item methods.
- **Dependencies:** Base provider.
- **Integration role:** Pattern type returned by main provider for eligible child roles.
- **Risks:** None in declaration.
- **Study notes:** Read with `.cpp` for nuanced role behavior.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaselectionprovider.cpp`
- **Purpose:** Implements UIA Selection/Selection2 provider for containers.
- **Important symbols/config:** `GetSelection`, `get_CanSelectMultiple`, `get_IsSelectionRequired`, Selection2 methods (`get_FirstSelectedItem`, `get_LastSelectedItem`, `get_CurrentSelectedItem`, `get_ItemCount`).
- **Dependencies:** `QAccessibleSelectionInterface` or fallback child state scanning; main provider for returned element providers.
- **Integration role:** Container-level selection introspection for lists/tab lists.
- **Risks:** Fallback path treats `PageTabList` via focused tab heuristic; may diverge from toolkit semantics in edge cases.
- **Study notes:** SafeArray creation is deferred until selected item list is known, avoiding mis-sized arrays.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiaselectionprovider.h`
- **Purpose:** Declares `ISelectionProvider2` adapter and COM trait specialization.
- **Important symbols/config:** `QComObjectTraits<ISelectionProvider2>` GUID matching fallback.
- **Dependencies:** `qwindowsuiautomation.h` compatibility definitions.
- **Integration role:** Enables Selection2 support even with mixed header environments.
- **Risks:** Trait/GUID mismatch would break QueryInterface paths.
- **Study notes:** Important for MinGW/non-MSVC interoperability.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatableitemprovider.cpp`
- **Purpose:** Implements UIA TableItem pattern for cell-associated headers.
- **Important symbols/config:** `GetRowHeaderItems`, `GetColumnHeaderItems`.
- **Dependencies:** `QAccessibleTableCellInterface`, main provider conversion.
- **Integration role:** Exposes row/column header relationships per cell.
- **Risks:** Duplicates or sparse headers are passed through as provided by Qt interfaces.
- **Study notes:** Straight SafeArray wrapping of header cell lists.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatableitemprovider.h`
- **Purpose:** Declares `ITableItemProvider` implementation.
- **Important symbols/config:** two header retrieval methods.
- **Dependencies:** Base provider.
- **Integration role:** Cell-level table metadata pattern endpoint.
- **Risks:** None in declaration.
- **Study notes:** Minimal declaration.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatableprovider.cpp`
- **Purpose:** Implements UIA Table pattern for table/tree containers.
- **Important symbols/config:** `GetRowHeaders`, `GetColumnHeaders`, `get_RowOrColumnMajor`.
- **Dependencies:** `QAccessibleTableInterface`, `QAccessibleTableCellInterface`, main provider.
- **Integration role:** Container-level table header discovery and traversal metadata.
- **Risks:** Header collection can include duplicates across rows/columns; row/column major always indeterminate.
- **Study notes:** Header discovery strategy uses first column/row cell header associations.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatableprovider.h`
- **Purpose:** Declares `ITableProvider` adapter.
- **Important symbols/config:** row headers, column headers, major-axis method.
- **Dependencies:** Base provider.
- **Integration role:** Pattern type for table/tree containers.
- **Risks:** None in declaration.
- **Study notes:** Behavior detail sits in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatextprovider.cpp`
- **Purpose:** Implements UIA Text/Text2 provider for text controls.
- **Important symbols/config:** selection/document/caret/range methods; creates `QWindowsUiaTextRangeProvider` objects.
- **Dependencies:** `QAccessibleTextInterface`, coordinate conversion utility, window lookup.
- **Integration role:** Entry point for automation clients querying text ranges, visible ranges, caret range.
- **Risks:** Visible range simplified to full document; no child/annotation support.
- **Study notes:** If no selection, returns a degenerate range at cursor as required by UIA expectations.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatextprovider.h`
- **Purpose:** Declares `ITextProvider2` adapter and COM trait specialization.
- **Important symbols/config:** methods for `ITextProvider` plus Text2 (`RangeFromAnnotation`, `GetCaretRange`).
- **Dependencies:** text range provider header.
- **Integration role:** Pattern class used when `accessible->textInterface()` is available.
- **Risks:** Compatibility depends on correct `QComObjectTraits<ITextProvider2>`.
- **Study notes:** Maps directly to UIA text provider surfaces.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatextrangeprovider.cpp`
- **Purpose:** Implements UIA `ITextRangeProvider` operations over Qt text interface offsets.
- **Important symbols/config:** range endpoints `m_startOffset/m_endOffset`; movement/expansion/compare/select/unselect; attribute mapping (`UIA_IsReadOnly`, caret position, strikethrough style via IA2 attributes).
- **Dependencies:** `QAccessibleTextInterface`, high-DPI rect conversion, main provider for enclosing element.
- **Integration role:** Core text-range mechanics backing Text pattern operations.
- **Risks:** Uses `static_cast` on incoming `ITextRangeProvider*` assuming same implementation type; unsupported `FindText/FindAttribute`; boundary logic is complex and error-prone.
- **Study notes:** Movement semantics differ for character vs word/line/format; review `isTextUnitSeparator` interaction for locale-sensitive text behavior.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatextrangeprovider.h`
- **Purpose:** Declares `ITextRangeProvider` implementation and private helpers.
- **Important symbols/config:** full UIA text-range method list; private `unselect`, IA2 attribute helpers.
- **Dependencies:** Base provider, Qt text interfaces.
- **Integration role:** Concrete range object created by text provider methods.
- **Risks:** Internal mutable offsets require careful invariant maintenance (`start <= end`).
- **Study notes:** Header reflects high method density; implementation complexity is concentrated in move/expand methods.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatoggleprovider.cpp`
- **Purpose:** Implements UIA Toggle pattern.
- **Important symbols/config:** `Toggle()` invokes `toggleAction`; `get_ToggleState` maps checked/mixed states.
- **Dependencies:** `QAccessibleActionInterface`, accessible state flags.
- **Integration role:** Returned for checkable controls from main provider.
- **Risks:** Assumes action interface exists and `toggleAction` is meaningful for all checkable roles.
- **Study notes:** Simple state mapping: mixed -> indeterminate, checked -> on, else off.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiatoggleprovider.h`
- **Purpose:** Declares `IToggleProvider` adapter.
- **Important symbols/config:** two methods: `Toggle`, `get_ToggleState`.
- **Dependencies:** Base provider.
- **Integration role:** COM pattern class for toggle-capable controls.
- **Risks:** None in declaration.
- **Study notes:** Minimal wrapper type.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiautils.cpp`
- **Purpose:** Shared utility layer for window/handle lookup, coordinate scaling, role-to-control-type mapping, text unit separators, VARIANT init.
- **Important symbols/config:** `windowForAccessible`, `hwndForAccessible`, `rectToNativeUiaRect`, `nativeUiaPointToPoint`, `roleToControlTypeId`, `isTextUnitSeparator`, `clearVariant`.
- **Dependencies:** `QHighDpi`, `QWindowsBaseWindow`, `QPlatformInputContextFactory`, Qt window/accessibility APIs.
- **Integration role:** Common helper dependency for nearly all provider implementations.
- **Risks:** Role mapping table is large and policy-heavy; OSK suppression logic mutates edit role mapping based on input context/app attribute.
- **Study notes:** `windowForAccessible` includes WebEngine-specific fallback scan over top-level windows.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiautils.h`
- **Purpose:** Declares utility functions used across UIA provider implementation.
- **Important symbols/config:** function declarations for window/handle lookup, conversion, mapping, variant reset.
- **Dependencies:** Qt/Windows types, `qwindowsuiautomation.h`.
- **Integration role:** Shared interface contract for `qwindowsuiautils.cpp`.
- **Risks:** None in declaration.
- **Study notes:** Include order matters due to Windows/UIA type usage.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiautomation.cpp`
- **Purpose:** Non-MSVC dynamic resolution shims for UIAutomationCore exports.
- **Important symbols/config:** templated `winapi_func` loader; wrappers for `UiaClientsAreListening`, `UiaReturnRawElementProvider`, `UiaHostProviderFromHwnd`, and event-raise APIs.
- **Dependencies:** `LoadLibraryA`, `GetProcAddress`, Win32 error/HRESULT conventions.
- **Integration role:** Keeps build/runtime compatibility when direct linking or headers differ (notably MinGW toolchains).
- **Risks:** Lazy dynamic lookup can fail at runtime; returns fallback error values that callers must tolerate.
- **Study notes:** Wrapper pattern is centralized and reusable for missing exports.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiautomation.h`
- **Purpose:** Compatibility header for UIA constants/types/interfaces missing in some non-MSVC environments.
- **Important symbols/config:** fallback `#define` IDs, enum definitions (`CaretPosition`, `TextDecorationLineStyle`), `ISelectionProvider2` declaration, `UiaClientsAreListening` prototype.
- **Dependencies:** `<uiautomation.h>`, compiler guards (`Q_CC_MSVC`).
- **Integration role:** Enables uniform provider code across compiler/header variations.
- **Risks:** Manual constant/interface definitions can drift from platform SDK updates.
- **Study notes:** Key portability layer for MinGW; check this first when build errors mention missing UIA symbols.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiavalueprovider.cpp`
- **Purpose:** Implements UIA Value pattern (string value access/set, optional numeric propagation).
- **Important symbols/config:** `SetValue(LPCWSTR)`, `get_IsReadOnly`, `get_Value`.
- **Dependencies:** `QAccessibleInterface::setText`, optional `QAccessibleValueInterface`.
- **Integration role:** Generic value bridge for non-static controls chosen by main provider.
- **Risks:** `SetValue` writes textual value first, then optional numeric value; partial success possible if numeric conversion/range fails.
- **Study notes:** Supports mixed text/numeric controls by design.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiavalueprovider.h`
- **Purpose:** Declares `IValueProvider` adapter.
- **Important symbols/config:** value set/get + readonly query.
- **Dependencies:** Base provider.
- **Integration role:** Pattern class for controls exposing `QAccessible::Value`.
- **Risks:** None in declaration.
- **Study notes:** Scope deliberately broad (“all controls that can return value text”).

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiawindowprovider.cpp`
- **Purpose:** Implements UIA Window pattern for top-level Qt windows.
- **Important symbols/config:** `SetVisualState`, `Close`, capability/state getters, some methods return `UIA_E_NOTSUPPORTED`.
- **Dependencies:** `QAccessibleInterface::window()`, Qt window flags/visibility, `QWINDOWSIZE_MAX`.
- **Integration role:** Returned by main provider for top-level windows (parent role `Application`).
- **Risks:** `WaitForInputIdle`, interaction state, and topmost queries unsupported; capability logic depends on flag combinations and max size heuristic.
- **Study notes:** Maps UIA visual states to `showNormal/showMaximized/showMinimized`.

### `sources/desktop/qtbase/src/plugins/platforms/windows/uiautomation/qwindowsuiawindowprovider.h`
- **Purpose:** Declares `IWindowProvider` bridge class.
- **Important symbols/config:** full window pattern method set in interface.
- **Dependencies:** Base provider.
- **Integration role:** COM pattern implementation used for window-level automation control.
- **Risks:** Non-copyable only (`Q_DISABLE_COPY`), unlike most others using copy+move disable.
- **Study notes:** Verify unsupported method behavior against client expectations in integration tests.

