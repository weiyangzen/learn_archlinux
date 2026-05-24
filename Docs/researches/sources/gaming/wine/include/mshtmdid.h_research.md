# Research: sources/gaming/wine/include/mshtmdid.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/include/mshtmdid.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/include/mshtmdid.h/chunk-09c212bd8214-00001-of-00002_research.md` |
| 2 | 262144-321401 | `Docs/researches/chunks/sources/gaming/wine/include/mshtmdid.h/chunk-09c212bd8214-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-09c212bd8214-00001-of-00002`

## `sources/gaming/wine/include/mshtmdid.h` (CHUNK `00001/00002`)

### Purpose
This header is a large compatibility map of `DISPID_*` constants for Wine’s `mshtml` layer (IE/MSHTML Automation surface).  
It defines numeric dispatch IDs used by COM `IDispatch` for properties, methods, and events across DOM, HTML elements, CSS, SVG, window/document objects, and IE-version-specific extensions.

### Important symbols / configuration
- Base ranges and namespaces:
  - `DISPID_NORMAL_FIRST`, `DISPID_IE8_NORMAL_FIRST`
  - `DISPID_XOBJ_MIN/MAX`, `DISPID_XOBJ_BASE`
  - Derived blocks like `DISPID_HTMLOBJECT`, `DISPID_ELEMENT`, `DISPID_SITE`, `DISPID_OBJECT`, `DISPID_STYLE`, `DISPID_ATTRS`, `DISPID_EVENTS`
- Versioned compatibility bands:
  - `DISPID_IE8_*`, `DISPID_IE9_*`, `DISPID_IE10_*`
  - Used to preserve behavior differences across IE generations.
- CSS/property ID space:
  - Very large `DISPID_A_*` block (standard CSS + `-ms-` + `-webkit-` aliases).
- Event ID spaces:
  - `DISPID_EVPROP_*` (event properties), `DISPID_EVMETH_*` (event method aliases), `DISPID_ON*` legacy events.
- Interface-specific dispatch maps:
  - `DISPID_IHTMLDOCUMENT*`, `DISPID_IHTMLELEMENT*`, `DISPID_IHTMLWINDOW*`, `DISPID_IHTMLSTYLE*`, etc.
- SVG dispatch maps:
  - `DISPID_SVG*` and `DISPID_ISVG*` constants for SVG DOM APIs.
- Behavioral flags:
  - `DLCTL_*` (download/security behavior flags for host/browser control behavior).

### Dependencies
- Implicitly depends on COM/Automation conventions (`IDispatch`, `DISPID` semantics).
- References external constants not defined in this chunk (e.g., `DISPID_VALUE`, `DISPID_NEWENUM`, `DISPID_BACKCOLOR`, `EVENTID_CommonCtrlEvent_*`, `WEBOC_DISPIDBASE`), so it integrates with broader Windows/Wine headers.
- Requires corresponding interface/type definitions elsewhere (`mshtml.idl`, related include files) to be meaningful.

### Integration role
- Core ABI contract layer between Wine `mshtml` implementation and Automation clients (script engines, host apps, embedded browser controls).
- Keeps dispatch IDs stable so runtime name lookup/invocation resolves identically to IE behavior.
- Bridges legacy IE APIs and newer standards-era additions in one contiguous dispatch map.

### Risks
- High regression risk if numeric values/ranges are modified: breaks binary/script compatibility silently.
- Collision risk due to dense offset arithmetic and reused base constants.
- Duplicate/repeated macro definitions appear in this chunk (e.g., repeated `DISPID_RANGE/SELECTION/OPTION`, repeated `DISPID_XDOMAINREQUEST`); likely inherited compatibility baggage, but easy to mishandle during refactors.
- This chunk ends mid-definition (`DISPID_IHTMLTXTRANGE_SC...`), so full context is incomplete until chunk 2 is reviewed.

### Study notes
- Treat this file as a compatibility table, not business logic.
- Best way to reason about it is by families:
  - base ranges -> interface block -> event aliases -> versioned overrides.
- When investigating a runtime dispatch issue, trace:
  1. interface member name -> `DISPID_I...` macro  
  2. alias target (`DISPID_A_*`, `DISPID_EVPROP_*`, etc.)  
  3. numeric base/range origin.

### Chunk 2: `chunk-09c212bd8214-00002-of-00002`

## File: [sources/gaming/wine/include/mshtmdid.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/include/mshtmdid.h) (chunk `chunk-09c212bd8214-00002-of-00002`)

### Purpose
This chunk is the latter part of Wine’s MSHTML DISPID map: a large set of `#define` constants that bind COM/IDispatch property/method names to numeric dispatch IDs for IE/MSHTML interfaces.

### Important symbols and configuration
- Defines DISPIDs for many DOM/HTML interfaces, including:
- `IHTMLTextAreaElement`, `IHTMLInputElement`(+2), `IHTMLSelectElement`(+2/+4), `IHTMLTable*`, `IHTMLScriptElement*`, `IHTMLObjectElement*`, `IHTMLFrame/IFrame*`, `IHTMLStyleElement*`, `IHTMLStorage`.
- Modern/event-facing interfaces:
- `IEventTarget`, `IDOMEvent`, `IDOMUIEvent`, `IDOMMouseEvent`, `IDOMKeyboardEvent`, `IDOMCustomEvent`, `IDOMMessageEvent`, `IDOMProgressEvent`, `IDOMStorageEvent`.
- Document APIs:
- `IDocumentEvent`, `IDocumentSelector`, `IDocumentRange`.
- Performance APIs:
- `IHTMLPerformanceNavigation`, `IHTMLPerformanceTiming`, `IHTMLPerformance`.
- Large constructor-dispatch block:
- `DISPID_IHTMLDOMCONSTRUCTORCOLLECTION_*` maps many constructor names to `DISPID_WINDOW+8001+DomConstructor...`.
- Compatibility/versioned aliases are explicit:
- `...2`, `...3`, `...4` interface generations and `IE8/IE9`-specific DISPIDs.

### Dependencies
- Relies on base numeric macros declared earlier in this header (or related headers), such as `DISPID_INPUT`, `DISPID_TABLE`, `DISPID_DOM*`, `STDPROPID_XOBJ_*`, `DISPID_EVPROP_*`, `DISPID_WINDOW`.
- Tightly coupled to COM automation contracts for MSHTML behavior parity.

### Integration role
- Central ABI contract for dispatch-based invocation in Wine’s MSHTML implementation.
- Used by interface implementations and automation clients to keep property/method lookup stable across element/interface versions.

### Risks
- Numeric mismatch risk: wrong DISPID values cause silent automation breakage (wrong property invoked or invocation failure).
- Cross-version aliasing risk: IE8/IE9-specific constants mixed with baseline interfaces can introduce compatibility regressions if reused incorrectly.
- Maintenance risk: huge macro surface makes accidental collisions or off-by-one shifts hard to detect in review.

### Study notes
- Treat this file as a compatibility table, not logic.
- When debugging automation issues, verify both interface generation (`IHTMLX`, `IHTMLX2`, etc.) and exact DISPID constant family.
- Pay attention to reused base IDs (`STDPROPID_*`, `DISPID_A_*`) versus interface-local offsets (`+N`), since both patterns are used heavily.
