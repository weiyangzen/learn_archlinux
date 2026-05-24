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
