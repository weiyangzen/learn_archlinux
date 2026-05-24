# Research: sources/gaming/wine/dlls/mshtml/tests/dom.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/mshtml/tests/dom.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/mshtml/tests/dom.c/chunk-2279f8b19f33-00001-of-00002_research.md` |
| 2 | 262144-505474 | `Docs/researches/chunks/sources/gaming/wine/dlls/mshtml/tests/dom.c/chunk-2279f8b19f33-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2279f8b19f33-00001-of-00002`

## File: `sources/gaming/wine/dlls/mshtml/tests/dom.c` (chunk `00001/00002`)

### Purpose
This chunk is the core scaffolding plus a large set of behavioral tests for Wine’s `mshtml` DOM/COM compatibility. It validates IE-like behavior for document, element, attribute, range, selection, form, frame, link/meta/script, image, and collection APIs.

### Important symbols and configuration
- `compat_mode` (`COMPAT_NONE`, `COMPAT_IE9`) and `is_ie9plus`: gate assertions for IE-version-dependent behavior.
- HTML fixtures: `doc_blank*`, `elem_test_str`, `frameset_str`, `doctype_str`, etc., used as deterministic test DOMs.
- `elem_type_t` + `elem_type_infos[]`: central mapping of tag names to expected IID sets, dispatch IID, and CLSID.
- Interface expectation tables: `*_iids` arrays (document, elements, style, selection, attribute collections, SVG, etc.).
- Extensive helper macros/wrappers (`test_*`, `get_*`, `_test_*`): normalize COM calls, HRESULT checks, type checks, DISPIDs, and value assertions with line-aware diagnostics.

### Dependencies
- Heavy COM/ActiveX surface: `mshtml.h`, `docobj.h`, `dispex.h`, `htiface.h`, `objsafe.h`, `mscoree.h`, etc.
- Wine test infra: `wine/test.h`, `mshtml_test.h` (`ok`, `todo_wine`, `broken`, `win_skip`).
- Relies on `CLSID_HTMLDocument` and many `IHTML*`, `IDispatchEx`, `IProvideClassInfo*`, `IMarkup*` interfaces.

### Integration role
- Acts as a conformance/compatibility contract for Wine’s `dlls/mshtml` implementation.
- Encodes expected IE quirks and mode differences, preventing regressions when COM identity, dispatch behavior, attribute collections, selection/range logic, or element-specific properties change.

### Risks and fragility
- Very brittle to engine/version differences; many branches guarded by `compat_mode`, `todo_wine`, and `broken(...)`.
- Monolithic structure and macro-heavy style increase maintenance cost and make failures harder to localize.
- Broad API surface means unrelated engine changes can break many assertions.
- Chunk ends mid-function (`_test_framebase_marginwidth`), so setup/teardown flow and remaining tests are incomplete in this view.

### Study notes
- Read in layers:
1. `elem_type_infos[]` + IID tables (what each node is expected to expose).
2. Generic helpers (`_test_disp*`, `_test_ifaces`, collection/range helpers).
3. Feature blocks (`test_attr_collection*`, `test_txtrange`, form/select/input/link/meta/image/frame tests).
- Track IE9+ divergences explicitly; many expectations intentionally differ by mode.
- For chunk 2, continue from frame-base margin tests and look for final orchestration entrypoints that sequence these helpers into runnable test cases.

### Chunk 2: `chunk-2279f8b19f33-00002-of-00002`

### `sources/gaming/wine/dlls/mshtml/tests/dom.c` (CHUNK: `chunk-2279f8b19f33-00002-of-00002`)

**Purpose**
- This chunk is the core DOM/host-integration regression suite for Wine `mshtml`, focused on IE-like COM behavior, document lifecycle, compatibility modes, and element/interface correctness.
- It validates both API contract details (HRESULTs, VARIANT/BSTR normalization) and object identity/lifetime semantics.

**Important symbols and configuration**
- High-level test entry and orchestration:
  - `START_TEST(dom)`: main test driver; runs many `run_domtest(...)` scenarios.
  - `run_domtest`, `create_doc_with_string`, `set_client_site`, `do_advise`: test harness for loading HTML into `IHTMLDocument2`, attaching client site/view, and waiting for ready-state completion.
- Global mode/state controls:
  - `is_ie9plus`, `compat_mode`, `expected_document_mode`.
  - `notif_doc`, `doc_complete`, `view`, `container_hwnd`.
- Major behavior test groups:
  - Window/navigator/screen/history/XHR/XDR: `test_window`, `test_navigator`, `test_screen`, `test_history`, `test_xmlhttprequest`, `test_xdomainrequest`.
  - Document lifecycle and DOM model: `test_doc_open`, `test_dom_implementation`, `test_docfrag`, `test_create_elems`, `test_replacechild_elems`.
  - Element/property matrices: `test_defaults`, `test_elems`, `test_elems2`, `test_dom_elements`, `test_attr`, `test_stylesheets`, `test_table_elem`, `test_iframe_elem`, `test_form_element`, `test_textarea_element`.
  - Compatibility/document mode: `test_quirks_mode`, `test_document_mode`, `test_document_mode_lock`, `test_document_mode_after_initnew`, `test_attribute_node_across_modes`.
  - Encoding/resource behavior: `test_default_content_charset`.
- Host/container COM stubs:
  - `IOleInPlaceFrame`, `IOleInPlaceSite`, `IOleClientSite`, `IOleDocumentSite` vtables and callbacks emulate embedding host behavior.

**Dependencies**
- COM/Trident interfaces: `IHTMLDocument2..7`, `IHTMLWindow2..7`, `IHTMLElement*`, `IHTMLDOM*`, `IHTMLStyle*`, `IOmNavigator`, `IOmHistory`, `IHTMLPerformance*`, etc.
- OLE hosting: `IOleObject`, `IOleDocument`, `IOleDocumentView`, `IOleCommandTarget`, connection points (`IPropertyNotifySink`).
- Win32/URLMON helpers: `UrlMkSetSessionOption`, `ObtainUserAgentString`, `SystemParametersInfoW`, `GetDeviceCaps`, `GetMessageW` loop.
- Wine test framework macros: `ok`, `todo_wine`, `broken`, `win_skip`, `trace`.

**Integration role**
- Acts as an end-to-end conformance/regression layer for Wine’s `mshtml` implementation.
- Confirms behavior across quirks/standards/IE9+ paths and validates that host embedding semantics (client site, document view, ready-state notifications) interact correctly with DOM APIs.

**Risks and fragility**
- Heavy global mutable state (`compat_mode`, `doc_complete`, process-wide user-agent override) can cause cross-test coupling.
- Message-loop waits for `readyState=="complete"` can hang if notifications fail.
- Environment-sensitive assertions (locale/language, screen metrics, hardened IE/security config, optional interfaces) can be flaky.
- Extensive `todo_wine` / `broken(...)` expectations may mask regressions if not periodically tightened.
- Object identity/refcount checks are strict and may vary across platform/runtime differences.

**Study notes**
- Read the harness path first: `run_domtest` → `create_doc_with_string` → `set_client_site`/`do_advise`.
- Track compat branching by `compat_mode` and `is_ie9plus`; many expected outcomes hinge on those.
- Use this file as behavioral spec for normalization rules (e.g., colors, width/height parsing, URL handling, attribute node semantics across modes).
- Pay special attention to tests that intentionally verify non-obvious legacy behavior (`method vs getter`, `documentMode` locking, detached/attached attribute node behavior).
