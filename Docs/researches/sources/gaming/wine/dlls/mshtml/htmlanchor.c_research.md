# Research: sources/gaming/wine/dlls/mshtml/htmlanchor.c

Source group: `group-019076-f2f3c4c67223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mshtml/Makefile.in`
- **Purpose:** Build definition for `mshtml.dll` (Wine’s MSHTML/Trident-compatible layer).
- **Important config:** `MODULE=mshtml.dll`, `IMPORTLIB=mshtml`, version metadata (`6,0,2800,1106`), self-registration enabled (`VER_OLESELFREGISTER=1`).
- **Dependencies:** Heavy Win32/COM imports (`urlmon`, `ole32`, `oleaut32`, `shell32`, etc.) plus delayed network/mail libs (`wininet`, `inetcomm`).
- **Integration role:** Aggregates a large split implementation (DOM elements, navigation, script dispatch, editing, protocol glue, plugin hosting).
- **Risks / study notes:** Delay-imports imply runtime-path sensitivity; `nsembed_EXTRADEFS` injects install data dir and is relevant when debugging Gecko embedding/resource lookup.

## FILE: `sources/gaming/wine/dlls/mshtml/binding.h`
- **Purpose:** Shared navigation/binding contracts between URLMON-style binding and Gecko/XPCOM channels.
- **Important symbols:** `REQUEST_METHOD` (`GET/PUT/POST`), `binding_bom_t`, `nsChannel`, `BSCallback`, `nsChannelBSC`, binding flags (`BINDING_NAVIGATED`, `BINDING_SUBMIT`, etc.).
- **Dependencies:** COM bind interfaces (`IBindStatusCallback`, `IHttpNegotiate2`, etc.), XPCOM channel/stream interfaces, mshtml window/document types.
- **Integration role:** Defines the core structs/functions used by navigation, form submission, redirect handling, URI creation, and response-header processing.
- **Risks / study notes:** Header explicitly requires enum sync with `nsio.c`; many fields track mutable request/response state, so lifetime and ownership correctness are critical.

## FILE: `sources/gaming/wine/dlls/mshtml/blank.htm`
- **Purpose:** Minimal blank document payload (`<HTML></HTML>`), likely for `about:blank`/fallback loads.
- **Dependencies:** None directly.
- **Integration role:** Safe default document body for initialization/reset flows.
- **Risks / study notes:** Intentionally trivial; useful as a known baseline when tracing load-state bugs.

## FILE: `sources/gaming/wine/dlls/mshtml/conpoint.c`
- **Purpose:** Implements COM connection point/container plumbing for mshtml objects/events.
- **Important symbols:** `ConnectionPoint`, `ConnectionPointContainer`, `EnumConnections`; key APIs `Advise`, `Unadvise`, `FindConnectionPoint`, `call_property_onchanged`.
- **Dependencies:** COM connection point interfaces; mshtml internal `cpc_entry_t` metadata tables.
- **Integration role:** Event sink subscription backbone for DOM/host notifications (including `IPropertyNotifySink` paths).
- **Risks / study notes:** `EnumConnections::Skip/Reset/Clone` and container enum are `E_NOTIMPL`; sink storage is growable sparse array without compaction; no explicit locking (assumes caller/thread model).

## FILE: `sources/gaming/wine/dlls/mshtml/dispex.c`
- **Purpose:** Central `IDispatchEx`/`IWineJSDispatchHost` engine for DOM host objects, builtins, dynamic props, and JS bridge behavior.
- **Important symbols:** `dispex_data_t`, `func_info_t`, `dynamic_prop_t`, DISPIDs ranges (`MSHTML_DISPID_CUSTOM_*`, `DISPID_DYNPROP_*`), `ensure_real_info`, `invoke_builtin_prop`, `change_type`.
- **Dependencies:** Registered/public+private typelibs, COM `ITypeInfo` invoke, Wine JS interfaces (`IWineJScript`, `IWineJSDispatch`), Gecko cycle collection hooks.
- **Integration role:** Maps IDL/typeinfo to callable members, handles IE-compat prototype chains, constructor/prototype objects, property enumeration/deletion semantics, and host-object projection into script runtime.
- **Risks / study notes:** Very high complexity and mode-dependent behavior (IE8/IE9+); several `E_NOTIMPL` paths remain; subtle conversion/default-arg/prototype override logic can regress script compatibility easily.

## FILE: `sources/gaming/wine/dlls/mshtml/editor.c`
- **Purpose:** Editing-mode command layer mapping MSHTML/OLE commands to Gecko editor commands.
- **Important symbols:** `NSCMD_*` command strings, `handle_edit_event` key handling, command executors (`exec_*`), `editmode_cmds[]`, `setup_edit_mode`.
- **Dependencies:** Gecko editor/selection/command APIs (`nsIEditor`, `nsIHTMLEditor`, `nsICommandManager`), OLE command IDs, Win32 dialog/resource APIs.
- **Integration role:** Powers rich-text operations (bold/italic/lists/align/colors/font), dirty tracking, hyperlink insertion UI, and edit-mode document lifecycle transitions.
- **Risks / study notes:** Many operations are partial/stubbed (`E_NOTIMPL`/`FIXME`), command-state behavior depends on document readiness, and hyperlink dialog/url handling is legacy/simplistic.

## FILE: `sources/gaming/wine/dlls/mshtml/htmlanchor.c`
- **Purpose:** COM/DOM wrapper for `<a>` plus click-navigation behavior.
- **Important symbols:** `HTMLAnchorElement`, `handle_link_click_event`, `get_target_window`, `navigate_href`, `navigate_href_new_window`.
- **Dependencies:** Gecko `nsIDOMHTMLAnchorElement`; navigation helpers from `binding.h` (`navigate_url`, `navigate_new_window`, URI helpers).
- **Integration role:** Bridges anchor properties to DOM backend and intercepts click/middle-click to execute IE-like navigation/target resolution.
- **Risks / study notes:** Many URL component setters/getters are unimplemented; target/frame resolution paths are partial and sensitive to window attachment state.

## FILE: `sources/gaming/wine/dlls/mshtml/htmlarea.c`
- **Purpose:** COM/DOM wrapper for `<area>` elements with shared link-click behavior.
- **Important symbols:** `HTMLAreaElement`, `HTMLAreaElement_handle_event` invoking `handle_link_click_event`.
- **Dependencies:** Gecko `nsIDOMHTMLAreaElement`; generic HTMLElement/event-target machinery.
- **Integration role:** Adds image-map area link activation into same navigation flow used by anchors.
- **Risks / study notes:** Most API surface is stubbed (`shape`, `coords`, URL parts, focus/blur, etc.); only core `href` handling is materially implemented.

## FILE: `sources/gaming/wine/dlls/mshtml/htmlattr.c`
- **Purpose:** Implements `IHTMLDOMAttribute`, `IHTMLDOMAttribute2`, `IHTMLDOMAttribute3` for real Gecko attrs and synthetic/dispex-backed attributes.
- **Important symbols:** `HTMLDOMAttribute` dual-mode storage (`dom_attr` vs `elem+dispid`/detached `name+value`), `get_specified`, `get_expando`, `cloneNode`, `Attr_dispex`.
- **Dependencies:** dispex property APIs, DOM node wrappers, Gecko `nsIDOMAttr`/`nsIDOMElement`.
- **Integration role:** Attribute collection/member projection layer tying COM DOM attribute semantics to underlying property system.
- **Risks / study notes:** Mixed real/synthetic behavior can diverge; several node tree methods are stub-like no-ops; `get_expando` depends on builtin-ID resolution and compatibility mode.

## FILE: `sources/gaming/wine/dlls/mshtml/htmlbody.c`
- **Purpose:** `<body>` implementation for `IHTMLBodyElement` and `IHTMLTextContainer` with legacy IE color/scroll/event semantics.
- **Important symbols:** color helpers (`nscolor_to_str`, `variant_to_nscolor`, `loose_hex_to_rgb`), body property accessors, `HTMLBodyElement_get_event_prop_target`, `createTextRange`.
- **Dependencies:** Gecko `nsIDOMHTMLBodyElement`, style helpers (`set_elem_style/get_elem_style`), event system, text range creation.
- **Integration role:** Exposes body-specific UI/document behaviors (colors, link colors, scroll mapping, text range, scroll metrics).
- **Risks / study notes:** Large unimplemented area (margins/bgProperties/unload hooks); color conversion is permissive and legacy-biased; some behaviors emulate IE via CSS indirection rather than native attributes.

