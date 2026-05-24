# Research: sources/gaming/wine/dlls/uiautomationcore/uiautomationcore.spec

Source group: `group-019526-3d9692bf6a27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/uiautomationcore/uia_event.c`
- **Purpose:** Core UIA event subsystem for Wine: registration, advising/unadvising, scope filtering, event dispatch, and WinEvent-to-UIA bridging.
- **Important symbols/configuration:** `uia_event_map` (RB-tree of event-id to lists), `uia_event_thread` (message-only window + WinEvent hook + queue), `struct uia_event` (clientside/serverside union), `uia_event_check_node_within_event_scope()`, `UiaAddEvent/UiaRemoveEvent/UiaRaiseAutomationEvent/UiaEventAddWindow`.
- **Dependencies:** `uia_private.h` contracts; `wine/rbtree` + `wine/list`; COM/UIA interfaces; MSAA bridge helpers (`create_msaa_provider_from_hwnd`, `respond_to_win_event_on_node_provider`); GIT helpers (`register_interface_in_git`, etc.); Win32 hooks/messages.
- **Integration role:** Connects provider-side notifications and Win32 accessibility events to subscribed UIA clients, including cross-thread/apartment dispatch and runtime-id/scope matching.
- **Risks:** Heavy refcount/thread synchronization complexity (`event_map_cs`, `event_thread_cs`, defunct flags) can hide lifetime bugs; several event paths are stubbed (`AddAutomationPropertyChangedEvent`, `AddStructureChangedEvent`, property-changed registration); WinEvent translation covers only a subset.
- **Study notes:** Trace queue flow (`uia_event_queue_push` → event thread loop → `uia_event_thread_process_queue`), then adviser lifecycle (`uia_event_advise_events`, map entry refs), then scope logic (`desktop_subtree_event`, runtime-id ancestry checks).

### FILE: `sources/gaming/wine/dlls/uiautomationcore/uia_ids.c`
- **Purpose:** Static registry/mapping layer from UIA GUIDs to numeric IDs and metadata for properties/events/patterns/control types.
- **Important symbols/configuration:** `default_uia_properties/events/patterns/control_types` (GUID-sorted tables), `*_id_idx[]` permutation arrays for ID→table lookup, `UiaLookupId()`, `uia_*_info_from_id()`.
- **Dependencies:** `uia_private.h` struct definitions; `bsearch` + comparator functions; GUID constants from UIA headers.
- **Integration role:** Canonical ID resolution used throughout event/provider logic (e.g., event metadata lookup for argument type and GUID back-mapping).
- **Risks:** Table/index-array mismatches would silently return wrong metadata; several `AutomationIdentifierType` values are explicitly unimplemented; relies on fixed ID ranges (`*_ID_MIN/MAX`).
- **Study notes:** Validate sorted-by-GUID assumptions and index-array integrity when updating tables; this file is a central correctness point for all ID-based behavior.

### FILE: `sources/gaming/wine/dlls/uiautomationcore/uia_main.c`
- **Purpose:** DLL entrypoint/class factory plumbing plus a few exported UIA utility APIs and lightweight host-provider implementation.
- **Important symbols/configuration:** `huia_module`; reserved object wrappers (`create_uia_object_wrapper`) for stable cross-apartment identity; `hwnd_host_provider` (`UiaHostProviderFromHwnd`); class factory for `CLSID_CUIAutomation`/`CLSID_CUIAutomation8`.
- **Dependencies:** COM (`IClassFactory`, marshaler), UIA interface creation (`create_uia_iface`), Win32 window validation.
- **Integration role:** Front door for COM activation and exported APIs; provides reserved singleton-like values and HWND host proxy behavior consumed by provider/event code.
- **Risks:** Many exported raise APIs are stubbed and return `S_OK` (behavioral gaps masked as success); `UiaClientsAreListening()` always returns `TRUE`.
- **Study notes:** Good first file for entry flow (`DllGetClassObject` → `create_uia_iface`); then inspect stubs to understand missing feature surface.

### FILE: `sources/gaming/wine/dlls/uiautomationcore/uia_private.h`
- **Purpose:** Internal contract header defining shared structs, enums, helper inlines, and cross-module function declarations.
- **Important symbols/configuration:** `struct uia_node`, `struct uia_provider`, `struct uia_event`, provider ordering (`PROV_TYPE_*`), node flags (`NODE_FLAG_*`), event type split (`EVENT_TYPE_CLIENTSIDE/SERVERSIDE`), dynamic array helper `uia_array_reserve`.
- **Dependencies:** UIA public headers, Wine list/RB-tree utilities, COM/UIA types.
- **Integration role:** Shared ABI-like internal boundary for `uia_client`, `uia_event`, `uia_provider`, `uia_utils`, `uia_ids`, and COM client code.
- **Risks:** Tight coupling; changes to struct layout/semantics can cascade across modules; ownership/refcount expectations are implicit and must stay consistent.
- **Study notes:** Treat this as the map before deep-diving C files; especially provider precedence and event union fields.

### FILE: `sources/gaming/wine/dlls/uiautomationcore/uia_provider.c`
- **Purpose:** Provider-side implementation, especially MSAA-to-UIA proxying (`UiaProviderFromIAccessible`) and base HWND provider behavior; includes provider-thread marshaling for `LresultFromObject`.
- **Important symbols/configuration:** `msaa_provider` implementing multiple interfaces (`IRawElementProviderSimple/Fragment/FragmentRoot/ILegacyIAccessibleProvider/IProxyProviderWinEventHandler`); role→control type mapping; provider thread (`provider_thread`, `WM_GET_OBJECT_UIA_NODE`); `UiaReturnRawElementProvider`, `UiaDisconnectProvider`.
- **Dependencies:** MSAA/IAccessible (+ IA2), COM, Win32 messaging/window APIs, helpers from `uia_utils` and `uia_client`.
- **Integration role:** Main bridge from legacy accessibility objects and raw HWNDs into UIA node/provider graph; enables cross-thread node marshaling for WM_GETOBJECT workflows.
- **Risks:** Many ILegacy/fragment/root methods are stubs; complex MSAA identity heuristics (`msaa_acc_compare`) may be fragile; thread/list/RB-tree node tracking must remain consistent to avoid disconnect/lifetime issues.
- **Study notes:** Follow `create_msaa_provider` + interface vtables, then `UiaReturnRawElementProvider` marshaling path, then provider-thread node-map lifecycle.

### FILE: `sources/gaming/wine/dlls/uiautomationcore/uia_utils.c`
- **Purpose:** Shared utility layer for GIT marshaling helpers, cache-request/condition cloning, safearray comparison, runtime-id writing, and HWND map helpers.
- **Important symbols/configuration:** `register_interface_in_git/get_interface_in_git/unregister_interface_in_git`; `write_runtime_id_base` (`UIA_RUNTIME_ID_PREFIX=42`); `uia_cache_request_clone`; `uia_compare_safearrays`; HWND RB-tree map API.
- **Dependencies:** COM GIT (`CLSID_StdGlobalInterfaceTable`), SafeArray/Variant APIs, Wine RB-tree.
- **Integration role:** Foundational helpers consumed by event/provider/client modules for cross-apartment marshaling and runtime-id/scope operations.
- **Risks:** Potential COM object leak concern: GIT instance is created but not visibly released in helper functions; array compare only supports `UIAutomationType_IntArray` (other array types unimplemented).
- **Study notes:** Verify ownership patterns around GIT objects and SafeArray/Variant lifetimes when auditing resource correctness.

### FILE: `sources/gaming/wine/dlls/uiautomationcore/uiautomationcore.spec`
- **Purpose:** Export table for `uiautomationcore` DLL; defines callable entry points and many stubbed APIs.
- **Important symbols/configuration:** Public exports like `UiaAddEvent`, `UiaLookupId`, `UiaProviderFromIAccessible`, `UiaReturnRawElementProvider`; large number of `@ stub` pattern/text APIs.
- **Dependencies:** Must align with implemented symbols in C files and expected Wine/Windows ABI signatures.
- **Integration role:** ABI contract exposed to consumers; indicates implemented vs missing UIA surface area.
- **Risks:** Broad stub coverage means feature gaps at runtime; mismatch between spec signatures and implementation would break calls.
- **Study notes:** Use this as a capability checklist when triaging UIA behavior regressions or missing functionality.

