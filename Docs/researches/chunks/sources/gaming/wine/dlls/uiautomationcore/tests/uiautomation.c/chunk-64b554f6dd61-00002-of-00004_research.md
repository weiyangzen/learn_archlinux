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
