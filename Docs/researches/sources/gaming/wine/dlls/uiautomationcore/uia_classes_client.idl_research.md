# Research: sources/gaming/wine/dlls/uiautomationcore/uia_classes_client.idl

Source group: `group-019525-c32a4285406d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/uiautomationcore/Makefile.in`
- **Purpose:** Build recipe for Wine’s `uiautomationcore.dll` module and its import library.
- **Important symbols/configuration:** `MODULE`, `IMPORTLIB`, `IMPORTS`, `EXTRADLLFLAGS = -Wb,--prefer-native`, `SOURCES` list.
- **Dependencies:** Links against `uuid`, `ole32`, `oleaut32`, `user32`, `oleacc`.
- **Integration role:** Defines the compilation unit boundary for the UIA core/client/event/provider implementation and IDL-generated type libraries.
- **Risks:** `--prefer-native` can alter behavior when native Windows DLL is present; ABI drift between IDL and C sources would be high-impact.
- **Study notes:** Source split suggests layered architecture: IDL contracts + client/runtime logic + provider/event subsystems.

## `sources/gaming/wine/dlls/uiautomationcore/uia_classes.idl`
- **Purpose:** Private COM/IDL contract for Wine-internal UIA node/provider/event plumbing.
- **Important symbols/configuration:** `library UIA_wine_private`; interfaces `IWineUiaEventAdviser`, `IWineUiaEvent`, `IWineUiaProvider`, `IWineUiaNode`; structs `uia_prop_info`, `uia_event_info`, `uia_pattern_info`, `uia_control_type_info`.
- **Dependencies:** Imports `oaidl.idl` and `uiautomationcore.idl`; uses Win32/UIA COM types (`VARIANT`, `IProxyProviderWinEventSink`, GUID-based IDs).
- **Integration role:** Defines binary contracts consumed by C implementations (`uia_client.c`, `uia_com_client.c`) and marshaled across apartment/process boundaries.
- **Risks:** Any method signature/layout mismatch breaks marshalling; pointer-heavy methods (`LONG_PTR`, struct pointers) require strict lifetime/threading discipline.
- **Study notes:** This is the key private ABI for node virtualization and provider delegation.

## `sources/gaming/wine/dlls/uiautomationcore/uia_classes_client.idl`
- **Purpose:** Type library wrapper for UIA client-facing COM definitions.
- **Important symbols/configuration:** `#pragma makedep regtypelib`; includes `uiautomationclient.idl`.
- **Dependencies:** UIAutomation client IDL.
- **Integration role:** Ensures client COM interfaces are registered/generated as part of this DLL build.
- **Risks:** Minimal direct logic; risk is version skew vs expected Windows UIA client interfaces.
- **Study notes:** Pure build/interface glue; no runtime behavior here.

## `sources/gaming/wine/dlls/uiautomationcore/uia_classes_core.idl`
- **Purpose:** Type library wrapper for core UIA IDL definitions.
- **Important symbols/configuration:** `#pragma makedep regtypelib`; includes `uiautomationcore.idl`.
- **Dependencies:** UIAutomation core IDL.
- **Integration role:** Exposes core UIA contracts required by runtime and COM layers.
- **Risks:** Same as client IDL wrapper: compatibility and generated typelib correctness.
- **Study notes:** Companion to `uia_classes_client.idl`; separates core vs client IDL generation inputs.

## `sources/gaming/wine/dlls/uiautomationcore/uia_client.c`
- **Purpose:** Core runtime for HUIANODE/provider abstraction, property retrieval, navigation, cache requests, and low-level event attachment.
- **Important symbols/configuration:** 
  - Core COM objects: `IWineUiaNode`, `IWineUiaProvider`, nested-node provider vtables.
  - Public exports: `UiaNodeFromProvider`, `UiaNodeFromHandle`, `UiaGetRootNode`, `UiaNodeFromFocus`, `UiaGetPropertyValue`, `UiaGetRuntimeId`, `UiaNavigate`, `UiaFind`.
  - Threading/marshalling: Global Interface Table registration, `ObjectFromLresult`, dedicated client thread (`WM_UIA_CLIENT_GET_NODE_PROV`).
  - Tree traversal and conditions: `traverse_uia_node_tree`, `uia_condition_check`, `conditional_navigate_uia_node`.
- **Dependencies:** Heavy COM/OLE (`SAFEARRAY`, `VARIANT`), Win32 window messaging, UIA provider interfaces (`IRawElementProvider*`), MSAA fallback provider creation hooks.
- **Integration role:** Backbone engine used by COM façade (`uia_com_client.c`) and event subsystem; converts provider objects into stable node handles and supports cross-thread/process navigation.
- **Risks:** 
  - Many partial implementations (`FIXME`, `E_NOTIMPL`) in navigation/conditions/events.
  - Complex ownership/refcount transitions across variants/safearrays and marshalling boundaries.
  - Cross-thread proxy/GIT logic is correctness-critical and failure-prone.
  - Provider option handling explicitly ignores some flags.
- **Study notes:** Best entry points to trace behavior are `create_uia_node_from_elprov`, `prepare_uia_node`, `navigate_uia_node`, `UiaGetUpdatedCache`, and `UiaFind`.

## `sources/gaming/wine/dlls/uiautomationcore/uia_com_client.c`
- **Purpose:** COM-facing UIA client implementation (`IUIAutomation*`, `IUIAutomationElement*`, tree walker, conditions, cache request, event handler plumbing) layered on top of `uia_client.c`.
- **Important symbols/configuration:**
  - Condition objects: bool/property/not/or condition COM wrappers and conversion to internal `UiaCondition`.
  - Cache requests: `IUIAutomationCacheRequest` stores internal `UiaCacheRequest` + property list.
  - Elements: `IUIAutomationElement9` wrapper with optional cached properties and free-threaded marshaler.
  - Tree walking/find: delegates to `UiaNavigate`, `UiaFind`, `UiaGetUpdatedCache`.
  - Event system: global handler maps (RB trees + lists), GIT-stored callbacks, WinEvent bridge (`uia_com_win_event_callback`).
  - Factory entry: `create_uia_iface` for `IUIAutomation6` object.
- **Dependencies:** COM automation interfaces (`uiautomationclient.idl` set), OLE marshalling, WinEvent callbacks, runtime node/provider APIs from `uia_client.c`.
- **Integration role:** Main API surface consumed by applications using UIAutomation COM; translates COM calls into internal Wine UIA node operations.
- **Risks:** 
  - Large stub surface (`E_NOTIMPL`) across many UIA2+ methods and numerous element properties/pattern APIs.
  - Type checks rely on vtable identity in places, which is fragile outside expected object provenance.
  - Global event handler state requires strict synchronization and cleanup to avoid leaks/stale handlers.
- **Study notes:** Practical implemented path today is strongest around basic element lookup, property fetch (selected properties), tree navigation/find, and focus/automation event hookup; advanced patterns and newer UIA generations are mostly unimplemented.

