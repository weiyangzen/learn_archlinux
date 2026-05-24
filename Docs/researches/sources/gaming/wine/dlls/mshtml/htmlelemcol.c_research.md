# Research: sources/gaming/wine/dlls/mshtml/htmlelemcol.c

Source group: `group-019079-33ddc7f67aed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mshtml/htmlelemcol.c`
- **Purpose:** Implements `IHTMLElementCollection` as a `DispatchEx` host for DOM element lists (index/name/id lookup, `tags()`, enumeration, dynamic dispatch properties).
- **Important symbols/configuration:** `HTMLElementCollection`, `elem_vector_t`, `HTMLElementCollection_item`, `HTMLElementCollection_tags`, `HTMLElementCollection_get_dispid/invoke`, `create_all_collection`, `create_collection_from_nodelist`, `create_collection_from_htmlcol`, `get_elem_source_index`, `HTMLCollection_dispex`.
- **Dependencies:** COM/IDispatch plumbing (`DispatchEx`, `DISPEX_IDISPATCH_IMPL`), Gecko DOM interfaces (`nsIDOMNode*`, `nsIDOMElement*`, `nsIDOMHTMLCollection*`), node wrappers (`get_node`, `node_addref/release`), compatibility mode checks (`dispex_compat_mode`).
- **Integration role:** Core collection implementation used by elements/forms/doc APIs that expose live/static element sets; also powers JS-style indexed/named property access.
- **Risks/gaps:** Many behaviors are compatibility-branchy and partially stubbed (`put_length` unimplemented). `elem_vector_add/normalize` use `realloc` without null-check. `get_item_idx` returns `S_OK` even for out-of-range (returns `NULL` dispatch), which is intentional-ish but easy to misuse. `get_elem_source_index` is explicitly noted as non-optimized.
- **Study notes:** Dynamic property resolution first parses numeric names, otherwise falls back to id/name scan. Name lookup can return either a single element or a new nested collection depending on match count.

## `sources/gaming/wine/dlls/mshtml/htmlevent.c`
- **Purpose:** Main mshtml event subsystem: event metadata table, listener registration/removal, DOM event object implementations (`Event`, `UIEvent`, `MouseEvent`, `KeyboardEvent`, etc.), legacy IE event object bridge, and dispatch pipeline (capture/target/bubble + default handlers + CP sinks).
- **Important symbols/configuration:** `event_info[]` flags (`EVENT_DEFAULTLISTENER`, `EVENT_BIND_TO_TARGET`, `EVENT_HASDEFAULTHANDLERS`, etc.), `EventTarget`, `DOMEvent` family constructors, `dispatch_event_object`, `call_event_handlers`, `set_event_handler/get_event_handler`, `attach_event/detach_event`, `doc_init_events`, `ensure_doc_nsevent_handler`.
- **Dependencies:** Gecko event interfaces (`nsIDOMEvent*` and typed variants), `DispatchEx`/COM automation, connection point container support, script compilation for inline attributes (`script_parse_event`), document/window integration.
- **Integration role:** Central bridge between Gecko native events and IE-compatible scripting/event semantics for all DOM nodes/windows in this mshtml layer.
- **Risks/gaps:** Large surface of `FIXME`/`E_NOTIMPL` (many event-object properties and newer APIs). Known semantic compromises (`x/y` from `pageX/pageY`, comments noting inexactness). `fire_event` currently sets `cancelled = VARIANT_TRUE` unconditionally (`FIXME`). Lifetime/refcount paths are complex; several helper paths are easy regression points.
- **Study notes:** Dispatch mode split (`DISPATCH_STANDARD`, `DISPATCH_LEGACY`, `DISPATCH_BOTH`) is key to understanding IE `attachEvent`/`on*` quirks vs standards listeners. Compat mode gates interface exposure and behavior extensively (especially pre-IE9).

## `sources/gaming/wine/dlls/mshtml/htmlevent.h`
- **Purpose:** Public internal contract for the event subsystem: `eventid_t`, `DOMEvent` struct shape, creation/dispatch APIs, listener APIs, ns-event bridge hooks, and `event_target_vtbl_t` extension points.
- **Important symbols/configuration:** `eventid_t` enum (must align with `htmlevent.c` table), `DOMEvent` fields (`prevent_default`, propagation flags, `event_obj`), `event_target_vtbl_t` callbacks (`bind_event`, `get_parent_event_target`, `handle_event`, etc.), helper inlines (`set_node_event`, `get_node_event`, `get_node_event_prop_target`).
- **Dependencies:** Types from `mshtml_private.h`, `DispatchEx`, COM interfaces, cycle collection helpers.
- **Integration role:** Shared glue between node/element implementations (e.g., form/frame) and the central event engine.
- **Risks/gaps:** Tight coupling to event table ordering and compat behavior; callback contract must stay synchronized with all element-specific vtbl implementations.

## `sources/gaming/wine/dlls/mshtml/htmlform.c`
- **Purpose:** Implements `IHTMLFormElement`/`IWineHTMLFormPrivate` over Gecko `nsIDOMHTMLFormElement`, including property access, element collection behavior, submit/reset, and submit-event default handling.
- **Important symbols/configuration:** `HTMLFormElement`, `HTMLFormElement_submit`, `HTMLFormElement_get_dispid/invoke` (name/id/index lookup over form controls), `HTMLFormElement_handle_event` (handles `EVENTID_SUBMIT`), `HTMLFormElement_dispex`.
- **Dependencies:** Gecko form APIs (`GetElements`, `GetFormData`, `Submit`, `Reset`), event helpers (`set_node_event/get_node_event`), navigation/binding helpers (`submit_form`, `create_uri`, target-window resolution).
- **Integration role:** Connects DOM form behavior to mshtml dispatch/event pipeline and Wine navigation stack; exposes form controls both via `elements` collection and dynamic properties.
- **Risks/gaps:** Multiple unimplemented members (`dir`, `onreset`, validation/private APIs). POST submit path uses custom flow while GET may delegate to Gecko, so behavior split can diverge. Error handling around submit path is complex and sensitive.
- **Study notes:** For IE<9 compatibility, `get_elements` returns the form object itself; IE9+ returns a real collection from Gecko controls.

## `sources/gaming/wine/dlls/mshtml/htmlframe.c`
- **Purpose:** Implements frame/iframe element COM layers (`IHTMLFrameBase*`, `IHTMLFrameElement3`, `IHTMLIFrameElement*`) and binds child browsing contexts (`content_window`) to DOM elements.
- **Important symbols/configuration:** `HTMLFrameBase`, `set_frame_doc`, `HTMLFrameBase_put_src` (either direct DOM attr set or navigation via `navigate_url`), dynamic dispatch forwarding (`*_get_dispid/get_prop_desc/invoke`) to child window, `HTMLFrameElement_bind_to_tree`, `HTMLIFrame_bind_to_tree`.
- **Dependencies:** Gecko frame/iframe interfaces, outer/inner window creation (`create_outer_window`, `mozwindow_to_window`), navigation/binding, event helpers (`set_node_event/get_node_event` for `onload`).
- **Integration role:** Enables window-like behavior on frame elements (named property forwarding, `contentWindow`, `contentDocument`, readyState) and coordinates embedded window lifecycle.
- **Risks/gaps:** Significant API surface still stubbed (`border`, spacing, many v3 props). Behavior depends on `content_window` availability; many methods fail or return null if not yet bound. Lifecycle coupling between frame element and child window (`frame_element` backlink) is delicate.
- **Study notes:** Both `<frame>` and `<iframe>` share `HTMLFrameBase`; element-specific wrappers mostly differ in Gecko interface used and COM interface exposure.

