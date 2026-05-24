## CHUNK Notes: `sources/gaming/wine/dlls/mshtml/htmlstyle.c` (chunk-d6eef8a1192e-00002-of-00002)

### Purpose
This chunk implements much of `IHTMLCSSStyleDeclaration2` plumbing for Wine `mshtml`, mapping IE-style COM CSS properties onto internal style helpers and Gecko DOM style objects. It also defines lifecycle/dispatch wiring for `CSSStyle` and `HTMLStyle` objects, including computed-style creation and element inline-style access.

### Important symbols and configuration
- `HTMLCSSStyleDeclaration2_*` methods:
  - Large surface area of CSS2/IE10+ properties.
  - Three implementation tiers visible:
    - `E_NOTIMPL` + `FIXME` (unimplemented).
    - “semi-stub” methods calling `set_style_property*` / `get_style_property*`.
    - fully wired methods using `TRACE` and style helpers (e.g. `transform`, `transition`, `animation`, `perspective`, `msTransition`).
- `HTMLCSSStyleDeclaration2Vtbl`:
  - Central ABI contract: exact method order for COM interface.
  - Contains both implemented and stubbed entries; ordering correctness is critical.
- DispatchEx/COM glue:
  - `CSSStyle_query_interface`, `HTMLStyle_query_interface` expose supported interfaces by IID.
  - `CSSStyle_get_dispid` maps property names via `lookup_style_tbl`, with compatibility split:
    - IE9+ uses `style_entry->dispid`
    - legacy uses `style_entry->compat_dispid`
- Compatibility-mode driven interface composition:
  - `MSCSSProperties_init_dispex_info`, `MSStyleCSSProperties_init_dispex_info`, `CSSStyleDeclaration_init_dispex_info`
  - Adds/removes interface hooks based on `COMPAT_MODE_IE9/10/11`.
- Lifecycle / memory / GC hooks:
  - `CSSStyle_traverse`, `CSSStyle_unlink`, `CSSStyle_destructor`
  - `HTMLStyle_traverse`, `HTMLStyle_unlink`
- Creation and style access helpers:
  - `get_style_from_elem` (tries `nsIDOMElementCSSInlineStyle`, then `nsIDOMSVGElement`)
  - `init_css_style`, `HTMLStyle_Create`, `create_computed_style`
  - `get_elem_style`, `set_elem_style`

### Dependencies
- COM/ActiveX style interfaces: `IHTMLCSSStyleDeclaration(2)`, `IHTMLStyle(1..6)`, `IWineCSSProperties`.
- Gecko/XPCOM DOM interfaces: `nsIDOMCSSStyleDeclaration`, `nsIDOMElementCSSInlineStyle`, `nsIDOMSVGElement`.
- Internal style system:
  - style IDs (`STYLEID_*`)
  - property helpers (`set_style_property`, `get_style_property`, `set_style_property_var`, `get_style_property_var`)
  - NS bridge helpers (`get_nsstyle_property`, `set_nsstyle_property`)
- Dispatch framework:
  - `DispatchEx`, `dispex_info_add_interface`, hook tables, compat mode checks.

### Integration role
- Acts as adapter layer between:
  - IE-compatible scripting surface (DISPID/IHTML* COM interfaces),
  - Wine dispatch/runtime (`DispatchEx`),
  - and actual style backend (`nsIDOMCSSStyleDeclaration`).
- Ensures mode-dependent behavior across IE emulation levels (important for web compatibility).
- Provides object construction paths for both inline style (`HTMLStyle_Create`) and computed style (`create_computed_style`).

### Risks / gaps
- High unimplemented area:
  - Many `IHTMLCSSStyleDeclaration2` members return `E_NOTIMPL`; web apps using these properties may break or silently degrade.
- Partial “semi-stub” behavior:
  - Methods marked “semi-stub” may accept/get values but lack full IE semantics/validation.
- Compat fragility:
  - Small mistakes in hook lists or DISPIDs can cause scripting-visible regressions only in specific IE modes.
- Interface/vtable sensitivity:
  - Any ordering mismatch in `HTMLCSSStyleDeclaration2Vtbl` would be catastrophic for COM callers.
- Element-type coverage:
  - `get_style_from_elem` only handles inline-style-capable DOM element QI paths shown here; unsupported element types return `E_NOTIMPL`.

### Study notes
- Fast path to understand behavior: classify each property by implementation tier (`TRACE` real mapping vs `WARN` semi-stub vs `FIXME` unimplemented).
- For compatibility debugging, inspect:
  - `lookup_style_tbl` entries,
  - `compat_dispid` vs `dispid`,
  - `*_init_dispex_info` hook deltas per `COMPAT_MODE_*`.
- For feature completion, repeated pattern is straightforward:
  1. map property to correct `STYLEID_*`,
  2. choose string vs VARIANT helper,
  3. wire both put/get and ensure vtbl entry consistency.

