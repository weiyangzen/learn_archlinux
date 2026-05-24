# Research: sources/gaming/wine/include/mshtml.idl

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/include/mshtml.idl`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/include/mshtml.idl/chunk-cb648b438799-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/include/mshtml.idl/chunk-cb648b438799-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/include/mshtml.idl/chunk-cb648b438799-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/include/mshtml.idl/chunk-cb648b438799-00004-of-00005_research.md` |
| 5 | 1048576-1170574 | `Docs/researches/chunks/sources/gaming/wine/include/mshtml.idl/chunk-cb648b438799-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cb648b438799-00001-of-00005`

## `sources/gaming/wine/include/mshtml.idl` (chunk `00001/00005`)

### Purpose
Defines a large part of Wine’s MSHTML COM/Automation contract (IDL): type library metadata, enums, CLSIDs/SIDs, and dispatch interfaces for DOM/CSS objects so Windows apps can automate/use IE-style `mshtml` APIs.

### Important symbols and configuration
- Library block: `library MSHTML` with `version(4.0)` and UUID `3050F1C5-...`.
- Includes/imports: `mshtmdid.h`, `mshtmcid.h`, `olectl.h`, plus imported IDLs (`ocidl.idl`, `dimm.idl`, `shtypes.idl`, `dispex.idl`) and `stdole2.tlb`.
- `cpp_quote` GUID exports:
  - `CLSID_MHTMLDocument`, `CLSID_XHTMLDocument`, `CLSID_SVGDocument`
  - service IDs like `SID_SEditCommandTarget`, `SID_SHTMLEditHost`, `SID_SHTMLEditServices`
- Build/compat macros:
  - `#ifndef __WIDL__` stubs for `progid`/`vi_progid`
  - `WINE_NO_UNICODE_MACROS` guard around `FindText`
  - `WINE_I..._DISPINTERFACE_DECL` macros generating dispinterface-style declarations.
- Major enums in this chunk:
  - caret/selection/layout/text navigation enums (`POINTER_GRAVITY`, `MOVEUNIT_ACTION`, `SELECTION_TYPE`, etc.)
  - tag mapping enum `ELEMENT_TAG_ID` (many legacy HTML tags)
  - `DomConstructor` enum mapping constructor IDs.
- Major interfaces in this chunk:
  - `IHTMLDOMConstructor`
  - `IHTMLCSSStyleDeclaration` (very large CSS property surface)
  - `IHTMLCSSStyleDeclaration2` (IE/MS-prefixed + newer CSS properties)
  - macro declarations for v3/v4 style interfaces begin in this chunk.

### Dependencies and integration role
- Depends on DISPID and command-ID header sets (`mshtmdid.h`, `mshtmcid.h`) for stable dispatch IDs.
- Provides ABI/API contract consumed by:
  - Wine’s `mshtml` implementation
  - COM automation clients expecting IE-compatible `IDispatch` behavior
  - typelib/proxy/stub generation from IDL.
- Acts as a compatibility boundary: callers use these signatures/IDs; implementation must match exactly.

### Risks / maintenance concerns
- High ABI fragility: changing method order, DISPIDs, UUIDs, or property typing (`BSTR` vs `VARIANT`) can break real apps.
- Large duplicated declaration style (interface + `WINE_..._DISPINTERFACE_DECL` macro) risks drift/inconsistency.
- Heavy legacy/vendor-prefixed CSS (`ms*`, `webkit*`, old IE props) increases long-term maintenance burden.
- This chunk ends mid-macro (`...webkitBackgroundC`), so completeness/consistency must be verified against later chunks.

### Study notes
- For behavioral understanding, pair this IDL with `dlls/mshtml` implementation files and DISPID definitions in `mshtmdid.h`.
- Track which properties are stubs vs fully implemented in runtime code; IDL presence does not imply full feature support.
- In future diffs, prioritize checks on UUID/DISPID stability and cross-interface versioning (`IHTMLCSSStyleDeclaration*`).

### Chunk 2: `chunk-cb648b438799-00002-of-00005`

## Chunk Notes: `sources/gaming/wine/include/mshtml.idl` (chunk `cb648b438799-00002-of-00005`)

### Purpose
This chunk defines a large middle portion of Wine’s `mshtml` COM type library surface: CSS/style objects, computed/current style views, DOM node/attribute/text primitives, and core HTML element automation interfaces. It exists to mirror IE/MSHTML automation contracts for script and native COM clients.

### Important Symbols and Configuration
- **Style interfaces (versioned layering)**:
  - `IHTMLStyle`, `IHTMLStyle2` … `IHTMLStyle6`
  - `DispHTMLStyle` + `HTMLStyle` coclass
  - Includes legacy IE/CSS extensions (`setExpression`, `pixel*`, `pos*`, `layoutGrid*`, `ms*`, `webkit*` prefixed declarations via macros).
- **Computed/current style read-only views**:
  - `IHTMLCurrentStyle`, `IHTMLCurrentStyle2/3/4`
  - `DispHTMLCurrentStyle` + `HTMLCurrentStyle` coclass
  - `DispHTMLW3CComputedStyle` aggregates `WINE_IHTMLCSSSTYLEDECLARATION*_DISPINTERFACE_DECL` macros.
- **DOM core node model**:
  - `IHTMLDOMNode`, `IHTMLDOMNode2`, `IHTMLDOMNode3`
  - Macro packs: `WINE_IHTMLDOMNODE*_DISPINTERFACE_DECL`, `WINE_HTMLDOMNODE_DISPINTERFACE_DECL`
  - Adds namespace-aware and IE9-style node methods (`compareDocumentPosition`, `isSameNode`, IE9 method IDs).
- **Attributes and text nodes**:
  - `IHTMLDOMAttribute`, `IHTMLDOMAttribute2/3`
  - `IHTMLDOMTextNode`, `IHTMLDOMTextNode2`, `HTMLDOMTextNode` coclass
  - Attribute collections `IHTMLAttributeCollection` through `...4` (IE8/IE9 and namespace variants).
- **Element interfaces**:
  - `IHTMLElement`, `IHTMLElement2`, `IHTMLElement3`, `IHTMLElement4` (+ dispinterface macros)
  - Covers events, layout/geometry, dynamic HTML/text insertion, behavior/filter APIs, scrolling, focus, drag/drop, attach/detach event.
- **Other key types**:
  - `IHTMLFiltersCollection`, `IHTMLCSSRule`, `IHTMLRenderStyle`
  - `IHTMLRect`, `IHTMLRect2`, `IHTMLRectCollection`
  - `IDOMDocumentType`, `IHTMLDOMImplementation`, `IHTMLDOMImplementation2`
  - `IHTMLDocumentCompatibleInfo` and collection.

### Dependencies
- Heavy COM/OLE Automation dependency: `IDispatch`, `IUnknown`, `HRESULT`, `BSTR`, `VARIANT`, `VARIANT_BOOL`, numeric Win32 types.
- Relies on many external `DISPID_*` constants and referenced interfaces (`IHTMLStyleSheet`, `IHTMLDocument7`, `IHTMLElementCollection`, etc.) defined elsewhere in the IDL set.

### Integration Role
- This IDL is the contract layer used by Wine/MSHTML to expose IE-compatible automation and DOM behavior to:
  - script engines via dispatch IDs,
  - native COM clients via dual interfaces,
  - generated proxy/stub/type-info artifacts from IDL tooling.

### Risks
- **Contract drift risk**: very large duplicated surface (interface + dispinterface + versioned variants) can desync if IDs/signatures diverge.
- **Compatibility risk**: IE-version-specific overloads (`ie8_*`, `ie9_*`) and hidden/restricted members are easy to mis-implement.
- **Type ambiguity risk**: extensive `VARIANT` usage makes runtime coercion behavior critical.
- **Chunk boundary limits**: this view starts/ends mid-definition, so adjacent macro/interface context may alter interpretation.

### Study Notes
- Read this file as **API strata**, not flat declarations: base → v2/v3/v4… extensions.
- Track behaviors by `DISPID_*` first; names alone are less reliable across IE-era aliases.
- Pay attention to attribute flags (`hidden`, `restricted`, `nonbrowsable`, `defaultvalue`) because they affect scripting/interop exposure.

### Chunk 3: `chunk-cb648b438799-00003-of-00005`

## Chunk Notes: `sources/gaming/wine/include/mshtml.idl` (chunk 3/5)

### Purpose
This chunk defines a large mid-section of Wine’s `mshtml` COM IDL surface, mapping IE-era DOM/HTML/SVG APIs into automation-friendly interfaces (`IDispatch`, `dual`, `oleautomation`) plus matching dispinterfaces/coclasses. It is primarily ABI/contract definition, not behavior.

### Important symbols and configuration
- `IHTMLElement6`, `IHTMLElement7`: newer element APIs (namespace attributes, selector matching, class queries, HTML5/media events, MSPointer/MSGesture/MSAnimation events).
- Macro packs like `WINE_IHTMLELEMENT6_DISPINTERFACE_DECL`, `WINE_IHTMLELEMENT7_DISPINTERFACE_DECL`: generate dispinterface method lists mirroring COM interfaces.
- Composition macros:
  - `WINE_HTMLELEMENT_INTERFACES`, `WINE_HTMLDATAELEMENT_INTERFACES`
  - `WINE_HTMLELEMENT_DISPINTERFACE_DECL`, `WINE_HTMLDATAELEMENT_DISPINTERFACE_DECL`
  These centralize interface inheritance for many coclasses.
- DOM traversal/selection/range APIs:
  - `IElementTraversal`, `IElementSelector`, `IHTMLTxtRange`, `IHTMLDOMRange`, `IHTMLSelection`.
- CSS OM-style contracts:
  - `IHTMLStyleSheet`, `IHTMLStyleSheet2`, `IHTMLStyleSheet4`, `IHTMLStyleSheetRule`, related collections/pages.
- Networking contracts:
  - `IHTMLXMLHttpRequest`, `IHTMLXMLHttpRequest2`, factory and `IEventTarget` exposure on `DispHTMLXMLHttpRequest`.
  - `IHTMLXDomainRequest` and factory.
- Form/control element families:
  - `IHTMLFormElement`, `IHTMLInputElement`/`IHTMLInputTextElement*`, `IHTMLSelectElement`, `IHTMLTextAreaElement`, `IHTMLButtonElement`, `IHTMLOptionElement`.
- SVG COM surface starts here:
  - `ISVGElement`, `ISVGSVGElement`, `ISVGMatrix`, `ISVGTransform*`, animated wrappers (`ISVGAnimated*`), geometry/value types.

### Dependencies
- Heavy COM/OLE types: `HRESULT`, `BSTR`, `VARIANT`, `VARIANT_BOOL`, `IDispatch`, `IUnknown`.
- Cross-interface references to other mshtml contracts: `IHTMLElement`, `IHTMLFormElement`, `IHTMLDOMNode`, `IHTMLCSSRule`, `IHTMLRuleStyle`, `IHTMLRectCollection`, etc.
- Relies on DISPID constants defined elsewhere; this file assumes those IDs are stable.

### Integration role
- Acts as the canonical interface contract between Wine’s `mshtml` implementation and COM clients (scripts, automation users, host apps).
- Bridges legacy IE compatibility layers via versioned methods (`ie8_*`, `ie9_*`, `ms*` prefixed events/APIs).
- Macro composition reduces repetition and keeps coclass exposure aligned with interface families.

### Risks
- ABI fragility: any signature, UUID, or DISPID mismatch can break compatibility.
- Duplication risk between interface and macro-generated dispinterface declarations can drift.
- Mixed legacy/modern API surface (IE-specific, HTML5-era, SVG) increases maintenance burden.
- Many interfaces are partially declared/commented out; implementation gaps may be easy to miss.
- Event/property overload density raises likelihood of subtle binding/dispatch bugs.

### Study notes
- Track patterns: `interface` → `dispinterface` → `coclass` triplets repeat consistently.
- Version markers (`IHTMLElement6/7`, `IHTMLStyleSheet4`, `ie8_`/`ie9_`) indicate compatibility epochs.
- For behavior research, pair these declarations with `mshtml` implementation files and DISPID enum definitions to verify actual support vs declared contract.

### Chunk 4: `chunk-cb648b438799-00004-of-00005`

## `sources/gaming/wine/include/mshtml.idl` (chunk `cb648b438799-00004-of-00005`)

**Purpose**
- Defines a large mid/late portion of Wine’s `mshtml` COM/Automation contract, especially SVG DOM, browser/window/document DOM surfaces, event models, and table/embed/comment element APIs.
- Serves as ABI/type-library source for both vtable interfaces (`interface ... : IDispatch`) and script-facing dispatch interfaces (`dispinterface ...`) plus coclass wiring.

**Important symbols / configuration patterns**
- Heavy use of COM IDL attributes: `[odl]`, `[oleautomation]`, `[dual]`, `[hidden]`, `[noncreatable]`, `[source]`, `[default]`.
- DISPIDs are central (`DISPID_*`) and must stay stable for script compatibility.
- Repeated Wine macro expansions reduce duplication: `WINE_*_DISPINTERFACE_DECL`, `WINE_HTMLELEMENT_INTERFACES`, `WINE_HTMLDOMNODE_DISPINTERFACE_DECL`.
- Versioned interface layering appears throughout:
  - Events: `IHTMLEventObj` → `IHTMLEventObj2..6`
  - Window: `IHTMLWindow2..7`
  - Document: `IHTMLDocument2..8`
- Multiple paired contracts are declared for same functionality:
  - `interface` methods returning `HRESULT` + out params
  - `dispinterface` methods returning direct automation values

**Key dependency surface visible in this chunk**
- Base COM/OLE types: `IDispatch`, `IUnknown`, `VARIANT`, `BSTR`, `VARIANT_BOOL`, `SAFEARRAY`, `LONG_PTR`, `ULONGLONG`.
- Cross-linked DOM types: `IHTMLElement`, `IHTMLElementCollection`, `IHTMLDOMNode*`, `IHTMLStorage`, `IHTMLSelection`, `IHTMLCSSStyleDeclaration`, etc.
- SVG-specific graph: `ISVG*` animated/list/value types used by element interfaces.

**Integration role in Wine/mshtml**
- This is a compatibility boundary file: it defines what embedders, automation clients, and JS-exposed objects can call.
- Connects coclasses to event sources and interfaces (`HTMLWindow2`, `HTMLWindowProxy`, `HTMLDocument`, `HTMLEmbed`, `HTMLCommentElement`, `HTMLTable`, SVG element coclasses).
- Bridges legacy IE behaviors (attachEvent model, `execScript`, `showModalDialog`, `Scriptlet`, `opsProfile`) with newer APIs (`postMessage`, storage, `getComputedStyle`, performance timing, selector/range/event factory APIs).

**Risks / maintenance concerns**
- High drift risk between `interface` and corresponding `dispinterface` signatures due to duplication.
- Binary/script compatibility risk if DISPIDs, UUIDs, argument defaults, or optional/vararg signatures change.
- Security-sensitive legacy APIs are present (`execScript`, clipboard/dataTransfer, cross-window messaging, URL/location setters); behavior mismatches can cause app breakage or policy gaps.
- Large event surface (including many `on*` bindable properties) increases chance of partial implementation inconsistencies.
- This chunk is truncated at `IHTMLTableCell`; surrounding declarations may define additional constraints not visible here.

**Study notes**
- Best reading strategy: follow by subsystem, not linearly:
  1. SVG element/list contracts
  2. Navigator/history/location
  3. Event object generations
  4. Window generations + proxy/event dispinterfaces
  5. Document generations + event dispinterfaces
  6. Element-specific sections (embed/comment/table)
- When implementing/debugging, always cross-check `DISPID_*` consistency across `interface`, `dispinterface`, and coclass exposure.
- Treat numbered interfaces as capability epochs: newer versions add properties/events without replacing earlier COM contracts.

### Chunk 5: `chunk-cb648b438799-00005-of-00005`

### `sources/gaming/wine/include/mshtml.idl` (chunk `cb648b438799-00005-of-00005`)

**Purpose**
- Defines a large COM/Automation surface for Wine’s `mshtml` compatibility layer, especially late-file interfaces for table/script/object/frame/style elements, DOM events, storage, markup/editing services, and private browser hooks.
- This chunk is mostly API contract declarations (IDL), not behavior.

**Important symbols and configuration**
- Interface families:
  - HTML elements: `IHTMLScriptElement(2)`, `IHTMLObjectElement(2)`, `IHTMLDivElement`, `IHTMLParamElement(2)`, `IHTMLFrameBase(2)`, `IHTMLFrameElement3`, `IHTMLIFrameElement(2/3)`, `IHTMLStyleElement(2)`, `IHTMLStorage`.
  - DOM events: `IEventTarget`, `IDOMEvent`, `IDOMUIEvent`, `IDOMMouseEvent`, `IDOMKeyboardEvent`, `IDOMCustomEvent`, `IDOMMessageEvent`, `IDOMProgressEvent`, `IDOMStorageEvent`.
  - Editing/markup internals: `IMarkupServices(2)`, `IMarkupPointer(2)`, `IDisplayServices`, `IHTMLCaret`, `ISelectionServices`, `IHTMLEditServices`, etc.
  - Constructors/parsing/serialization: `IHTMLDOMConstructorCollection`, `IDOMParser`, `IDOMXmlSerializer`.
  - Private browser interfaces: `IHTMLPrivateWindow`, `IWebBrowserPriv`, `IWebBrowserPriv2IE8`, `IWebBrowserPriv2IE9`.
- Dispatch/coclass wiring:
  - Extensive `dispinterface` + `coclass` pairs (`DispHTML*`, `HTML*`) with `uuid`, `hidden`, `noncreatable`, `dual`, `oleautomation`.
- Reuse macros:
  - `WINE_IHTMLFRAMEBASE*_DISPINTERFACE_DECL`, `WINE_IDOMEVENT_DISPINTERFACE_DECL`, etc., used to keep dispatch contract consistency.
- Compatibility naming:
  - IE-version-specific members like `ie8_*`, `ie9_*` indicate intentional legacy/quirks API support.
- Contract anchors:
  - `DISPID_*` constants and interface UUIDs are central ABI/automation compatibility points.

**Dependencies**
- Heavy COM/OLE Automation types: `IUnknown`, `IDispatch`, `BSTR`, `VARIANT`, `VARIANT_BOOL`, `HRESULT`.
- Cross-interface references to other mshtml contracts: `IHTMLWindow2`, `IHTMLDocument2`, `IHTMLStyleSheet`, `IHTMLElement`, `IHTMLFormElement`, etc.
- Platform/browser plumbing types: `IBindCtx`, `IUri`, `IOleCommandTarget`, `HGLOBAL`, Win32 structs/enums (`POINT`, `RECT`, `DWORD`, etc.).

**Integration role**
- Acts as the canonical interface definition that implementation code must match for scripting, embedding, DOM interaction, and editing behavior.
- Bridges IE-era automation/DOM APIs into Wine; consumers likely include script engines, host containers, and browser-control integrations.
- The `local` private interfaces extend beyond public DOM into host/browser navigation control.

**Risks**
- ABI fragility: wrong `DISPID`, signature, or `uuid` breaks automation compatibility.
- Version-mix complexity: IE8/IE9-specific members increase edge-case burden.
- Hidden/commented interfaces suggest partial implementation areas and potential runtime stubs.
- Large constructor/event surfaces raise maintenance risk for incomplete parity.
- `IWebBrowserPriv2IE8` and `IWebBrowserPriv2IE9` share the same UUID here; if intentional, implementation must carefully disambiguate behavior.

**Study notes**
- Treat this file as interface truth; verify behavior in corresponding `mshtml` implementation files rather than here.
- When debugging dispatch issues, start from `DISPID_*` mappings and `dispinterface` declarations.
- For event bugs, follow hierarchy: `IDOMEvent` -> `IDOMUIEvent` -> concrete event interfaces.
- For editor/selection bugs, focus on `IMarkupServices*`, `IMarkupPointer*`, and `ISelectionServices` call flows.
