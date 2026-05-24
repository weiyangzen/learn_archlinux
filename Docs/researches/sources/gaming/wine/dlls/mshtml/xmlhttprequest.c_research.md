# Research: sources/gaming/wine/dlls/mshtml/xmlhttprequest.c

Source group: `group-019089-ec0eda1c7fb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mshtml/script.c`

- **Purpose:** Core script-hosting layer for `mshtml`: creates/manages ActiveScript engines per window, loads/executes inline and external `<script>`, binds legacy `script[event]` handlers, and exposes script globals (`window`) into engine scope.
- **Important symbols/configuration:** `ScriptHost` (multi-interface COM site), `init_script_engine()`, `create_script_host()`, `doc_insert_script()`, `parse_elem_text()`, `script_parse_event()`, `exec_script()`, `update_browser_script_mode()`. Compatibility-driven mode selection via `COMPAT_MODE_*`, `SCRIPTLANGUAGEVERSION_*`, `SCRIPTPROP_*`.
- **Dependencies:** COM ActiveScript interfaces (`IActiveScript*`, `IObjectSafety`, `IActiveScriptParseProcedure2`), Wine JS extensions (`IWineJScript`, `IWineJSDispatch`), Gecko DOM/binding (`nsIDOM*`, `BSCallback`), event/task subsystem (`push_event_task`), security manager zone checks.
- **Integration role:** Bridges document/window lifecycle with script engine lifecycle; queues script execution during parser callbacks; controls readystatechange/load events for script elements; supports both native JScript-hosted mode and Gecko-script fallback mode.
- **Risks/gaps:** Many `FIXME/E_NOTIMPL` paths (script errors, debug interfaces, command status); encoding detection for downloaded script is heuristic; some behavior depends on engine-specific support for safety/versioning properties; complex state interactions around multiple script engines and global name resolution.
- **Study notes:** Track flow: script element insertion → host selection (`type/language`) → load/parse → `SCRIPTSTATE_STARTED/CONNECTED`. Pay attention to compatibility mode branches (IE8/9/10/11) and to conditions where JScript is intentionally ignored in Gecko mode.

---

### FILE: `sources/gaming/wine/dlls/mshtml/secmgr.c`

- **Purpose:** Implements `IInternetHostSecurityManager` for document-hosted security decisions and custom ActiveX safety confirmation policy.
- **Important symbols/configuration:** `GUID_CUSTOM_CONFIRMOBJECTSAFETY`, `InternetHostSecurityManager_ProcessUrlAction()`, `InternetHostSecurityManager_QueryCustomPolicy()`, `confirm_safety()`, `confirm_safety_load()`.
- **Dependencies:** URLMON security manager (`IInternetSecurityManager_*`), COM safety/category APIs (`IObjectSafety`, `ICatInformation`, `CATID_SafeForScripting`, `CATID_SafeForInitializing`), document/window URL source.
- **Integration role:** Serves as the per-document security delegate queried through service provider (`SID_SInternetHostSecurityManager`); enforces script-safe ActiveX checks before allowing object use.
- **Risks/gaps:** `GetSecurityId` unimplemented; safety logic has FIXME markers (e.g., override-script-safety action); behavior relies on category manager availability and object-reported safety options.
- **Study notes:** The custom policy path activates mainly when URLMON returns `ERROR_NOT_FOUND` and caller asks `GUID_CUSTOM_CONFIRMOBJECTSAFETY`; this is where ActiveX allow/disallow is finalized.

---

### FILE: `sources/gaming/wine/dlls/mshtml/selection.c`

- **Purpose:** Implements IE selection COM wrappers (`IHTMLSelectionObject`, `IHTMLSelectionObject2`) over Gecko `nsISelection`.
- **Important symbols/configuration:** `HTMLSelectionObject` struct, `HTMLSelectionObject_createRange()`, `HTMLSelectionObject_get_type()`, `HTMLSelectionObject_Create()`, `detach_selection()`, `MSSelection_dispex` (`max_compat_mode = COMPAT_MODE_IE10`).
- **Dependencies:** Gecko selection/range APIs (`nsISelection`, `nsIDOMRange`), text range factory (`HTMLTxtRange_Create`), mshtml `DispatchEx` lifecycle/cycle-collection hooks.
- **Integration role:** Provides script-visible selection object behavior and participates in doc-owned selection list for detach/unlink cleanup.
- **Risks/gaps:** `empty`, `clear`, `createRangeCollection`, `typeDetail` mostly unimplemented/stubbed; multi-range support is only warned, not fully handled; XML-document path not implemented.
- **Study notes:** Current type resolution is minimal (`"None"` vs `"Text"`). Range creation forcibly collapses to `<body>` when empty selection exists.

---

### FILE: `sources/gaming/wine/dlls/mshtml/service.c`

- **Purpose:** Service-provider hub for document/node objects; also hosts lightweight/stub implementations for undo manager and edit services.
- **Important symbols/configuration:** `DocNodeServiceProvider_QueryService()`, `DocObjServiceProvider_QueryService()`, `create_undomgr()`, `create_editsvcs()`, `HTMLDocumentNode_Service_Init()`, `HTMLDocumentObj_Service_Init()`.
- **Dependencies:** COM service model (`IServiceProvider`), script host (`get_first_script_site`), security manager interface, document container dispatch, host client `QueryService`.
- **Integration role:** Routes service requests from embedded host/consumers to mshtml internals and fallback client services; lazily instantiates undo/edit service objects.
- **Risks/gaps:** Undo manager and edit services are largely `E_NOTIMPL`; unknown service GUIDs return `E_NOINTERFACE`; some paths return `E_NOTIMPL` when window/context missing.
- **Study notes:** Distinguish node-level vs object-level provider behavior: node provider prioritizes script-site/security/container; object provider adds undo/edit/window-for-binding UI and host client pass-through.

---

### FILE: `sources/gaming/wine/dlls/mshtml/svg.c`

- **Purpose:** Defines SVG DOM element class scaffolding and COM interface exposure for selected SVG element types.
- **Important symbols/configuration:** Base `SVGElement`, specialized `SVGSVGElement`, `SVGCircleElement`, `SVGTSpanElement`, helper `SVGTextContentElement`, factory `create_svg_element()`, multiple `dispex_static_data_t` registrations.
- **Dependencies:** HTMLElement/event-target infrastructure, DispatchEx/QI plumbing, Gecko SVG DOM element pointers (`nsIDOMSVGElement`).
- **Integration role:** Maps tag names (`svg`, `circle`, `tspan`, fallback generic) to mshtml element wrappers and prototype chains.
- **Risks/gaps:** Nearly all SVG-specific methods are `E_NOTIMPL`; interfaces exist mostly for shape/compat surface, not behavior; advanced SVG runtime APIs (geometry, animation, transforms) missing.
- **Study notes:** Useful as a type-system/prototype map, not as functional SVG implementation. Most real behavior still comes from generic HTMLElement paths.

---

### FILE: `sources/gaming/wine/dlls/mshtml/task.c`

- **Purpose:** Thread-local task/event/timer scheduler for mshtml, including hidden window message pump integration.
- **Important symbols/configuration:** `push_task()`, `push_event_task()`, `set_task_timer()/clear_*timer()`, `process_timer()`, `remove_target_tasks()`, `get_thread_data()`, `hidden_proc()`, `WM_PROCESSTASK`, `TIMER_ID`.
- **Dependencies:** Win32 messaging/timers (`PostMessageW`, `SetTimer`, hidden HWND), TLS (`mshtml_tls`), mshtml task/event structs, window blocking state and XHR blocking hooks.
- **Integration role:** Central async execution backbone used by script events, timer APIs, deferred DOM tasks, and sync-XHR event suppression/replay mechanics.
- **Risks/gaps:** Ordering/locking complexity (`tasks_locked`, `blocking_xhr`, `blocking_depth`) is high; starvation or subtle reentrancy bugs are possible if state transitions are wrong; one typo in warning text (`"timet not found"`).
- **Study notes:** Key invariant: timers are paused while tasks are locked or XHR-blocked, then resumed via `unblock_timers()`. `target_magic` is the cleanup anchor for window/object teardown.

---

### FILE: `sources/gaming/wine/dlls/mshtml/view.c`

- **Purpose:** Implements OLE document view/window hosting, UI activation/deactivation, painting, tooltip forwarding, and unload event dispatch across window tree.
- **Important symbols/configuration:** `activate_window()`, `OleDocumentView_*` vtable methods, `ViewObject_*`, `WindowForBindingUI_*`, `send_unload_events()`, server window class `"Internet Explorer_Server"`.
- **Dependencies:** OLE inplace/site/frame interfaces, host UI handler (`IDocHostUIHandler`), Gecko container/focus interfaces, Win32 windowing/tooltip controls, event creation/dispatch.
- **Integration role:** Connects embedded host lifecycle (in-place activation, UI activation, visibility, rect updates) to mshtml+Gecko rendering and event semantics.
- **Risks/gaps:** Many `IViewObjectEx` methods are stubs; unload/pagehide order is manually emulated and sensitive to lifecycle timing; activation code has many conditional COM fallbacks.
- **Study notes:** `send_unload_events()` pre-collects and AddRefs all inner windows to avoid detach races while dispatching interleaved `pagehide`/`unload` events (IE11+ behavior branch).

---

### FILE: `sources/gaming/wine/dlls/mshtml/xmlhttprequest.c`

- **Purpose:** Full XHR/XDomainRequest implementation layer on top of Gecko `nsIXMLHttpRequest`, with IE-compat COM interfaces, event model, response shaping, and constructor plumbing.
- **Important symbols/configuration:** `struct xhr`, `XMLHttpReqEventListener`, `sync_xhr_send()`, `synthesize_pending_events()`, `xhr_open()/xhr_send()/xhr_abort()`, `alloc_xhr()`, `HTMLXMLHttpRequest_*`, `IWineXMLHttpRequestPrivate`, `HTMLXDomainRequest_*`, constructor dispatch metadata (`XMLHttpRequest_dispex`, `XDomainRequest_dispex`).
- **Dependencies:** Gecko XHR/event/channel APIs, mshtml EventTarget/DispatchEx system, task queue (`remove_target_tasks`, pending-xhr event tasks), Wine JS bridge (`IWineJScript_CreateArrayBuffer`), MSXML DOMDocument for legacy `responseXML`.
- **Integration role:** Exposes script-facing XHR constructors and methods in IE modes, normalizes Gecko behavior to IE-compatible readyState/event sequencing (especially for synchronous XHR), supports XDomainRequest restrictions for IE8/IE9/IE10 compatibility.
- **Risks/gaps:** Complex sync-XHR event suppression/synthesis logic can regress ordering semantics; several response modes unimplemented (`document` private path, `blob`, `ms-stream`, `upload`); body send supports only limited VARIANT types; many compatibility branches by document mode.
- **Study notes:** Most subtle logic is around nested/synchronous XHR: events are buffered and later synthesized to preserve single-threaded IE expectations while Gecko runs an internal loop. Track `magic`, `pending_events_magic`, `task_magic`, and `ready_state` carefully.

