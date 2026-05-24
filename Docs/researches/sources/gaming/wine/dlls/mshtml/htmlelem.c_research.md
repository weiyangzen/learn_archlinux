# Research: sources/gaming/wine/dlls/mshtml/htmlelem.c

Source group: `group-019078-4996d0005f81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mshtml/htmlelem.c`

**Purpose**
- Core Wine `mshtml` implementation of Trident-like element behavior on top of Gecko DOM.
- Defines `HTMLElement` creation, COM interface surface (`IHTMLElement`, `IHTMLElement2/3/4/6/7`, selector/traversal/unique-name/private extensions), attribute plumbing, event hookups, geometry APIs (`ClientRect`), and compatibility-mode-dependent dispatch behavior.

**Important symbols and configuration**
- Tag factory:
  - `tag_desc_t`, `tag_descs[]`, `get_tag_desc()` map HTML tag names to specific constructors.
  - `create_element()` and `HTMLElement_Create()` choose specialized vs generic/legacy unknown element paths.
- Compatibility gates:
  - Heavy use of `compat_mode_t` (`COMPAT_MODE_IE8/9/10/11`) in attribute behavior, interface exposure, hooks, and DISPIDs.
  - `HTMLElement_init_dispex_info()` and `Element_init_dispex_info()` are key for per-IE-mode scripting surface.
- Attribute system:
  - `HTMLElement_setAttribute/getAttribute/removeAttribute` blend dynamic `dispex` properties with Gecko `nsIDOMElement_*`.
  - `HTMLAttributeCollection` (`IHTMLAttributeCollection*` 1/2/3/4) emulates named node map behavior across compatibility levels.
- Event system:
  - Many `put_on.../get_on...` accessors use `set_node_event/get_node_event`.
  - `HTMLElement_handle_event()` includes explicit F1 -> HELP event translation.
- Geometry and collections:
  - `HTMLRect`, `HTMLRectCollection` wrap Gecko client rect APIs.
- Modern-ish DOM extras:
  - `IElementSelector` (`querySelector/querySelectorAll`), `IElementTraversal`, `IWineDOMTokenList` (classList-like behavior), namespace-aware attribute APIs in `IHTMLElement6`.

**Dependencies**
- Gecko XPCOM/DOM interfaces (`nsIDOMElement`, `nsIDOMHTMLElement`, `nsIDOMClientRect*`, ranges/fragments, etc.).
- Wine COM/dispatch infrastructure (`DispatchEx`, `dispex_*`, connection points, event target vtables).
- Internal modules referenced via helpers/macros:
  - `mshtml_private.h`, `htmlevent.h`, `htmlstyle.h`
  - helpers like `get_node`, `get_element`, `create_collection_from_*`, `map_nsresult`, `variant_to_nsstr`.

**Integration role**
- This file is a central adapter layer: it translates IE/Trident COM semantics and script dispatch behavior into Gecko DOM calls while preserving version-specific quirks.
- Serves as the main element object implementation consumed by document/node creation, script runtime dispatch, event subsystem, style system, and collection APIs.

**Risks / gaps**
- Large `E_NOTIMPL` surface across `IHTMLElement2/3/6/7` methods and many event properties; behavior coverage is incomplete.
- Subtle correctness issues likely:
  - In `replace_node_by_html()` and `create_nselem_parse()`, `nsIDOMRange_CreateContextualFragment(...)` is called without assigning return to `nsres`, but `nsres` is checked afterward.
  - In `HTMLElement_clone()`, allocation failure path for `new_elem->filter` releases `This` instead of `new_elem` (looks like wrong object release).
- Legacy/compat branching is complex; easy to regress IE-mode-specific scripting semantics.
- Attribute collection behavior intentionally bends normal DISPID stability (comment references native parity), increasing maintenance/test burden.
- Several places rely on `assert(nsres == NS_OK)` instead of graceful failure handling.

**Study notes**
- Focus review/testing around:
  - `setAttribute/getAttribute/removeAttribute` under IE8/9/10/11 modes.
  - `HTMLElement_init_dispex_info()` hook tables and no-attr rules.
  - `HTMLAttributeCollection_get_dispid()` and index/name lookup differences pre/post IE9.
- Cross-check with tests mentioned in comments (e.g., `test_attr_collection_disp`) and event behavior tests.
- Related files worth pairing during study: node/event dispatch (`htmlnode`/event target), attribute node implementation (`HTMLDOMAttribute`), and style wrappers (`htmlstyle`).

