# Research: sources/gaming/wine/dlls/mshtml/mshtml_private_iface.idl

Source group: `group-019083-2f68d005491e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mshtml/mshtml_private.h`

- **Purpose**: Central internal header for Wine `mshtml`; defines shared types, object models, dispatch/cycle-collection plumbing, window/document/node structs, and cross-module function contracts.
- **Important symbols/config**:
  - `compat_mode_t`, `compat_mode_info_t`, `compat_mode_info[]` contract.
  - Massive interface/object registries: `TID_LIST`, `PRIVATE_TID_LIST`, `ALL_OBJECTS`, `tid_t`, `object_id_t`.
  - Core dispatch abstraction: `DispatchEx`, `dispex_static_data_t`, `dispex_static_data_vtbl_t`, `MSHTML_DISPID_CUSTOM_*`.
  - Core runtime structs: `HTMLOuterWindow`, `HTMLInnerWindow`, `HTMLDocumentObj`, `HTMLDocumentNode`, `GeckoBrowser`, `EventTarget`, `ConnectionPoint*`.
  - Task/timer/thread infra: `task_t`, `event_task_t`, `thread_data_t`, `push_task`, `set_task_timer`.
- **Dependencies**: Win32/COM headers, Gecko/XPCOM interface headers (`nsiface.h`), Wine containers (`list.h`, `rbtree.h`), private IDL-generated interfaces, JScript dispatch host.
- **Integration role**: The shared ABI-like internal contract across `mutation.c`, `navigate.c`, DOM wrappers, script engine integration, and network/binding layers.
- **Risks**:
  - High coupling and ordering sensitivity (macro-generated IDs and descriptors).
  - Complex lifetime model (COM refcount + Gecko cycle collection + custom unlink/traverse hooks).
  - Broad surface area makes regressions easy when adding interfaces/object IDs.
- **Study notes**:
  - Start from `DispatchEx` + `dispex_static_data_t` and track one object type end-to-end.
  - Then trace `HTMLDocumentNode`/`HTMLInnerWindow` lifecycle and task scheduling APIs.

## `sources/gaming/wine/dlls/mshtml/mshtml_private_iface.idl`

- **Purpose**: Defines hidden/private automation interfaces exposed by Wine `mshtml` (console, crypto, mutation observer, media query list, private DOM/window/form/input/XHR extensions).
- **Important symbols/config**:
  - Private library `MSHTML_private` and UUIDs for `IWine*` interfaces.
  - Explicit `DISPID_*` constants (for compatibility-stable dispatch IDs).
  - Key interfaces: `IWineHTMLWindowPrivate`, `IWineMSHTMLConsole`, `IWineMSHTMLCrypto`, `IWineMSHTMLMutationObserver`, `IWineXMLHttpRequestPrivate`, etc.
- **Dependencies**: `mshtml.idl`, `mshtmdid.h`, `ocidl.idl`, `stdole2.tlb`.
- **Integration role**: Source of generated type info/interface IDs used by `DispatchEx` registration and COM/QI exposure in implementation files.
- **Risks**:
  - `IDispatch`/`VARIANT`-heavy signatures reduce type safety.
  - DISPID changes would break script-facing compatibility.
  - Hidden interfaces can still become de-facto public if relied on by apps/tests.
- **Study notes**:
  - Cross-map each interface to implementation symbols in C (`*_dispex`, vtbls, ctor paths).
  - Verify DISPID alignment between IDL and dispatch hook tables.

## `sources/gaming/wine/dlls/mshtml/mutation.c`

- **Purpose**: Handles document mutation observation, compatibility-mode decisions, script-runner scheduling, and `MutationObserver` object creation.
- **Important symbols/config**:
  - Defines `compat_mode_info[]`.
  - Compat parsing/locking: `parse_ua_compatible`, `parse_compat_version`, `set_document_mode`, `lock_document_mode`, `process_document_response_headers`, `process_meta_element`.
  - Gecko observer bridge: `nsDocumentObserver_*` callbacks and `init_document_mutation`/`release_document_mutation`.
  - Script-runner queueing via `nsRunnable` and `nsIContentUtils_AddScriptRunner`.
  - `MutationObserver` dispatch object: `MutationObserver_dispex`, ctor/value path, but operational methods are stubs.
- **Dependencies**: Gecko/XPCOM document observer interfaces, script/event modules (`htmlscript.h`, `htmlevent.h`), binding layer.
- **Integration role**: Synchronizes Gecko DOM parse/mutation events with IE-style document mode, script execution timing, and ready-state transitions.
- **Risks**:
  - `MutationObserver` core methods are stubbed (`disconnect/observe/takeRecords` incomplete).
  - Heavy reliance on `assert()` for some Gecko calls; failure paths may be harsh.
  - Ordering-sensitive logic (`parser_callback_cnt`, queued scripts, mode lock timing) can cause subtle behavior mismatches.
- **Study notes**:
  - Trace event flow: `BindToDocument`/`AttemptToExecuteScript`/`EndLoad` -> added script runners -> ready-state changes.
  - Validate compatibility decisions for header/meta/doctype combinations.

## `sources/gaming/wine/dlls/mshtml/navigate.c`

- **Purpose**: Main navigation/binding engine bridging URLMon/WinInet callbacks to Gecko channels/listeners and `mshtml` window/document state.
- **Important symbols/config**:
  - Callback framework: `BSCallback` COM interfaces (`IBindStatusCallback`, `IHttpNegotiate2`, `IInternetBindInfo`, `IBindCallbackRedirect`, `IServiceProvider`).
  - Stream bridge: `nsProtocolStream`, `read_stream_data`, BOM detection in `read_stream`.
  - Header/request handling: `parse_headers`, `parse_content_type`, `read_post_data_stream`, `process_response_headers`.
  - Navigation orchestration: `super_navigate`, `navigate_uri`, `navigate_url`, `submit_form`, `navigate_new_window`, fragment/javascript handling.
  - Async task usage for deferred stop/start/navigation steps.
- **Dependencies**: URLMon/WinInet/COM hosting APIs, Gecko channel/listener interfaces, mshtml binding and script modules.
- **Integration role**: Core glue for network/document loading, redirects, host notifications (`BeforeNavigate2`, `NavigateComplete2`), and timing metrics on `HTMLInnerWindow`.
- **Risks**:
  - Concurrency/lifetime hazards (async tasks vs detached windows/binding aborts).
  - Multiple `FIXME`/`E_NOTIMPL` paths in callback interfaces and edge behaviors.
  - Complex manual ownership (BSTR/SAFEARRAY/HGLOBAL/refcount) is error-prone.
- **Study notes**:
  - Start call graph at `navigate_url()` and follow main-content vs frame/new-window branches.
  - Audit redirect and abort paths for state consistency (`nschannel`, list entries, window pointers).

## `sources/gaming/wine/dlls/mshtml/npplugin.c`

- **Purpose**: Implements NPAPI plugin entry points for Wine `mshtml`, primarily mapping plugin instance lifecycle to internal `PluginHost`.
- **Important symbols/config**:
  - Local NPAPI type/enum/function table definitions (`NPPluginFuncs`, `NPP_*` callbacks).
  - Implemented paths: `NPP_New`, `NPP_Destroy`, `NPP_SetWindow`, `NP_GetEntryPoints`.
  - Helper bridges: `get_dom_element`, `get_elem_window`.
- **Dependencies**: `pluginhost.h`, Gecko plugin instance interfaces, DOM/window lookup via `mshtml` internals.
- **Integration role**: Legacy plugin compatibility layer connecting NPAPI instance creation to `HTMLPluginContainer` and host window embedding.
- **Risks**:
  - Most stream/event/value/focus callbacks are stubbed or return generic errors.
  - Likely limited real-world NPAPI compatibility due to unimplemented behavior.
  - Assumes specific container/object wiring; failures degrade to generic NP errors.
- **Study notes**:
  - Pair this file with `pluginhost` implementation to understand actual embedding/control path.
  - Treat NPAPI support as partial/legacy and verify expected plugin scenarios explicitly.

