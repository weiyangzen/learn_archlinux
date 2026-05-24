# Research: sources/gaming/wine/dlls/mshtml/htmllocation.c

Source group: `group-019080-b130450e0c48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mshtml/htmlgeneric.c`
- **Purpose:** Implements `IHTMLGenericElement` for unknown/generic HTML elements (`HTMLUnknownElement` dispatch object).
- **Important symbols/config:** `HTMLGenericElement`, `HTMLGenericElement_query_interface`, `HTMLUnknownElement_dispex`, `HTMLGenericElement_Create`, `NodeImplVtbl` with `CLSID_HTMLGenericElement`.
- **Dependencies:** Core `HTMLElement`/`HTMLDOMNode` infrastructure, `DispatchEx`/dispex metadata, event target vtable wiring.
- **Integration role:** Fallback element type when no specialized element handler exists; still participates in standard event/dispatch pipeline.
- **Risks/gaps:** `get_recordset` and `namedRecordset` are hard `E_NOTIMPL`; script compat for legacy data-binding APIs is incomplete.
- **Study notes:** Good minimal template for adding a new element wrapper: struct embedding `HTMLElement`, interface vtbl, dispex static data, create function.

### `sources/gaming/wine/dlls/mshtml/htmlhead.c`
- **Purpose:** Hosts multiple head-related element implementations: `HTMLTitleElement`, `HTMLHtmlElement`, `HTMLMetaElement`, `HTMLHeadElement`.
- **Important symbols/config:** `*_Create` constructors, per-element `NodeImplVtbl`, per-element dispex objects (`OBJID_*`), `HTMLHtmlElement_is_settable` blocking `outerText` writes, `HTMLMetaElement_init_dispex_info` hook for `httpEquiv`.
- **Dependencies:** Gecko DOM node APIs (`nsIDOMNode_*`, attribute helpers), shared `HTMLElement_*` ops, dispex compatibility hooks.
- **Integration role:** Maps IE COM APIs for `<title>`, `<html>`, `<meta>`, `<head>` onto Gecko nodes while preserving mshtml dispatch shape.
- **Risks/gaps:** Many setters/getters are `E_NOTIMPL` (`version`, `profile`, most meta setters except `charset`); behavior differs from IE in these areas.
- **Study notes:** `HTMLTitleElement_put/get_text` is a clean example of direct node text-content bridging.

### `sources/gaming/wine/dlls/mshtml/htmlimg.c`
- **Purpose:** Implements `IHTMLImgElement` plus `Image` constructor/factory behavior.
- **Important symbols/config:** `HTMLImg` (`nsimg` cached), implemented properties (`isMap`, `alt`, `src`, `complete`, `align`, `name`, `width`, `height`, load/error/abort handlers), `HTMLImgElement_init_dispex_info` with IE-mode-specific hooks, `Image_dispex` constructor object.
- **Dependencies:** `nsIDOMHTMLImageElement`, URI conversion helpers (`nsuri_to_url`), event binding helpers (`set_node_event`), constructor framework (`struct constructor`, `init_dispatch`).
- **Integration role:** Provides DOM image element behavior and JS `Image(...)` construction semantics in legacy compat modes.
- **Risks/gaps:** Large surface remains `E_NOTIMPL` (file metadata props, maps, legacy media props, `readyState`, etc.); `BLOCKED::` special-casing in `get_src` may surprise callers.
- **Study notes:** `var_to_size` and factory `create` show how variant argument coercion is handled for constructor-like DOM APIs.

### `sources/gaming/wine/dlls/mshtml/htmlinput.c`
- **Purpose:** Large implementation for form controls: `IHTMLInputElement`, `IHTMLInputTextElement`, `IHTMLInputTextElement2`, private `IWineHTMLInputPrivate`, plus `HTMLLabelElement` and `HTMLButtonElement`.
- **Important symbols/config:** `HTMLInputElement` with `nsinput`, selection APIs (`selectionStart/End`, `setSelectionRange`), hooks for disabled/readystate/form/defaultChecked/complete, IE10+ private interface exposure, separate button private interface vtbl.
- **Dependencies:** `nsIDOMHTMLInputElement`, `nsIDOMHTMLButtonElement`, form conversion helpers (`return_nsform`), event helpers, dispex compat mode.
- **Integration role:** Core bridge for text and button-like form behavior, including legacy IE interface layering where text-input interfaces proxy into base input implementation.
- **Risks/gaps:** Many APIs stubbed (`onselect`, image-like props on `<input>`, validation/private form override fields, button validity/private members). Some IE/Gecko semantic mismatches explicitly noted (`maxLength` negative handling, `type` mutation timing).
- **Study notes:** Interface forwarding pattern (`IHTMLInputTextElement_* -> IHTMLInputElement_*`) is important for avoiding duplicated logic while preserving COM surface.

### `sources/gaming/wine/dlls/mshtml/htmllink.c`
- **Purpose:** Implements `IHTMLLinkElement` for `<link>` tags.
- **Important symbols/config:** Fully wired `href/rel/rev/type/media/disabled`, event `onload`, dispex hooks for `stylesheet` and `readystate`, node-level disabled put/get passthrough.
- **Dependencies:** `nsIDOMHTMLLinkElement`, shared event helper API, standard element dispex/event-target plumbing.
- **Integration role:** Enables stylesheet/link metadata manipulation and event hookup through IE-compatible COM interfaces.
- **Risks/gaps:** `readyState`, `onreadystatechange`, `onerror`, `styleSheet` remain `E_NOTIMPL`; feature parity for stylesheet object access is incomplete.
- **Study notes:** Compact example of a “mostly direct Gecko property pass-through” element wrapper.

### `sources/gaming/wine/dlls/mshtml/htmllocation.c`
- **Purpose:** Implements window `location` object (`IHTMLLocation`) including navigation and URL component getters.
- **Important symbols/config:** `navigate_url` usage in `put_href/replace/assign/hash`, `reload_page`, URL parsing/building via `InternetCrackUrlW` and `InternetCreateUrlW`, IE10+ branch in `get_host` using `IUri_GetAuthority`.
- **Dependencies:** Window/document state (`HTMLOuterWindow`, `window->uri`, `window->url`), WinINet URL APIs, `IUri` APIs, binding flags (`BINDING_NAVIGATED`, `BINDING_REPLACE`).
- **Integration role:** Central bridge between script-visible `location` API and internal navigation pipeline.
- **Risks/gaps:** Most component setters (`protocol`, `host`, `hostname`, `port`, `pathname`, `search`) are unimplemented; iframe reload explicitly unsupported (`E_NOTIMPL`).
- **Study notes:** Contains nuanced normalization logic (file URL slash insertion, path slash normalization, host formatting by compat mode).

### `sources/gaming/wine/dlls/mshtml/htmlnode.c`
- **Purpose:** Core DOM node layer: `IHTMLDOMNode`, `IHTMLDOMNode2`, `IHTMLDOMNode3`, private node API, child collection object, and node creation/cache plumbing.
- **Important symbols/config:** `HTMLDOMChildrenCollection` (indexed dispatch + enumerator), `create_node`, `get_node`, `HTMLDOMNode_Init`, dispex hooks gated by compat mode (IE9+ enables node3/private APIs).
- **Dependencies:** Gecko node/list APIs, document-node lookup (`get_document_node`), element/text/comment/attr-specific constructors, event-target/dispex infrastructure.
- **Integration role:** Fundamental translation layer from Gecko DOM objects to Wine mshtml COM wrappers; many element modules depend on this lifecycle and identity mapping.
- **Risks/gaps:** Several node methods are still `E_NOTIMPL` (`removeNode`, `swapNode`, `replaceNode`, namespace helpers); fallback for unknown node types may mask missing specialized behavior.
- **Study notes:** `nsIDOMNode_SetMshtmlNode` + `get_node` cache path is key for wrapper identity and ref-count correctness.

### `sources/gaming/wine/dlls/mshtml/htmlobject.c`
- **Purpose:** Implements `<object>` (`IHTMLObjectElement`, `IHTMLObjectElement2`, private interface) with plugin-container integration, plus `<embed>` (`IHTMLEmbedElement`) skeleton.
- **Important symbols/config:** `HTMLPluginContainer`-based struct layout, `get_plugin_disp`, `create_plugin_host` on `classid` set, custom `iface_wrapper_t` to expose plugin interfaces while preserving COM identity semantics, dispex forwarding through plugin container hooks.
- **Dependencies:** `pluginhost.h` subsystem, `nsIDOMHTMLObjectElement`, `HTMLElement` base helpers, compat-mode-gated private interface.
- **Integration role:** Bridge between DOM object/embed elements and hosted plugin COM/NPAPI-like components.
- **Risks/gaps:** Most object/embed properties are unimplemented; wrapper comment notes COM design compromise; plugin host already-associated path not handled fully.
- **Study notes:** `HTMLObjectElement_query_interface` is a critical advanced path: falls back to plugin QI and wraps external interfaces.

### `sources/gaming/wine/dlls/mshtml/htmlscript.c`
- **Purpose:** Implements `IHTMLScriptElement`, script loading/execution triggers, and script node lifecycle hooks.
- **Important symbols/config:** `put_src` triggers `load_script` when not parsed/binding, `put_text` triggers `doc_insert_script` when attached (or defers via `parse_on_bind`), `get_readyState` via internal `readystate`, `bind_to_tree` callback in node vtbl.
- **Dependencies:** `htmlscript.h` state struct/functions, Gecko `nsIDOMHTMLScriptElement`, window/document script insertion pipeline, event helpers.
- **Integration role:** Connects DOM `<script>` mutations to asynchronous/script-engine execution flow in the document runtime.
- **Risks/gaps:** `htmlFor`, `event`, and some handlers remain unimplemented; behavior around active binding/parsing has explicit guardrails and partial failure paths.
- **Study notes:** Important to track flags `parsed`, `parse_on_bind`, `binding`, and `pending_readystatechange_event` for ordering and duplicate execution prevention.

### `sources/gaming/wine/dlls/mshtml/htmlscript.h`
- **Purpose:** Declares `HTMLScriptElement` state layout and script subsystem entry points.
- **Important symbols/config:** Fields `parsed`, `parse_on_bind`, `pending_readystatechange_event`, `readystate`, `src_text`, weak `binding`; APIs like `load_script`, `doc_insert_script`, `exec_script`, `initialize_script_global`, `bind_event_scripts`.
- **Dependencies:** `activscp.h` (Active Scripting), window/document/script-host types, binding callback type `BSCallback`.
- **Integration role:** Shared contract between script element implementation and broader script engine/bootstrap code.
- **Risks/gaps:** `src_text` lifetime and weak `binding` pointer require strict ownership discipline; comments indicate this is intentionally non-owning in places.
- **Study notes:** Header shows the real integration surface for scripting beyond element methods; useful map for tracing end-to-end script execution flow.

