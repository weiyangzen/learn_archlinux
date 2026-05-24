# Research: sources/gaming/wine/dlls/mshtml/htmlcurstyle.c

Source group: `group-019077-085788b32a7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mshtml/htmlcurstyle.c`

**Purpose**
- Implements Wine’s COM wrapper for IE-style `currentStyle` over Gecko computed CSS, via `HTMLCurrentStyle`.
- Exposes `IHTMLCurrentStyle`, `IHTMLCurrentStyle2/3/4`, and `IWineCSSProperties` on one object backed by `CSSStyle`.

**Important symbols/configuration**
- `struct HTMLCurrentStyle` embeds `CSSStyle` and holds `HTMLElement *elem`.
- Core accessors: `get_current_style_property()` and `get_current_style_property_var()` delegate to `get_style_property*`.
- `DISPEX_IDISPATCH_IMPL(...)` and `MSCurrentStyleCSSProperties_dispex` define dispatch behavior and compat hooks.
- `HTMLCurrentStyle_Create()` builds object from Gecko `GetComputedStyle`, initializes vtables/dispex, and AddRefs element.
- Cycle-collection hooks: `HTMLCurrentStyle_traverse` / `HTMLCurrentStyle_unlink`.

**Dependencies**
- Gecko DOM/CSS APIs: `nsIDOMDocument_GetDefaultView`, `nsIDOMWindow_GetComputedStyle`.
- Internal mshtml style/dispex infra: `CSSStyle`, `init_css_style`, `MSCSSProperties_init_dispex_info`.
- COM/OLE + Wine diagnostics (`TRACE`, `FIXME`, `WARN`, `ERR`).

**Integration role**
- Acts as bridge from IE COM style APIs to Gecko-computed style values for element consumers.
- QueryInterface routing lets script/COM callers request different current-style interface generations from the same object.

**Risks/gaps**
- Large surface is stubbed (`E_NOTIMPL`) across many legacy properties.
- `IHTMLCurrentStyle2_get_hasLayout` always returns `VARIANT_TRUE` (behavior mismatch risk).
- `get_filter` pulls from `elem->filter` rather than computed style path, so it can diverge from CSS state.
- Any styleid mapping mistakes in shared style layer propagate widely.

**Study notes**
- Follow `get_style_property` / `get_style_property_var` in `htmlstyle.*` to understand type coercion.
- Compare implemented `STYLEID_*` coverage against IE compatibility expectations.
- Check callsites using `IHTMLCurrentStyle2+` for tolerance to `E_NOTIMPL`.

---

### `sources/gaming/wine/dlls/mshtml/htmldoc.c`

**Purpose**
- Core implementation of document object behavior for mshtml: DOM access, events, dynamic dispatch, editing hooks, and multiple IE-era document interfaces.

**Important symbols/configuration**
- Multi-interface document node:
  - `IHTMLDocument2/3/4/5/6/7`
  - `IDocumentSelector`, `IDocumentEvent`, `IDocumentRange`
  - `IMarkupServices`, `IMarkupContainer`, `IDisplayServices`
  - `ISupportErrorInfo`, `IProvideMultipleClassInfo`, plus persistence/OLE/service interfaces in QI path.
- Constructors/lifecycle:
  - `alloc_doc_node`, `create_document_node`, `create_document_fragment`, `detach_document_node`, `get_document_node`.
- Dispatch/compat system:
  - `HTMLDocumentNode_init_dispex_info` adds interfaces/hooks by IE compat mode.
  - Dynamic named-element DISPIDs via `dispid_from_elem_name`, `get_elem_by_name_or_id`, `HTMLDocumentNode_get_dispid/find_dispid/invoke/next_dispid`.
- Key behavior implementations:
  - `get_doc_elem_by_id` emulates IE id/name precedence logic.
  - `document_write` handles `SAFEARRAY` + VARIANT-to-BSTR conversion, then Gecko `Write/Writeln`.
  - `HTMLDocument_open` resets event handlers/listeners after Gecko open.
  - `HTMLDocument_execCommand` maps command strings to `OLECMDID`.
  - Selector APIs (`querySelector*`, `getElementsByClassName`, `getElementsByTagName`).

**Dependencies**
- Heavy Gecko DOM binding usage (`nsIDOMDocument*`, `nsIDOMHTMLDocument*`, `nsIDOMNodeList*`, etc.).
- Win32/COM subsystems: OLE command routing, connection points, `IUri`, WinINet cookies (`InternetSetCookieExW`, `InternetGetCookieExW`).
- Internal mshtml frameworks: event target/dispex, mutation/event init, collections, style sheets, range/selection, plugin host management.

**Integration role**
- Central adapter translating IE COM document semantics into Gecko operations.
- Provides compatibility-mode-specific behavior and scripting surface shape.
- Connects document object into window/event/mutation/plugin subsystems.

**Risks/gaps**
- Very large API surface still `E_NOTIMPL`; behavior differs across interface versions.
- Compatibility-sensitive logic (IE<9 vs IE9+ dispatch/name lookup) is complex and regression-prone.
- Some behavior is intentionally approximate (e.g., `getElementsByName` selector emulation, many FIXME notes).
- Memory/lifecycle complexity: dynamic `elem_vars`, event detach/reinit, script-global linking, multiple ownership paths.

**Study notes**
- Trace compat mode flow: `document_mode`, `lock_document_mode`, and `HTMLDocumentNode_init_dispex_info`.
- Validate dynamic named-property behavior with tests around legacy named elements and enumeration.
- Review event wiring (`set_doc_event/get_doc_event`, `ensure_doc_nsevent_handler`, `doc_init_events`) for open/close/navigation transitions.
- Audit stubs by priority: command/query APIs, media events, markup/display services, and modern DOM methods.

