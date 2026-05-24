# Research: sources/gaming/wine/dlls/mshtml/pluginhost.h

Source group: `group-019088-0133bdad18cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mshtml/persist.c`
- **Purpose:** Persistence and navigation-state glue for `mshtml` documents/windows: URI/moniker tracking, binding kickoff, ready-state notifications, and COM persistence interfaces (`IPersist*`, `IHlinkTarget`, `IMonikerProp`) for both `HTMLDocumentNode` and `HTMLDocumentObj`.
- **Important symbols/config:**
  - URI/moniker state: `set_current_uri`, `set_current_mon`, `create_uri`, `create_relative_uri`.
  - Binding lifecycle: `prepare_for_binding`, `set_moniker`, `set_download_state`, task procs (`set_progress_proc`, `set_downloading_proc`).
  - Ready-state dispatch: `set_ready_state`, `notif_readystate`.
  - COM vtables: `DocNodePersist*Vtbl`, `DocObjPersist*Vtbl`, and init entrypoints `HTMLDocumentNode_Persist_Init`, `HTMLDocumentObj_Persist_Init`.
  - Uses undocumented shell command IDs (`CMDID_EXPLORER_UPDATEHISTORY`, ShellDocView command IDs).
- **Dependencies:** Heavy COM/OLE (`IOleClientSite`, `IOleCommandTarget`, `IPersist*`, `IHlinkTarget`), URL Moniker/`IUri`, binding stack (`nsChannelBSC`, `load_nsuri`, `start_binding`), Gecko-backed document objects.
- **Integration role:** Core bridge between host/container expectations (IE-like embedding/persistence contracts) and Wine’s Gecko-backed loading/document model.
- **Risks/gaps:**
  - Many methods are `E_NOTIMPL` (`Save*`, `GetCurFile`, history cookies, etc.).
  - `IPersistHistory` format is explicitly non-native-compatible.
  - `DocNodePersistFile_Save` allocates `str` via `get_doc_string` but never frees it (leak).
  - Several `FIXME` paths for ambient properties, host UI handling, drop target usage, script mode nuances.

### `sources/gaming/wine/dlls/mshtml/pluginhost.c`
- **Purpose:** ActiveX/plugin hosting layer for `<object>`/plugin containers, including property bag construction, security checks, COM site interfaces, in-place activation, dynamic dispatch forwarding, and event sink binding.
- **Important symbols/config:**
  - `PluginHost` lifecycle: `create_plugin_host`, `initialize_plugin_object`, `update_plugin_window`, `detach_plugin_host`.
  - Param propagation: `PropertyBag`/`PropertyBag2`, `fill_props`, `load_prop_bag`.
  - Security gates: `check_load_safety`, `check_script_safety` via `IInternetHostSecurityManager`.
  - Script/dispatch bridge: `get_plugin_disp`, `HTMLPluginContainer_get_dispid/invoke/get_prop_desc`.
  - Event wiring: `PHEventSink`, `bind_activex_event`, connection point advise/unadvise.
  - Installation path: `check_codebase`, `install_codebase`, global `install_list` + critical section.
- **Dependencies:** COM ActiveX surface (`IOleObject`, `IOleInPlace*`, `IQuickActivate`, `IConnectionPoint*`, `IProvideClassInfo`), document host security manager, Gecko DOM element access for attributes/params.
- **Integration role:** Main adapter allowing embedded controls to behave like DOM-visible plugin elements with ambient properties, events, and activation semantics.
- **Risks/gaps:**
  - Large unimplemented surface (`E_NOTIMPL` in many site/frame/control methods).
  - `InstallCallback_Release` uses `InterlockedIncrement` instead of decrement (refcount bug/leak risk).
  - Conservative script safety: `DISPID_SECURITYCTX` success path currently returns failure (`FIXME`), likely blocking script access.
  - Global `install_list` grows with no visible cleanup in this unit.
  - Multiple `FIXME("Use ...")` for key interfaces (`IDispatchEx`, `IClientSecurity`, `IOleCommandTarget`, etc.).

### `sources/gaming/wine/dlls/mshtml/pluginhost.h`
- **Purpose:** Public internal declarations for plugin hosting structures/APIs.
- **Important symbols/config:**
  - `PluginHost` struct contains all COM site interfaces, plugin COM pointers (`plugin_unk`, `ip_object`, `disp`), UI state (`hwnd`, `rect`, `ui_active`), doc/container links, and event sink.
  - `HTMLPluginContainer` stores host pointer and dynamic property map (`plugin_prop` array).
  - Exposed functions: `create_plugin_host`, `update_plugin_window`, `detach_plugin_host`, `get_plugin_disp`, `notif_container_change`, `bind_activex_event`, plus container dispatch helpers.
- **Dependencies:** `mshtml` core types (`HTMLElement`, `HTMLDocumentNode`, `DispatchEx`, `property_info`) and COM interface definitions.
- **Integration role:** Contract layer used by other mshtml modules to create/manage plugin instances and surface plugin members/events through DOM dispatch.
- **Risks/gaps:** No behavioral logic here, but the struct exposes many mutable cross-links (`doc`, `element`, `sink`) that require strict lifetime discipline in `.c`.

### `sources/gaming/wine/dlls/mshtml/protocol.c`
- **Purpose:** In-proc protocol factory and handlers for `about:`, `res://`, and placeholder `javascript:` protocol classes used by mshtml.
- **Important symbols/config:**
  - Shared protocol object: `InternetProtocol` (inner unknown + delegating outer unknown for aggregation).
  - Shared factory object: `ProtocolFactory` implementing both `IInternetProtocolInfo` and `IClassFactory`.
  - Implemented handlers:
    - `AboutProtocol_Start`: synthesizes UTF-16 HTML (`<HTML>...</HTML>`) from `about:...`.
    - `ResProtocol_Start`: parses `res://module/type/name`, loads resource bytes, reports MIME via `FindMimeFromData`.
  - `ProtocolFactory_Create` dispatches by CLSID: `CLSID_AboutProtocol`, `CLSID_ResProtocol`, `CLSID_JSProtocol`.
- **Dependencies:** URLMON/WinINet protocol COM interfaces, Win32 resource APIs (`LoadLibraryExW`, `FindResourceW`, `SizeofResource`), MIME detection.
- **Integration role:** Enables mshtml navigation/resource fetches for internal schemes without network stack use.
- **Risks/gaps:**
  - Many protocol root methods are stubs (`Abort`, `Suspend`, `Resume`, `Seek`).
  - JS protocol object creation is `E_NOTIMPL`; only limited protocol-info behavior exists.
  - ProtocolInfo `AddRef/Release` are static no-op style (intentional static factory, but nonstandard lifetime semantics).
  - Some query options/security/domain paths are partially unsupported.

### `sources/gaming/wine/dlls/mshtml/range.c`
- **Purpose:** Text-range and DOM-range support (`IHTMLTxtRange`, partial `IHTMLDOMRange`) plus command handling for range editing operations.
- **Important symbols/config:**
  - `HTMLTxtRange` wraps Gecko `nsIDOMRange`, registered in document `range_list`.
  - Text extraction/normalization pipeline: `wstrbuf_*`, `range_to_string`, whitespace collapsing, `<br>/<hr>` newline mapping.
  - Range movement logic: `rangepoint_t`, forward/back traversal (`rangepoint_next_node/prev_node`), `move_by_chars`, `move_by_words`, `expand`/`move`/`setEndPoint`.
  - Editing commands: `IOleCommandTarget` supports `CGID_MSHTML` `IDM_INDENT` via `exec_indent`.
  - `HTMLDOMRange` and `IMarkupPointer2` exist but are mostly scaffolding with stubs.
- **Dependencies:** Gecko DOM/range interfaces (`nsIDOMRange`, `nsIDOMNode`, `nsISelection`), `DispatchEx` framework, mshtml command IDs.
- **Integration role:** Provides IE-compatible text-range behavior for selection/editing features and script-facing range APIs on top of Gecko.
- **Risks/gaps:**
  - Many methods are `E_NOTIMPL` (`findText`, bookmark/moveToPoint, most `IHTMLDOMRange`, almost all `IMarkupPointer2`).
  - Some traversal helpers are intentionally inefficient (child index search is linear over siblings).
  - Behavior-sensitive whitespace/newline normalization may diverge from native edge cases.

### `sources/gaming/wine/dlls/mshtml/resource.h`
- **Purpose:** Resource ID constants for mshtml UI strings/dialog/menu IDs.
- **Important symbols/config:**
  - Status strings: `IDS_STATUS_DOWNLOADINGFROM`, `IDS_STATUS_DONE`.
  - Dialog/control IDs: prompt dialog IDs, hyperlink dialog IDs (`IDD_HYPERLINK`, `IDC_URL`, `IDC_TYPE`).
  - Misc IDs: `IDS_HTMLDOCUMENT`, `IDS_MESSAGE_BOX_TITLE`, print templates, `IDR_BROWSE_CONTEXT_MENU`.
- **Dependencies:** Standard Win32 resource headers (`windef.h`, `winuser.h`, `commctrl.h`).
- **Integration role:** Shared numeric contract between code and `.rc` resources (status text updates, dialogs, menus).
- **Risks/gaps:** No logic; risk is ID drift/collision if resource script changes without synchronized constants.

