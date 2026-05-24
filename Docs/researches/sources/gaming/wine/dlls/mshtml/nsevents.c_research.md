# Research: sources/gaming/wine/dlls/mshtml/nsevents.c

Source group: `group-019084-1d94ba8b8b84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mshtml/nsembed.c`

**Purpose**
- Core Gecko embedding bridge for Wine `mshtml`: locates/loads Wine Gecko (`xul.dll`), initializes XPCOM, creates/owns embedded browser instances, maps Gecko interfaces/events to MSHTML/COM behavior, and provides string/variant conversion helpers.

**Important symbols / configuration**
- Gecko/XPCOM contract IDs: `NS_WEBBROWSER_CONTRACTID`, `NS_PREFERENCES_CONTRACTID`, `NS_DOMPARSER_CONTRACTID`, `NS_XMLHTTPREQUEST_CONTRACTID`, etc.
- Gecko package selection: `GECKO_ARCH_STRING`, `GECKO_DIR_NAME`, `GECKO_VERSION[_STRING]`.
- Dynamic XUL entrypoints loaded via `GetProcAddress`: `NS_InitXPCOM2`, string container APIs, allocator APIs, CC hooks.
- Global runtime state: `xul_handle`, `pServMgr`, `pCompMgr`, `cat_mgr`, `profile_directory`, `plugin_directory`, `gecko_path`, `cs_load_gecko`.
- Directory service provider (`nsDirectoryServiceProvider2`) supplies `ProfD` and `APluginsDL`.
- Browser host interfaces implemented on `GeckoBrowser`: `nsIWebBrowserChrome`, `nsIContextMenuListener`, `nsIURIContentListener`, `nsIEmbeddingSiteWindow`, `nsITooltipListener`, `nsIInterfaceRequestor`, `nsISupportsWeakReference`.

**Dependencies**
- Win32/COM: window class/proc, registry, process launch (`control.exe ... install_gecko`), environment/path manipulation.
- Gecko/XPCOM embedding interfaces and serializer/editor/XML/XHR interfaces.
- Internal mshtml integration points from headers: event dispatch, DOM node wrappers, outer-window creation, mutation/nsio init, context menu/tooltip integration, cycle-collection helpers.

**Integration role**
- Boot path: `load_gecko()` finds Gecko in registry/env/system paths (or installs), then `load_xul()` + `init_xpcom()`.
- Per-document/browser path: `create_gecko_browser()` allocates `GeckoBrowser`, wires COM-like vtables, calls `init_browser()` to create embedded `nsIWebBrowser` and container window.
- Teardown path: `detach_gecko_browser()` destroys embedded state and forces cycle collection; `close_gecko()` releases global XPCOM-side resources.
- Utility layer used broadly by mshtml:
- String wrappers: `nsAString_*`, `nsACString_*`.
- Error/result mapping: `map_nsresult`, `return_nsstr`, `variant_to_nsstr`.
- Gecko object factories: `create_nsdomparser`, `create_nsxhr`, `create_nscommand_params`, `create_nsvariant`.

**Risks / sharp edges**
- Threading constraint: `load_gecko()` enforces single-thread Gecko use (`loading_thread`), warns/fails otherwise.
- Dynamic symbol loading is non-fatal per symbol; missing entrypoints may defer failure to later call sites.
- Lifetime/ownership complexity: many manual AddRef/Release transitions and weak-reference handoff points.
- Several interface methods are stubbed (`NS_ERROR_NOT_IMPLEMENTED`), which can cause behavior gaps in host integration.
- Path/env mutation (`PATH`, gecko path normalization) can have side effects across process lifetime.
- Assertions (`assert(nsres == NS_OK)`) can terminate debug builds on unexpected interface failures.

**Study notes**
- Read this file with `mshtml_private.h` struct definitions for `GeckoBrowser` and `HTMLDocumentObj` to understand object graph ownership.
- Follow the create/detach pair (`create_gecko_browser`/`detach_gecko_browser`) as the primary lifecycle spine.
- Track conversion helpers (`variant_to_nsstr`, `return_nsstr_variant`) since they shape many COM-visible semantics.
- For Gecko startup issues, inspect lookup order in `load_gecko()` and version gate in `check_version()` first.

---

## FILE: `sources/gaming/wine/dlls/mshtml/nsevents.c`

**Purpose**
- Central event adapter between Gecko DOM events and Wine mshtml event model.
- Installs document-level listeners, translates Gecko events into MSHTML `DOMEvent` objects, dispatches to document/window/node targets, and implements IE-compat special cases.

**Important symbols / configuration**
- Listener wrapper types: `nsEventListener`, `nsDocumentEventListener`.
- Event dispatch table `doc_event_listeners[]`:
- IDs: blur, focus, keypress, pageshow, pagehide, load, beforeunload, unload.
- Flags: `BUBBLES` (capture choice), `OVERRIDE` (marks `doc->event_vector[...] = TRUE`).
- Core handlers:
- State/focus/UI: `handle_blur`, `handle_focus`, `handle_keypress`.
- Navigation lifecycle: `handle_pageshow`, `handle_pagehide`, `handle_load`, `handle_beforeunload`, `handle_unload`.
- Generic HTML event path: `handle_htmlevent`.
- Listener management API: `init_nsevents`, `release_nsevents`, `add_nsevent_listener`, `detach_nsevent`.

**Dependencies**
- Gecko DOM interfaces: `nsIDOMEventListener`, `nsIDOMEventTarget`, `nsIDOMNode`, etc.
- mshtml internals: event creation/dispatch (`create_event_from_nsevent`, `create_document_event`, `dispatch_event`), scripting hookup, ready-state and timing updates, edit-mode handling, OLE command notifications.
- Win32 focus APIs for doc focus correctness (`GetFocus`, `GetParent`).

**Integration role**
- Acts as per-document event bridge installed by `init_nsevents()`.
- Ensures IE-like behavior where Gecko differs:
- `beforeunload` dispatched to window (not document).
- Synthetic `focusin/focusout` generation around focus/blur.
- `pageshow/pagehide` gated by doc mode and unload status.
- On load completion, coordinates browser host notifications (ready state, status text, title, parse complete/document complete commands).

**Risks / sharp edges**
- Reentrancy/document replacement: handlers explicitly hold window refs and block task processing to survive nested loads.
- Listener lifetime hazards: `doc` pointer is nulled on teardown; callbacks guard but still depend on consistent detach ordering.
- Behavior divergence risk in compatibility logic (`OVERRIDE`, mode checks, manual synthetic events).
- Generic handler falls back between node and window targets; subtle target selection bugs can alter script-observable event paths.
- Several paths intentionally return `NS_OK` on partial failures to keep pipeline running, which can mask upstream issues.

**Study notes**
- Start with `init_nsevents()` and the `doc_event_listeners[]` table to see the installed surface.
- Then follow `handle_load()`; it is the highest-impact integration point (state transitions + host callbacks + event dispatch).
- Compare `handle_beforeunload`/`handle_unload` for unload timing and `unload_sent` guards.
- For focus bugs, inspect `is_doc_child_focus()` and synthetic focusin/focusout block in `handle_htmlevent()`.

