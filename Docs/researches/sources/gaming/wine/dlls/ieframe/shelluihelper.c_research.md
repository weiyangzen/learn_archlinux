# Research: sources/gaming/wine/dlls/ieframe/shelluihelper.c

Source group: `group-018898-9b07e016a736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ieframe/intshcut.c`
- **Purpose**: Implements Wine’s `InternetShortcut` COM object for `.url` shortcuts (`IUniformResourceLocatorA/W`, `IPersistFile`, `IPropertySetStorage`).
- **Important symbols/config**: `InternetShortcut` struct, `Unknown_QueryInterface/AddRef/Release`, `PersistFile_Load/Save`, `UniformResourceLocator*_SetUrl/GetUrl/InvokeCommand`, `FMTID_Intshcut`, `PID_IS_ICONFILE`, `PID_IS_ICONINDEX`.
- **Dependencies**: Win32 COM/storage APIs (`StgCreateStorageEx`, `IPropertyStorage`), profile INI APIs (`GetPrivateProfileStringW`), shell/registry (`ShellExecuteExW`, `HKCR\<scheme>\URL Protocol`), Wine helpers (`co_strdup*`, `lock_module`).
- **Integration role**: Bridges `.url` file persistence and launch behavior; on save it triggers `winemenubuilder.exe` (`StartLinkProcessor`) to refresh desktop/menu integration.
- **Risks**:
  - Large surface still incomplete (`IShellLinkA/W` explicitly unsupported, multiple TODOs).
  - `IPersistFile::Save` does not clearly handle `pszFileName == NULL` save-to-current-file semantics.
  - `UniformResourceLocatorA_InvokeCommand` has minimal argument validation.
- **Study notes**: Good reference for Wine’s COM “multi-interface single object” pattern and property-set backing store usage for shortcut metadata.

## FILE: `sources/gaming/wine/dlls/ieframe/navigate.c`
- **Purpose**: Core navigation pipeline for `DocHost` (URL navigation, binding callbacks, pre/post navigation events, errors, history navigation).
- **Important symbols/config**: `BindStatusCallback` (`IBindStatusCallback` + `IHttpNegotiate` + `IHttpSecurity`), `navigate_url`, `navigate_hlink`, `bind_to_object`, `async_doc_navigate`, `handle_navigation_error`, `go_back/go_forward/go_home`, `HlinkFrame_*`.
- **Dependencies**: URLMON/moniker APIs, WinINet status queries (`IWinInetHttpInfo`), registry/shell fallback launcher, mshtml private interfaces (`IHTMLPrivateWindow`), event sink dispatch (`DISPID_BEFORENAVIGATE2`, `DISPID_NAVIGATEERROR`, etc.).
- **Integration role**: Connects `IWebBrowser2::Navigate*` calls (from `webbrowser.c`) to async binding, document activation, host UI status text, and automation events.
- **Risks**:
  - `navigate_bsc` appears to copy POST data from the wrong source (`memcpy(task from post_data pointer)` pattern looks incorrect).
  - `bind_to_object` ends by returning `S_OK` even when internal bind failed paths occur, which can hide errors.
  - Many frame/navigation interfaces are stubs (`E_NOTIMPL`), limiting compatibility with advanced host scenarios.
- **Study notes**: Focus on event ordering (`BeforeNavigate2` -> bind progress -> `NavigateComplete2`/`DocumentComplete`) and how error pages are translated to `res://.../ERROR.HTM?...#orig_url`.

## FILE: `sources/gaming/wine/dlls/ieframe/oleobject.c`
- **Purpose**: OLE embedding/in-place activation implementation for WebBrowser control (`IOleObject`, `IOleInPlaceObject`, `IOleControl`, `IOleInPlaceActiveObject`, `IOleCommandTarget`).
- **Important symbols/config**: `activate_inplace`, `activate_ui`, `create_shell_embedding_hwnd`, `release_client_site`, `EnumOLEVERB`, ambient property handlers (`on_offlineconnected_change`, `on_silent_change`).
- **Dependencies**: OLE client-site/in-place contracts, host window parenting (`SHSetParentHwnd`), DocHost task pump (`WM_DOCHOSTTASK`), command target forwarding to document.
- **Integration role**: Provides lifecycle and windowing glue between embedding container and `DocHost`/document object.
- **Risks**:
  - Many OLE methods remain `E_NOTIMPL`; some containers may require them.
  - Verb enumerator behavior is intentionally quirky and minimal.
  - Activation/deactivation correctness depends heavily on host behavior and partially implemented callbacks.
- **Study notes**: This file is the control-host contract backbone; map it with `webbrowser.c` interface exposure to understand embedding behavior.

## FILE: `sources/gaming/wine/dlls/ieframe/persist.c`
- **Purpose**: Exposes persistence interfaces for WebBrowser control (`IPersistStorage`, `IPersistMemory`, `IPersistStreamInit`).
- **Important symbols/config**: `PersistStorage_GetClassID` (version-based CLSID), `WebBrowser_Persist_Init`.
- **Dependencies**: COM persistence contracts; delegates QI/AddRef/Release to outer WebBrowser object.
- **Integration role**: Satisfies interface availability expected by hosts; mostly placeholder behavior.
- **Risks**:
  - Most methods are stubs (`E_NOTIMPL`/no-op), so real persistence scenarios are largely unsupported.
- **Study notes**: Treat this as interface scaffolding, not functional state serialization.

## FILE: `sources/gaming/wine/dlls/ieframe/resource.h`
- **Purpose**: Resource ID definitions for ieframe UI and status strings.
- **Important symbols/config**: Menu/control IDs (`ID_BROWSE_*`, `IDC_BROWSE_*`), toolbar string IDs, status-format range (`IDS_STATUSFMT_FIRST`, `IDS_*`, `IDS_STATUSFMT_MAXLEN`).
- **Dependencies**: Consumed by resource scripts and runtime string loading (`navigate.c` uses status format IDs).
- **Integration role**: Shared ABI-like constants between compiled code and resources.
- **Risks**:
  - ID drift/mismatch with `.rc` resources can break UI text/menu wiring.
- **Study notes**: `BINDSTATUS_*` mapping to string IDs is implicit and worth verifying when changing progress UI behavior.

## FILE: `sources/gaming/wine/dlls/ieframe/shellbrowser.c`
- **Purpose**: Partial implementation of `IShellBrowser`, `IBrowserService`, `IDocObjectService`, plus `INewWindowManager`.
- **Important symbols/config**: `error_url_frag`, `DocObjectService_FireBeforeNavigate2`, `..._FireNavigateComplete2`, `..._FireDocumentComplete`, `create_browser_service`, `detach_browser_service`.
- **Dependencies**: Event sink dispatch via `call_sink`, mshtml private URL retrieval, `DocHost` navigation state/travel log.
- **Integration role**: Emits host automation events and browser-service surface expected by mshtml/shell integration.
- **Risks**:
  - Vast majority of `IShellBrowser`/`IBrowserService` methods are stubs.
  - Lifecycle-sensitive: methods assume valid `doc_host`; post-detach calls would be hazardous if not externally controlled.
- **Study notes**: Key value is event mediation and error URL normalization (`res://...ERROR.HTM#orig` back to original URL for events).

## FILE: `sources/gaming/wine/dlls/ieframe/shelluihelper.c`
- **Purpose**: Creates `IShellUIHelper2` automation object (used by scripts/host integration points).
- **Important symbols/config**: `ShellUIHelper` struct, `create_shell_ui_helper`, `IShellUIHelper2Vtbl`.
- **Dependencies**: Pure COM/IDispatch interface plumbing.
- **Integration role**: Provides object identity and minimal dispatch surface; behavior methods are mostly placeholders.
- **Risks**:
  - Nearly all methods `E_NOTIMPL`; script compatibility for shell helper features is low.
  - `GetIDsOfNames` always returns unknown-name, so late-bound automation is effectively nonfunctional.
- **Study notes**: This is an interface stub for compatibility presence, not feature completeness.

## FILE: `sources/gaming/wine/dlls/ieframe/urlhist.c`
- **Purpose**: Implements class factory target for `IUrlHistoryStg2`.
- **Important symbols/config**: static singleton `UrlHistoryStg2`, `CUrlHistory_Create`, custom `AddRef/Release` with module lock/unlock.
- **Dependencies**: URL history COM interface definitions, module lifetime hooks.
- **Integration role**: Exposes URL history object class, but without real history backend behavior.
- **Risks**:
  - All functional methods (`AddUrl`, `QueryUrl`, `EnumUrls`, etc.) are `E_NOTIMPL`.
  - Nonstandard constant refcount behavior may surprise strict callers (though common in singleton-style Wine objects).
- **Study notes**: Useful only for interface existence checks currently.

## FILE: `sources/gaming/wine/dlls/ieframe/view.c`
- **Purpose**: Implements `IViewObject2` and `IDataObject` for WebBrowser control.
- **Important symbols/config**: `ViewObject_SetAdvise/GetAdvise`, `DataObject*` methods, `WebBrowser_ViewObject_Init`.
- **Dependencies**: OLE view/data-transfer interfaces; shared WebBrowser sink storage (`sink`, `sink_aspects`, `sink_flags`).
- **Integration role**: Supplies minimal rendering/data-object interface presence for container interoperability.
- **Risks**:
  - `Draw` returns success but is stubbed; rendering expectations from containers may not be met.
  - Most data-transfer methods unimplemented (`E_NOTIMPL`), limiting drag/drop/clipboard scenarios.
- **Study notes**: Advising is the only meaningful implemented behavior here.

## FILE: `sources/gaming/wine/dlls/ieframe/webbrowser.c`
- **Purpose**: Main WebBrowser COM object implementation (`IWebBrowser2` + interface aggregation/dispatch + service provider).
- **Important symbols/config**: `WebBrowser_QueryInterface` interface map, `WebBrowser2Vtbl`, navigation methods (`Navigate/Navigate2` -> `navigate_url`), property/event methods (`DISPID_ON*`), `create_webbrowser`, `WebBrowser_Create/WebBrowserV1_Create`.
- **Dependencies**: `DocHost` subsystem, `HlinkFrame` from `navigate.c`, OLE/control/view/persist initializers from peer files, type-info dispatch (`get_typeinfo`).
- **Integration role**: Central orchestrator exposing ActiveX browser control behavior to hosts and forwarding to document/navigation subsystems.
- **Risks**:
  - Many IWebBrowser2 members are stubs or partial (`Stop`, `GoSearch`, several property getters/setters).
  - `create_webbrowser` path assumes allocation succeeds before dereference (no explicit null check after `calloc`).
  - QueryService handling is narrow; unsupported services/interfaces may break some embedders.
- **Study notes**: Start here for end-to-end control flow: object creation -> interface exposure -> navigation dispatch -> DocHost/event callbacks.

