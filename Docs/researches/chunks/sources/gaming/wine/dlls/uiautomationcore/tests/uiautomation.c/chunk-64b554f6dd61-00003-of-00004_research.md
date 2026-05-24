## `sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c` (chunk `64b554f6dd61-00003-of-00004`)

### Purpose
This chunk is a dense conformance/regression suite for Wine’s `uiautomationcore`, focused on COM `IUIAutomation*` behavior and native `Uia*` APIs across element discovery, caching, tree navigation, focus/root resolution, and event delivery/advisement.

### Important symbols and configuration
- Core test helpers and fixtures:
  - `create_test_hwnd`, `create_child_test_hwnd`, `create_test_element_from_hwnd`
  - `set_cache_request`, `set_find_params`, `set_property_override`, `set_provider_prop_override`
  - `initialize_provider_tree`, `initialize_provider`, `provider_add_child`
- Major test blocks:
  - `test_ElementFromHandle`, `test_Element_GetPropertyValue`
  - `test_CUIAutomation_value_conversion`
  - `test_CUIAutomation_condition_ifaces`
  - `test_CUIAutomation_cache_request_iface`
  - `test_Element_cache_methods`, `test_Element_Find`
  - `test_CUIAutomation_TreeWalker_ifaces`
  - `test_GetRootElement`, `test_GetFocusedElement`
  - `test_CUIAutomation_event_handlers`, `test_UiaNodeFromFocus`, `test_default_clientside_providers`, `test_UiaAddEvent` (chunk ends mid-function)
- Event and callback infra:
  - COM handler structs/vtables: `AutomationEventHandler`, `FocusChangedHandler`
  - Event expectation queues: `ExpectedEventQueue`, `ComEventData`, `MultiEventData`, `EventData`
  - WinEvent/UIA bridging tests via `NotifyWinEvent`, `UiaAddEvent`, `UiaRaiseAutomationEvent`
- Behavioral controls:
  - `TreeScope_*`, `AutomationElementMode_*`, `PropertyConditionFlags_*`
  - Runtime ID presence/absence used to alter traversal and event matching
  - Version gates and expected divergences via `todo_wine`, `broken(...)`, Win7/Win10/Win11 comments

### Dependencies
- COM/UIA: `IUIAutomation`, `IUIAutomationElement`, `IUIAutomationCacheRequest`, `IUIAutomationCondition`, `IUIAutomationTreeWalker`, event handler interfaces.
- Native UIA C API: `UiaFind`, `UiaNodeFromFocus`, `UiaGetRootNode`, `UiaAddEvent`, `UiaRemoveEvent`, `UiaRaiseAutomationEvent`.
- Win32/COM runtime: `CoInitializeEx` (STA/MTA), `CreateThread`, message pumps, `SafeArray`, `VARIANT`, `BSTR`.
- MSAA interop paths via mocked `IAccessible` behavior (`acc_client`, role/state/focus paths).

### Integration role
This chunk is the compatibility contract for Wine’s UIA implementation. It validates API surface semantics, reference counting, provider normalization, cache/default behavior, and cross-thread/event routing expected by Windows clients and automation tooling.

### Risks and fragility
- Heavy global mutable state (`Provider*`, callback globals, method sequence toggles) can leak between tests if reset is missed.
- Timing/thread sensitivity (`CreateThread`, event waits, message pumping) risks intermittent failures.
- Version-specific branches (`todo_wine`, `broken`) can hide real regressions or create false positives.
- Event advisement logic depends on nuanced WinEvent patterns (`EVENT_OBJECT_SHOW/FOCUS/DESTROY`, `OBJID_*`), prone to platform drift.

### Study notes
- Read this chunk alongside provider mock definitions and sequence macros from earlier file sections; many assertions rely on those fixtures.
- Track tests in two layers: API return/value assertions and provider method-order assertions (`*_seq*` arrays).
- Pay special attention to cache view-condition effects on traversal depth and to runtime-ID-based matching in find/event removal behavior.
- This is a partial chunk; `test_UiaAddEvent` is truncated, so final conclusions on that block need the next chunk.
