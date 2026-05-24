# Research: sources/gaming/wine/dlls/ieframe/ieframe.manifest

Source group: `group-018897-c417e574e35f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ieframe/Makefile.in`
- **Purpose:** Build recipe for `ieframe.dll` and COM registration metadata.
- **Important config/symbols:** `MODULE=ieframe.dll`, `IMPORTLIB=ieframe`, `VER_PRODUCTVERSION=8,00,7601,17601`, `VER_OLESELFREGISTER=1`, `SOURCES` list defining module composition.
- **Dependencies:** Core Win32/COM DLL imports (`urlmon`, `ole32`, `oleaut32`, `shell32`, `comctl32`, etc.).
- **Integration role:** Central wiring point that determines what code/resources/IDL are compiled and linked into IEFrame.
- **Risks:** Missing or stale source/resource entries break build/runtime registration behavior; imported DLL set implies tight COM/OLE coupling.
- **Study notes:** Treat this as the module map; follow listed sources in order to understand subsystem boundaries.

## `sources/gaming/wine/dlls/ieframe/classinfo.c`
- **Purpose:** Implements `IProvideClassInfo2` for `WebBrowser`.
- **Important symbols:** `ProvideClassInfo_*`, `WebBrowser_ClassInfo_Init`, version-sensitive typeinfo selection (`WebBrowser_tid` vs `WebBrowser_V1_tid`), event IID selection (`DIID_DWebBrowserEvents` vs `DIID_DWebBrowserEvents2`).
- **Dependencies:** `get_typeinfo()`, `WebBrowser` struct, COM aggregation via `This->hlink_frame.outer`.
- **Integration role:** Enables host/container introspection and event-source GUID discovery for automation clients.
- **Risks:** `GetGUID` accepts only `GUIDKIND_DEFAULT_SOURCE_DISP_IID`; other requests fail with `E_FAIL`, which may surprise strict callers.
- **Study notes:** Good reference for version-compat behavior between legacy and newer WebBrowser event models.

## `sources/gaming/wine/dlls/ieframe/client.c`
- **Purpose:** Implements `DocHost` client-site side COM interfaces (`IOleClientSite`, `IOleInPlaceSiteEx`, `IOleDocumentSite`, `IOleControlSite`, `IDispatch`, `IServiceProvider`).
- **Important symbols:** `DocHost_ClientSite_Init/Release`, `ClientSite_QueryInterface` multi-interface hub, `ControlSite_TranslateAccelerator`, `ClDispatch_Invoke` ambient property handling, `ClServiceProvider_QueryService`.
- **Dependencies:** OLE DocObject model, `IWebBrowser2`, `IShellBrowser` service factory (`create_browser_service`), `INewWindowManager`.
- **Integration role:** Core host bridge between embedded document object (mshtml/doc) and IEFrame container behavior.
- **Risks:** Many `E_NOTIMPL` stubs (UI activation, coordinate transforms, typeinfo methods) can cause feature gaps; ambient `DISPID_AMBIENT_SILENT` currently mirrors `offline`, likely semantic mismatch.
- **Study notes:** Start from `ClientSite_QueryInterface` to understand what interfaces the document can request from host.

## `sources/gaming/wine/dlls/ieframe/dochost.c`
- **Purpose:** Main document-host orchestration: task queue, ready-state transitions, navigation history, UI handler/command target plumbing, document activation/deactivation lifecycle.
- **Important symbols:** `push_dochost_task/process_dochost_tasks`, `dochost_object_available`, `update_ready_state`, `update_travellog`, `deactivate_document`, `activate_document`, `DocHost_Init/Release`.
- **Dependencies:** COM connection points (`IPropertyNotifySink`), `IHlinkTarget`, `IOleObject`, `IPersistHistory`, container vtable callbacks.
- **Integration role:** Runtime control plane for embedding and driving document objects inside IEFrame/WebBrowser.
- **Risks:** Heavy reliance on async posted tasks + mutable `This->document` introduces ordering sensitivity; several `FIXME` paths imply imperfect readiness/history semantics.
- **Study notes:** Follow event flow: object available -> ready-state updates -> `DISPID_NAVIGATECOMPLETE2`/`DISPID_DOCUMENTCOMPLETE` sinks -> command state updates.

## `sources/gaming/wine/dlls/ieframe/events.c`
- **Purpose:** Implements `IConnectionPointContainer` and `IConnectionPoint` for WebBrowser and property-notify events.
- **Important symbols:** `ConnectionPointContainer_FindConnectionPoint`, `ConnectionPoint_Advise/Unadvise`, `call_sink`, `ConnectionPointContainer_Init/Destroy`.
- **Dependencies:** COM event sink model using `IDispatch` arrays; supports `DIID_DWebBrowserEvents2`, `DIID_DWebBrowserEvents`, `IID_IPropertyNotifySink`.
- **Integration role:** Shared event fanout layer used by `DocHost` and browser automation events.
- **Risks:** Enumerator methods (`Skip/Reset/Clone`) are stubs; cookie/index handling is simple array-slot based and may leave sparse holes.
- **Study notes:** `call_sink` is the actual dispatch fanout point worth instrumenting for event-debug work.

## `sources/gaming/wine/dlls/ieframe/frame.c`
- **Purpose:** Implements `IOleInPlaceFrame` for `DocHost`.
- **Important symbols:** `InPlaceFrame_*`, `DocHost_Frame_Init`; only `SetStatusText` has functional forwarding to container.
- **Dependencies:** Host container callback `set_status_text`.
- **Integration role:** Required OLE in-place frame interface for DocObject embedding contract.
- **Risks:** Most frame methods return `E_NOTIMPL`; menus/border negotiation/modeless handling are incomplete.
- **Study notes:** Minimal scaffold; useful to identify missing in-place UI features.

## `sources/gaming/wine/dlls/ieframe/ie.c`
- **Purpose:** Implements `InternetExplorer` COM object as `IWebBrowser2` + `IExternalConnection` + `IServiceProvider`.
- **Important symbols:** `InternetExplorerVtbl`, `release_extern_ref`, `ExternalConnection_*`, `InternetExplorer_WebBrowser_Init`, `IERefreshElevationPolicy` stub.
- **Dependencies:** `DocHost` navigation/state helpers (`navigate_url`, `go_back`, `refresh_document`, etc.), typeinfo loader.
- **Integration role:** Automation-facing browser object exposed to external COM clients.
- **Risks:** Large surface area of `IWebBrowser2` remains `E_NOTIMPL`; service query logic appears to check `riid` for `SID_SHTMLWindow` (potential bug, expected `guidService` usage).
- **Study notes:** Implemented subset is navigation/visibility/status basics; many app-shell semantics are intentionally incomplete.

## `sources/gaming/wine/dlls/ieframe/ieframe.h`
- **Purpose:** Central internal header defining core structs, vtables, function prototypes, utility helpers, and shared constants.
- **Important symbols:** `DocHost`, `WebBrowser`, `InternetExplorer`, `ConnectionPointContainer`, `IDocHostContainerVtbl`, task queue types, `WM_DOCHOSTTASK`, `tid_t`.
- **Dependencies:** Win32, OLE/DocObject, shell, mshtml hosting interfaces.
- **Integration role:** Contract glue across all `.c` units in the module.
- **Risks:** High coupling; lifecycle/ownership correctness depends on consistent interface addref/release patterns across many structs.
- **Study notes:** Read first when mapping object model; it exposes composition relationships clearly.

## `sources/gaming/wine/dlls/ieframe/ieframe.manifest`
- **Purpose:** Side-by-side manifest for `Wine.Ieframe`.
- **Important config:** Declares dependency on `Microsoft.Windows.Common-Controls` v6.
- **Dependencies:** Comctl32 v6 visual/control behavior.
- **Integration role:** Enables themed/common controls for IE frame UI.
- **Risks:** If manifest isn’t activated, UI may downgrade to legacy controls.
- **Study notes:** Tied to activation context setup in `IEWinMain`.

## `sources/gaming/wine/dlls/ieframe/ieframe.rc`
- **Purpose:** Resource definitions: menus, strings, dialog, bitmap, manifest, registry script.
- **Important symbols:** `IDR_BROWSE_MAIN_MENU`, toolbar/status strings (`IDS_TB_*`), open dialog `IDD_BROWSE_OPEN`, `IDB_IETOOLBAR`, embedded `ieframe.manifest`, `ieframe.rgs`.
- **Dependencies:** `resource.h`, linked bitmap/manifest/rgs assets.
- **Integration role:** Provides runtime UI text/layout/assets and registration payload.
- **Risks:** Menu command IDs must stay aligned with handler code in `iexplore.c`.
- **Study notes:** Cross-check string/menu IDs against `iewnd_OnCommand` and toolbar setup.

## `sources/gaming/wine/dlls/ieframe/ieframe.rgs`
- **Purpose:** Registry script for URL defaults/protocols and class/progid registration-related keys.
- **Important config:** URL prefix mappings, `InternetShortcut` shell open command (`rundll32.exe ieframe.dll,OpenURL %%l`), `.url` association, protocol markers (`http`, `https`, `ftp`, `mailto`).
- **Dependencies:** Applied via `WINE_REGISTRY` resource at registration time.
- **Integration role:** Makes IEFrame participate in URL handling and internet shortcut behavior.
- **Risks:** Registry behavior is platform-sensitive; incorrect command/protocol keys can break URL launch flows.
- **Study notes:** Useful when debugging shell invocation/open-url routing.

## `sources/gaming/wine/dlls/ieframe/ieframe.spec`
- **Purpose:** Export table for `ieframe.dll`.
- **Important symbols:** `IEWinMain` (ordinal 101), COM exports (`DllGetClassObject`, `DllRegisterServer`, etc.), URL/session helpers (`OpenURL`, `SetQueryNetSessionCount`), `IERefreshElevationPolicy`.
- **Dependencies:** Must match implemented entry points and calling conventions.
- **Integration role:** ABI contract for loader/shell/COM clients.
- **Risks:** Spec/signature drift causes load or runtime call failures.
- **Study notes:** Good quick map of externally visible surface.

## `sources/gaming/wine/dlls/ieframe/ieframe_main.c`
- **Purpose:** DLL entry/com-class factory/type library plumbing.
- **Important symbols:** `DllMain`, `DllGetClassObject`, `DllCanUnloadNow`, `get_typeinfo`, class factories for WebBrowser/WebBrowser_V1/InternetShortcut/CUrlHistory/InternetExplorer/Manager.
- **Dependencies:** Registered SHDocVw type library (`LIBID_SHDocVw`), window class registration functions.
- **Integration role:** Startup/teardown and COM activation backbone for the module.
- **Risks:** Type library load failure degrades automation invocation; global cached `typeinfos[]` must stay consistent with `tid_ids`.
- **Study notes:** `get_typeinfo` is shared by many automation implementations.

## `sources/gaming/wine/dlls/ieframe/ieframe_v1.idl`
- **Purpose:** IDL declarations for legacy/auxiliary coclasses (Internet, CUrlHistory, InternetShortcut).
- **Important symbols:** CLSIDs and threading model declarations; `InternetShortcut` interface set.
- **Dependencies:** `exdisp.idl`, typelib registration generation.
- **Integration role:** COM metadata baseline for old IE-compatible objects.
- **Risks:** IDL/implementation mismatch can break activation or interface expectations.
- **Study notes:** Mostly metadata; runtime behavior lives in corresponding C implementations.

## `sources/gaming/wine/dlls/ieframe/iehtmlwnd.c`
- **Purpose:** Implements a lightweight `IHTMLWindow2` proxy object tied to `DocHost`.
- **Important symbols:** `IEHTMLWindow2Vtbl`, `IEHTMLWindow_Init`, helper `get_window`.
- **Dependencies:** `IHTMLDocument2` parent window retrieval; `DocHost` reference management.
- **Integration role:** Service object used when IEFrame exposes an HTML window interface path.
- **Risks:** Vast majority of methods are `E_NOTIMPL`; only a few paths (`close`, `get_document`) have behavior.
- **Study notes:** Minimal compatibility shim, not a full window object implementation.

## `sources/gaming/wine/dlls/ieframe/ietoolbar.bmp`
- **Purpose:** Bitmap strip resource for toolbar button images used by IE frame.
- **Important symbols/config:** Loaded via `IDB_IETOOLBAR`; image width 32-per-button usage implied by toolbar setup.
- **Dependencies:** `create_rebar()`/`ImageList_LoadImageW` in `iexplore.c`.
- **Integration role:** Visual asset for Back/Forward/Stop/Refresh/Home/Print toolbar.
- **Risks:** Binary asset drift can break button indexing or appearance.
- **Study notes:** Authoritative runtime toolbar bitmap; SVG likely source artwork.

## `sources/gaming/wine/dlls/ieframe/ietoolbar.svg`
- **Purpose:** Vector source artwork for toolbar icons.
- **Important symbols/config:** Multi-icon 192x32 sheet with gradients and layered icon groups.
- **Dependencies:** Probably design-time source for generating `ietoolbar.bmp`.
- **Integration role:** Maintainer asset for editing/regenerating toolbar bitmap.
- **Risks:** Runtime does not load SVG directly; inconsistency with bitmap can cause design-source mismatch.
- **Study notes:** Use when updating icon visuals; ensure exported BMP ordering matches `add_tb_button` bitmap indices.

## `sources/gaming/wine/dlls/ieframe/iexplore.c`
- **Purpose:** Internet Explorer frame-window app logic (`IEFrame` class), UI chrome, menu/toolbar/favorites, DDE URL open, and process-style `IEWinMain`.
- **Important symbols:** `IEWinMain`, `create_ie_window`, `create_ie`, `ie_window_proc`, `DocHostContainerVtbl`, DDE handlers (`dde_proc`, `open_dde_url`), menu/toolbar builders.
- **Dependencies:** `DocHost`, `IWebBrowser2`, shell APIs (`SHGetFolderPath`, registry APIs), COM class registration, activation context manifest.
- **Integration role:** Executable-style host loop and window management around the COM browser object.
- **Risks:** Complex lifetime management (`extern_ref`, window show/hide, `obj_cnt`, list tracking) is error-prone; DDE parsing is permissive and legacy.
- **Study notes:** Key runtime path is `IEWinMain` -> class registration -> `create_ie_window` -> message loop -> `WM_DOCHOSTTASK`/navigation UI updates.

