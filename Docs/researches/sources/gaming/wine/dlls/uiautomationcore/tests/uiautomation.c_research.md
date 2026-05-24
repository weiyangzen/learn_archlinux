# Research: sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c/chunk-64b554f6dd61-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c/chunk-64b554f6dd61-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c/chunk-64b554f6dd61-00003-of-00004_research.md` |
| 4 | 786432-834501 | `Docs/researches/chunks/sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c/chunk-64b554f6dd61-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-64b554f6dd61-00001-of-00004`

## `sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c` (CHUNK `00001/00004`)

- **Purpose**
  - Builds a large in-process test harness for Wine’s `uiautomationcore` compatibility layer.
  - Emulates MSAA (`IAccessible`/`IAccessible2`) and UIA provider interfaces, then validates API behavior, call order, marshaling, navigation, property mapping, and WinEvent translation against Windows behavior.
  - Encodes Windows-version differences via `broken(...)`, `todo_wine`, optional method-sequence flags, and conditional skips.

- **Important symbols / configuration**
  - ID-to-string tables: `uia_prop_id_strs`, `uia_pattern_id_strs`, `uia_nav_dir_strs`, `uia_event_id_strs` (+ `get_str_from_id_pair`) for readable traces.
  - Expectation framework macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT*`, `CHECK_CALLED*`; parallel per-accessible method expectation fields via `DEFINE_ACC_METHOD_EXPECTS`.
  - Core mock types:
    - `struct Accessible`: implements `IAccessible`, `IAccessible2`, `IOleWindow`, `IServiceProvider`.
    - `struct Provider`: implements `IRawElementProviderSimple`, Fragment/Root, HwndOverride, AdviseEvents, WinEventHandler, `IValueProvider`, `ILegacyIAccessibleProvider`.
    - `struct ProxyEventSink`: captures translated automation/property/structure events.
  - Method-sequence validator:
    - enums like `PROV_GET_PROPERTY_VALUE`, `FRAG_NAVIGATE`.
    - `NODE_CREATE_SEQ*` macros and `ok_method_sequence_()` for strict/optional/todo call-order checks.
  - Constants and special behavior:
    - `NAVDIR_INTERNAL_HWND` undocumented path for HWND extraction from `accNavigate`.
    - `UIA_RUNTIME_ID_PREFIX`.
    - property test constants (`uia_bstr_prop_str`, `uia_i4_prop_val`, array helpers).
  - Global singleton test objects: `Accessible`, `Accessible_child*`, `Provider*`, many `DEFINE_PROVIDER(...)` instances.

- **Dependencies**
  - COM + Win32: `windows.h`, `ocidl.h`, message loop, window classes, `WM_GETOBJECT`.
  - UIA APIs/interfaces: `uiautomation.h`, `UiaHostProviderFromHwnd`, `UiaProviderFromIAccessible`, `UiaReturnRawElementProvider`, reserved-value APIs.
  - MSAA/IA2: `IAccessible`, `wine/iaccessible2.h`.
  - Wine test framework: `wine/test.h` (`ok`, `todo_wine`, `broken`, context stack).

- **Integration role in test suite**
  - Provides shared fake providers/accessibles and validation utilities used by many tests in this file.
  - Exercises cross-boundary translation paths:
    - MSAA -> UIA provider wrapping.
    - Host provider resolution (`get_HostRawElementProvider`).
    - Fragment navigation/focus/root derivation.
    - Role/state/name/property mapping and caching behavior.
    - WinEvent -> UIA event forwarding via `IProxyProviderWinEventHandler`.
  - Verifies COM identity/refcount and inter-thread marshal semantics of reserved UIA singleton values.

- **Risks / fragility**
  - Heavy global mutable state (`acc_client`, provider/accessibility singletons, expectation counters) can leak between tests if cleanup is missed.
  - Version-dependent behavior is extensive; assertions may be brittle as upstream Windows behavior evolves.
  - Manual COM refcount handling and SAFEARRAY/VARIANT ownership are error-prone (many paths rely on exact addref/release discipline).
  - Sequencing checks depend on optional/todo flags; incorrect expected lists can cause noisy false failures.

- **Study notes**
  - This chunk includes foundational mocks plus major tests:
    - `test_UiaHostProviderFromHwnd`
    - `test_uia_reserved_value_ifaces`
    - `test_uia_prov_from_acc_*` (properties/navigation/IA2/fragment root/winevent handler)
    - `test_UiaProviderFromIAccessible`
  - The file is mid-stream at chunk end (cuts during `uia_event_lookup_ids` table), so remaining lookup tests/utilities are in later chunks.
  - Forward-declared helpers not yet seen here (`initialize_provider*`, override setters) likely define provider-tree setup used by later tests.

### Chunk 2: `chunk-64b554f6dd61-00002-of-00004`

## `sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c` (chunk `262144-524288`)
### Purpose
This chunk is a large compatibility test block for Wine’s `uiautomationcore` behavior, focused on node creation, property retrieval, runtime IDs, navigation, cache/find APIs, provider callbacks, and disconnection semantics across Windows versions.

### Important symbols and configuration
- `uia_*_lookup_ids` tables map UIA GUIDs to numeric IDs for properties/events/patterns/control types, then validated in `test_UiaLookupId()`.
- Many `prov_method_sequence` constants (`node_from_prov*`, `node_from_hwnd*`, `cache_req_seq*`, `nav_seq*`, `find_seq*`) encode expected provider call order.
- `METHOD_OPTIONAL`/`METHOD_TODO` flags capture version-dependent behavior gaps.
- Core tests in this chunk include:
  - `test_UiaNodeFromProvider`
  - `test_UiaGetPropertyValue`
  - `test_UiaGetRuntimeId`
  - `test_UiaHUiaNodeFromVariant`
  - `test_UiaNodeFromHandle` + thread/process variants
  - `test_UiaRegisterProviderCallback`
  - `test_UiaGetUpdatedCache`
  - `test_UiaNavigate`
  - `test_UiaFind` (continues beyond chunk end)
- Helper constructors/utilities:
  - Condition/cache setup: `set_cache_request`, `set_property_condition`, `set_and_or_condition`, `set_not_condition`, `set_find_params`
  - Provider setup: `initialize_provider`, `initialize_provider_tree`, `provider_add_child`, `set_provider_nav_ifaces`
  - Validation helpers for variants/safearrays/provider-description strings.

### Dependencies
- COM and apartment model APIs: `CoInitializeEx`, `CoGetApartmentType`, marshaling expectations.
- UIA COM/native APIs: `UiaNodeFromProvider`, `UiaNodeFromHandle`, `UiaGetPropertyValue`, `UiaGetRuntimeId`, `UiaNavigate`, `UiaFind`, `UiaGetUpdatedCache`, `UiaRegisterProviderCallback`, `UiaDisconnectProvider`.
- Win32 window/message plumbing: class registration, window creation, `WM_GETOBJECT`, message pumping.
- `SAFEARRAY`/`VARIANT` handling and architecture-specific node representation (`VT_I4` vs `VT_I8`).
- Wine test framework macros (`ok`, `todo_wine`, `win_skip`, expectation tracking).

### Integration role
This is a behavioral contract suite for Wine’s UIA implementation. It validates exact cross-version call flows, threading semantics, and provider composition/fallback rules so Wine can emulate native Windows UIA clients/providers reliably.

### Risks and fragility points
- Highly version-sensitive expected sequences; small platform deltas can fail many assertions.
- Global mutable provider state increases cross-test coupling risk.
- Timing/race sensitivity (explicit `Sleep()` waits for delayed `Release`/background callback behavior).
- Complex COM/apartment assumptions (implicit MTA, `UseComThreading`) are easy to regress.
- Callback paths include explicit guard logic to avoid infinite loops on some Windows 11 scenarios.

### Study notes
- Runtime ID behavior is central: `UiaAppendRuntimeId` triggers UIA prefixing via HWND/fragment-root chain.
- Provider precedence is explicitly tested: override → main → nonclient → hwnd.
- Invalid property-type returns are normalized to ReservedNotSupportedValue behavior.
- Nested provider nodes, cross-thread access, and disconnect-by-runtime-id semantics are deeply exercised.
- Cache/find outputs are validated as structured 2D safearrays + tree-structure strings + offsets.
- Chunk ends mid-`test_UiaFind` setup (`MaxDepth=0` case), so final find-case coverage continues in later chunks.

### Chunk 3: `chunk-64b554f6dd61-00003-of-00004`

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

### Chunk 4: `chunk-64b554f6dd61-00004-of-00004`

## `sources/gaming/wine/dlls/uiautomationcore/tests/uiautomation.c` (chunk 4/4) — Research Notes

### Purpose in this chunk
- Finishes deep behavioral tests for UI Automation event registration/dispatch, especially `UiaAddEvent`, `UiaRemoveEvent`, WinEvent bridging, scope filtering, runtime ID matching, and cross-process provider interactions.
- Validates version-sensitive Windows behavior (Win7/Win10/Win11) and records expected divergences with `todo_wine` / optional method checks.
- Ends with `START_TEST(uiautomation)` main test dispatcher that runs all suite segments and child-process subtests.

### Important symbols and configuration
- Core tests/functions:
  - `test_UiaAddEvent(...)` (continued here): event scope, cache view-condition normalization, embedded fragment roots, COM threading (`ProviderOptions_UseComThreading`), desktop special cases, and cross-process signaling.
  - `test_UiaHasServerSideProvider()`: verifies `UiaHasServerSideProvider(hwnd)` behavior across null/desktop/no-provider/server-side-provider cases.
  - `test_uia_event_win_event_mapping_...`: helper macro+function for `NotifyWinEvent` -> UIA callback expectation checks with timeout semantics.
  - `uia_proxy_provider_win_event_handler_test_thread(...)`: exercises `IProxyProviderWinEventHandler` path, HWND scoping rules, and default MSAA proxy fallback.
  - `test_uia_event_ProxyProviderWinEventHandler()`: harness/thread orchestration for the above.
  - `test_UiaClientsAreListening()`: sanity check returning true on supported systems.
  - `launch_test_process(...)`: isolates tests that would otherwise poison COM apartment state.
  - `START_TEST(uiautomation)`: top-level entrypoint and per-argument child-test routing.
- High-signal flags/options/constants:
  - Scopes: `TreeScope_Element`, `TreeScope_Children`, `TreeScope_Descendants`, `TreeScope_Subtree`.
  - Provider options: `ProviderOptions_ServerSideProvider`, `ProviderOptions_ClientSideProvider`, `ProviderOptions_UseComThreading`.
  - Events: `UIA_AutomationFocusChangedEventId`, `UIA_SystemAlertEventId`, `EVENT_OBJECT_FOCUS`, `EVENT_SYSTEM_ALERT`.
  - COM modes: `COINIT_APARTMENTTHREADED`, `COINIT_MULTITHREADED`.
- Validation infrastructure:
  - `SET_EXPECT`, `CHECK_CALLED`, `ok_method_sequence`, `todo_wine_if`, `METHOD_OPTIONAL` sequence entries.
  - Message-loop driven synchronization with `MsgWaitForMultipleObjects`, `PeekMessageW`, `DispatchMessageW`.

### Dependencies and interactions
- Heavy Win32/UIA/COM dependency: window creation, process/thread APIs, WinEvent APIs, raw element provider interfaces.
- Uses mock provider graph (`Provider`, `Provider_child`, `Provider_hwnd*`, `Provider_nc*`, `Provider_proxy`, etc.) plus helper setters to emulate real provider topologies.
- Cross-process coordination via custom `WM_UIA_TEST_*` messages and child process created with command-line test mode.
- Dynamically checks exports from `uiautomationcore.dll` (`UiaDisconnectProvider`, `UiaProviderFromIAccessible`) and conditionally runs tests.

### Integration role in repository
- This chunk is the suite’s high-complexity compatibility backbone for UIA event behavior in Wine:
  - Locks down expected Windows semantics around event scoping/navigation/runtime IDs.
  - Captures platform-version quirks explicitly, preventing accidental regressions while still tracking known Wine gaps.
  - Ensures test architecture handles COM contamination by spawning subprocesses for sensitive scenarios.

### Risks and fragility points
- Timing/message-loop sensitivity: async waits and WinEvent propagation can produce intermittent failures.
- OS-version variance is substantial; expectations intentionally differ, so over-tightening assertions risks false negatives.
- COM apartment side effects are critical; missing process isolation can invalidate unrelated tests.
- Provider graph setup is stateful; leakage/reset mistakes can cause cascading failures in later checks.

### Study notes
- When reading failures, first map by scenario: scope filtering, runtime ID path, WinEvent bridge, or cross-process case.
- Pay attention to comments documenting Windows-version behavior; many “optional”/`todo_wine` assertions are deliberate.
- `START_TEST` ordering matters: subprocess-launched tests isolate apartment/threading impacts from in-process tests.
- The chunk begins mid-function; full understanding of helper structs/macros (`Provider`, `EventData`, sequence tables) requires earlier file sections.
