# Research: sources/gaming/wine/dlls/mshtml/htmlstyle.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/mshtml/htmlstyle.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/mshtml/htmlstyle.c/chunk-d6eef8a1192e-00001-of-00002_research.md` |
| 2 | 262144-331393 | `Docs/researches/chunks/sources/gaming/wine/dlls/mshtml/htmlstyle.c/chunk-d6eef8a1192e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d6eef8a1192e-00001-of-00002`

## `sources/gaming/wine/dlls/mshtml/htmlstyle.c` (chunk `00001/00002`)

### Purpose
Implements Wine `mshtml` style handling as a COM bridge between IE-compatible interfaces (`IHTMLStyle*`, `IHTMLCSSStyleDeclaration*`) and the underlying Mozilla/Gecko `nsIDOMCSSStyleDeclaration`.  
This chunk covers the core property mapping, conversion helpers, and a large set of interface method implementations (many complete, many stubbed).

### Important symbols and configuration
- `style_tbl_entry_t` and `style_tbl[]`
  - Central mapping of CSS property name -> `styleid_t`/DISPID mapping + behavior flags.
  - Includes IE-compat metadata (`compat_dispid`, `ATTR_COMPAT_IE10`) and allowed-value whitelists.
  - `C_ASSERT(ARRAY_SIZE(style_tbl) == STYLEID_MAX_VALUE)` enforces table completeness vs enum.
- Flags controlling per-property conversions:
  - `ATTR_FIX_PX`, `ATTR_FIX_URL`, `ATTR_STR_TO_INT`, `ATTR_HEX_INT`, `ATTR_REMOVE_COMMA`, `ATTR_NO_NULL`, `ATTR_COMPAT_IE10`, `ATTR_BUILTIN_NAME`.
- Lookup/normalization helpers:
  - `lookup_style_tbl()` uses binary search, so table ordering is significant.
  - `get_style_nsname()` strips `-ms-` prefix when mapping to Gecko property names.
- Conversion/set/get pipeline:
  - `var_to_styleval()`, `set_style_property()`, `set_style_property_var()`
  - `get_nsstyle_attr_nsval()`, `get_nsstyle_property()`, `get_nsstyle_property_var()`
  - `nsstyle_to_bstr()` handles old-IE null/comma quirks.
- Legacy quirks:
  - `fix_px_value()` auto-appends `px` in older compatibility modes.
  - `fix_url_value()` normalizes backslashes in `url(...)`.
  - `update_filter()` parses legacy `filter: alpha(opacity=...)` and writes modern `opacity`.
- COM interface coverage in this chunk:
  - `IHTMLStyle`, `IHTMLStyle2..6`, `IWineCSSProperties`.
  - `IHTMLCSSStyleDeclaration` + beginning of `IHTMLCSSStyleDeclaration2`.
  - Many methods forward to generic helpers; many return `E_NOTIMPL` with `FIXME`.

### Dependencies
- Windows/COM infrastructure: `ole2.h`, `VARIANT`, `BSTR`, `DISPID`, `IDispatch`.
- Wine internals: `mshtml_private.h`, `htmlstyle.h`, `dispex_*`, `IWineJSDispatchHost_*`, logging (`TRACE/WARN/FIXME`).
- Gecko DOM bindings: `nsIDOMCSSStyleDeclaration_*`, `nsAString`, `nsresult` mapping.

### Integration role
This file is the style compatibility layer for Wine’s IE DOM emulation:
- Accepts script/COM calls in IE-style interfaces.
- Applies compatibility transformations based on document mode (IE<9, IE10 gating).
- Reads/writes actual CSS values via Gecko DOM APIs.
- Exposes dynamic property behavior via `dispex` and attribute fallback paths.

### Risks and gaps (from this chunk only)
- Large API surface with many `E_NOTIMPL` stubs can break apps expecting full IE behavior.
- Binary-search table requires strict lexical ordering; ordering mistakes can silently break lookup.
- Compatibility-conditional behavior (`IE9/IE10` gates) is easy to regress.
- Manual string/memory handling (`BSTR`, `malloc/free`, `nsAString`) raises leak/corruption risk.
- Legacy parser logic (`update_filter`, background position split on single space) is brittle for complex CSS syntax.
- Some getters/setters ignore or loosely validate parameters (legacy behavior emulation vs strictness tradeoff).

### Study notes
- Treat `style_tbl[]` + flags as the source of truth for supported properties and conversion behavior.
- Follow one property end-to-end (`put_*` -> helper -> ns DOM call) to understand the pattern quickly.
- Pay attention to compat mode branches; many quirks only apply pre-IE9/IE10.
- Next chunk likely continues `IHTMLCSSStyleDeclaration2` methods and object wiring; verify constructor/init and any remaining dispatch plumbing there.

### Chunk 2: `chunk-d6eef8a1192e-00002-of-00002`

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
