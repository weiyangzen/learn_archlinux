# Research: sources/gaming/wine/dlls/mshtml/htmlstylesheet.c

Source group: `group-019081-29786308cade`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mshtml/htmlselect.c`
- **Purpose:** Implements COM/JS bindings for `<option>` and `<select>` elements, including the global `Option` constructor behavior.
- **Important symbols/config:** `HTMLOptionElement`, `HTMLSelectElement`, `HTMLOptionElementFactory_create`, `Option_dispex`, `HTMLSelectElement_get_dispid/invoke` (numeric index dispatch), IE-mode-gated private interface `IWineHTMLSelectPrivate`.
- **Dependencies:** Gecko DOM interfaces (`nsIDOMHTMLOptionElement`, `nsIDOMHTMLSelectElement`, options collection), `DispatchEx`, mshtml event plumbing (`set_node_event`, `create_enum_variant`), shared node factory (`get_node`, `create_nselem`).
- **Integration role:** Bridges IE-style COM APIs and JS property/index access to Gecko select/option internals; supplies collection-like behavior for `select[index]` and `select.options`.
- **Risks:** Many stubs (`E_NOTIMPL`) for modern/edge behavior; some setters log Gecko failure but still return `S_OK`; `assert(nsres == NS_OK)` paths can hard-fail in debug; `add()` supports limited `before` VARIANT types.
- **Study notes:** Pay attention to compatibility gates (`COMPAT_MODE_IE9/IE10`) and the `defaultSelected` logic preserving `selected` state for WinAPI parity.

## `sources/gaming/wine/dlls/mshtml/htmlstorage.c`
- **Purpose:** Implements `IHTMLStorage` for both `sessionStorage` (in-memory per-origin map) and `localStorage` (XML-backed file store), including storage event propagation.
- **Important symbols/config:** `HTMLStorage`, `session_map_entry`, `MAX_QUOTA=5000000`, `build_session_origin`, `create_html_storage`, dynamic property dispatch (`get_dispid/invoke/delete/next_dispid`), `send_storage_event`.
- **Dependencies:** Wine RB-tree/list/thread data, Win32 file+mutex APIs, `IUri` host/scheme APIs, MSXML `IXMLDOMDocument`, mshtml event task queue.
- **Integration role:** Exposes storage via both method API (`getItem/setItem/...`) and expando-like property access (`storage.foo`), then fans out `storage` events across related windows.
- **Risks:** XML query uses unescaped key interpolation (`item[@name='...']`); many operations repeatedly open/parse XML (performance); local/session origin handling differences are subtle; quota handling is custom and approximate to native.
- **Study notes:** Origin normalization intentionally folds `https` to `http` and lowercases for lookup; localStorage event behavior intentionally skips top window then commits to current window.

## `sources/gaming/wine/dlls/mshtml/htmlstyle.h`
- **Purpose:** Declares core style object structures and shared style-property ID contract.
- **Important symbols/config:** `CSSStyle`, `HTMLStyle`, large `styleid_t` enum (`STYLEID_*`) with explicit sync note against `style_tbl` in `htmlstyle.c`.
- **Dependencies:** `DispatchEx`, Gecko `nsIDOMCSSStyleDeclaration`, multiple IE style interfaces (`IHTMLStyle*`, `IHTMLCSSStyleDeclaration*`, `IWineCSSProperties`).
- **Integration role:** Header-level contract used by style implementation to map COM property access to internal style IDs and Gecko CSS operations.
- **Risks:** Enum/table drift is a high-risk maintenance issue; wrong ordering breaks property mapping semantics.
- **Study notes:** Treat `styleid_t` as ABI-like internal mapping, not a casual enum.

## `sources/gaming/wine/dlls/mshtml/htmlstyleelem.c`
- **Purpose:** Implements `<style>` element interfaces (`IHTMLStyleElement`, `IHTMLStyleElement2`) and stylesheet object exposure.
- **Important symbols/config:** `HTMLStyleElement`, lazy `style_sheet` cache in `get_styleSheet`, `HTMLStyleElement_init_dispex_info` with IE9/IE11 interface/hook differences.
- **Dependencies:** Gecko `nsIDOMHTMLStyleElement`, stylesheet wrapper factory `create_style_sheet`, base element event/property plumbing.
- **Integration role:** Connects DOM `<style>` elements to stylesheet COM objects and element-level event handler properties (`onload`, `onerror`).
- **Risks:** Multiple `E_NOTIMPL` properties (`readyState`, `onreadystatechange`, `disabled`); assertion-based assumptions on Gecko success.
- **Study notes:** IE11 hook config differs from older modes (`stylesheet`/`readyState` attr handling), worth checking when debugging mode-specific behavior.

## `sources/gaming/wine/dlls/mshtml/htmlstylesheet.c`
- **Purpose:** Implements stylesheet objects, stylesheet collections, rule collections, and rule wrappers.
- **Important symbols/config:** `HTMLStyleSheet`, `HTMLStyleSheetsCollection`, `HTMLStyleSheetRulesCollection`, `HTMLStyleSheetRule`, `create_style_sheet*` helpers, `IHTMLStyleSheet4` partial support.
- **Dependencies:** Gecko CSS DOM (`nsIDOMStyleSheetList`, `nsIDOMCSSStyleSheet`, `nsIDOMCSSRuleList`), `DispatchEx` indexed-collection machinery, mshtml DISPIDs.
- **Integration role:** Backend for `document.styleSheets`, `styleElement.styleSheet`, rule enumeration, and limited mutation (`addRule`, `insertRule`, `cssText`).
- **Risks:** Large unimplemented surface (`title`, `disabled`, owner pointers, deleteRule, etc.); `put_cssText` only reliably handles single-rule text; generic HRESULT mapping may obscure root cause.
- **Study notes:** Collection objects support numeric property dispatch (`obj["0"]`) through custom DISPID generation.

## `sources/gaming/wine/dlls/mshtml/htmltable.c`
- **Purpose:** Implements table, row, and cell COM wrappers for HTML table DOM APIs.
- **Important symbols/config:** `HTMLTableCell`, `HTMLTableRow`, `HTMLTable` plus `IHTMLTable/IHTMLTable2/IHTMLTable3`; helper `var2str`; implemented structural ops (`insertRow/deleteRow`, `insertCell/deleteCell`).
- **Dependencies:** Gecko table interfaces (`nsIDOMHTMLTableElement/RowElement/CellElement`), collection wrappers, color/string VARIANT conversion helpers.
- **Integration role:** Provides IE-compatible table object model layered on Gecko with partial attribute/style bridging and collection access.
- **Risks:** Many legacy/advanced methods are stubs (`E_NOTIMPL`), so compatibility gaps are expected; mixed validation/return patterns across methods can produce inconsistent behavior.
- **Study notes:** Implemented functionality is strongest on core structure and basic attrs (`align`, `bgColor`, `cellPadding/Spacing`, `rows`, `tBodies`), weaker on document-ready/pagination/caption-section APIs.

## `sources/gaming/wine/dlls/mshtml/htmltextarea.c`
- **Purpose:** Implements `<textarea>` element bindings and IE10+ private interface skeleton.
- **Important symbols/config:** `HTMLTextAreaElement`, `IWineHTMLTextAreaPrivate`, `is_text_edit = TRUE` in node vtbl, dispex hooks for key properties.
- **Dependencies:** Gecko `nsIDOMHTMLTextAreaElement`, generic HTMLElement/DispatchEx/event plumbing, form conversion helper.
- **Integration role:** Exposes textarea value/defaultValue/readOnly/name/form into COM/JS; participates in generic text-edit classification.
- **Risks:** Significant stubbing (`disabled`, onchange/onselect, rows/cols/wrap, selection/range APIs, private validity APIs); node-level disabled forwarding points to unimplemented method.
- **Study notes:** Compatibility mode adds `IWineHTMLTextAreaPrivate` only for IE10+, but implementation remains placeholder.

## `sources/gaming/wine/dlls/mshtml/htmltextnode.c`
- **Purpose:** Implements text node and comment node wrappers, with shared character-data behavior.
- **Important symbols/config:** `CharacterData` helper, `HTMLDOMTextNode` (`IHTMLDOMTextNode`, `IHTMLDOMTextNode2`), `HTMLCommentElement` (`IHTMLCommentElement`, `IHTMLCommentElement2`), `init_char_data`, `splitText`.
- **Dependencies:** Gecko text/character-data interfaces, core `HTMLDOMNode`/`HTMLElement` machinery, compatibility-mode-specific dispex setup.
- **Integration role:** Central text/comment data mutation path for DOM operations and COM surface, including shared private `IWineHTMLCharacterData`.
- **Risks:** Several character-data mutation methods still stubbed; legacy doctype-comment fallback path does manual string slicing; mixed mode-dependent interface exposure can cause subtle behavior differences.
- **Study notes:** IE9 mode changes prototype/interface composition (CharacterData vs older behavior), so regressions may be compatibility-mode specific.

