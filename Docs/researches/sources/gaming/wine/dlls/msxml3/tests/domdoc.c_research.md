# Research: sources/gaming/wine/dlls/msxml3/tests/domdoc.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msxml3/tests/domdoc.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msxml3/tests/domdoc.c/chunk-cac78e3802c6-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msxml3/tests/domdoc.c/chunk-cac78e3802c6-00002-of-00003_research.md` |
| 3 | 524288-652414 | `Docs/researches/chunks/sources/gaming/wine/dlls/msxml3/tests/domdoc.c/chunk-cac78e3802c6-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cac78e3802c6-00001-of-00003`

## CHUNK: `sources/gaming/wine/dlls/msxml3/tests/domdoc.c` (bytes 0–262144 of 3)

### Purpose
Large Wine conformance test suite for MSXML DOM document behavior across multiple COM classes/versions (`DOMDocument`, `DOMDocument2/3/4/6`, schema cache, XSL template, namespace manager).  
It validates API contracts, return codes, refcount/identity semantics, XML parsing/serialization, XPath/XSLT, whitespace, namespaces, typed values, and persistence.

### Important symbols / configuration
- Compile/test setup:
  - `#define COBJMACROS`, `#define CONST_VTABLE`
  - `XML_E_UNEXPECTED_ATTRIBUTE`
  - `domdoc_support_data[]` + `get_class_support_data()` / `is_clsid_supported()` to gate tests per CLSID/IID support.
- Core helper/assert macros:
  - `EXPECT_CHILDREN`, `EXPECT_NO_CHILDREN`, `EXPECT_REF`, `EXPECT_LIST_LEN`, `EXPECT_PARSE_ERROR`
  - Node/list debug encoders: `node_to_string()`, `list_to_string()`, `expect_node`, `expect_list_and_release`.
- Test doubles/stubs:
  - `dispevent` (`IDispatch`) capturing expected vs unexpected callback paths.
  - `savestream` (`IStream`) with partial implementation to test save/write behavior.
  - `testresponse` (`IResponse`) stub for ASP response integration paths (mostly “unexpected call” guards).
- Test data fixtures:
  - Many static XML/XSL/DTD strings (`complete4A`, `szExampleXML`, `szTypeValueXML`, `szEmailXML*`, namespace docs, transform stylesheets, encoding declarations).
  - Tables for parameterized checks:
    - `leading_spaces_classdata`, `whitespace_test_data`, `selection_ns_data`, `xpath_test`, `put_datatype_data`, `get_nodetypedvalue`, etc.

### Dependencies
- Windows/COM/MSXML headers: `windows.h`, `msxml*.h`, `ole2.h`, `dispex.h`, `objsafe.h`, `asptlb.h`, `shlwapi.h`, etc.
- Wine test framework: `wine/test.h` (`ok`, `todo_wine`, `win_skip`, `broken`).
- Relies on COM runtime behaviors (`CoCreateInstance`, `QueryInterface`, `IPersistStream*`, `IObjectSafety`, `IDispatchEx`).

### Integration role
This file is a behavioral contract suite for Wine’s `msxml3` implementation:
- Ensures compatibility with native MSXML edge cases (including quirks).
- Guards regressions in parsing, tree mutation, query, serialization, transform, namespace handling, and VARIANT type coercions.
- Captures version-specific behavior differences and tolerance via `todo_wine`/`broken` paths.

### Risks / fragility
- Native-quirk coupling: many assertions encode undocumented behavior; behavior can vary by MSXML service pack/version.
- Platform/environment sensitivity:
  - Uses temp files and fixed filenames (`test.xml`, `customers.xml`, `leading_spaces.xml`).
  - Depends on codepage/locale conversions and COM registration availability.
- Helper limitations:
  - Global `alloced_bstrs[256]` pool can overflow if not freed.
  - Static buffers (`list_to_string` 4096, `strip_spaces` 256) are bounded and reused.
- Intentional malformed inputs (broken BSTR length, invalid pointers) are UB-adjacent and require careful harness/runtime consistency.

### Study notes (from this chunk)
- `SelectionLanguage` defaults to `XSLPattern`; can switch to/from `XPath`.
- `preserveWhiteSpace` effects differ pre-load vs post-load and impact node text normalization.
- XPath results and NodeList cursor semantics are explicitly tested (`get_item` vs `nextNode` behavior differs by list kind).
- Namespace selection depends heavily on `SelectionNamespaces` syntax; invalid namespace strings may still persist as property values while breaking queries.
- Significant refcount and identity semantics are tested (multiple interface pointers to same logical node, `IUnknown` identity expectations).
- Chunk ends mid-`test_put_nodeValue`; remaining coverage is in later chunks.

### Chunk 2: `chunk-cac78e3802c6-00002-of-00003`

## `sources/gaming/wine/dlls/msxml3/tests/domdoc.c` (chunk `00002/00003`)

### Purpose in this chunk
This chunk is a large behavioral conformance suite for Wine’s `msxml3` DOM implementation. It validates COM/MSXML edge semantics rather than business logic: exact `HRESULT`s, out-parameter nulling, reference-count behavior, namespace handling, XPath/XSLPattern selection, typed value conversion, serialization, and transform plumbing.

### Important symbols and configuration exercised
- Test groups/functions include:
  - `test_default_properties`, `test_XSLPattern`, `test_splitText`
  - `test_getQualifiedItem`, `test_removeQualifiedItem`
  - owner-document/property propagation helpers: `check_default_props`, `check_set_props`, `set_props`, `unset_props`, `test_get_ownerDocument`
  - node/attribute behavior: `test_setAttributeNode`, `test_createNode`, `test_get_prefix`, `test_selectSingleNode`
  - event sinks: `test_events`
  - PI and serialization: `test_createProcessingInstruction`, `test_get_xml`
  - typed values: `test_put_nodeTypedValue`, `test_get_dataType`, `test_nodeValue`
  - structural ops: `test_insertBefore`, `test_appendChild`
  - collection/enumerator semantics: `test_selection`, `test_namedmap_newenum`
  - loading/IO/encoding: `test_load`, helpers `write_to_file`, `_test_doc_load_from_path`
  - namespace manager and schema hooks: `test_mxnamespacemanager`, `test_mxnamespacemanager_override`, `test_get_namespaces`, `test_putref_schemas`
  - transform/XSL: `test_xsltemplate`, `test_xsltext`, `test_transformNodeToObject`
  - compatibility/property gates: `test_max_element_depth_values`, `test_namespaces_as_attributes`
- Frequently asserted properties:
  - `SelectionLanguage` (`XPath` vs `XSLPattern`)
  - `SelectionNamespaces`
  - `preserveWhiteSpace`
  - `schemas` / `putref_schemas`
  - `MaxElementDepth` (notably expected default `5000` in these checks)

### Dependencies and interfaces touched
- COM/MSXML interfaces: `IXMLDOMDocument(2/3/6x)`, `IXMLDOMNode*`, `IXMLDOMNamedNodeMap`, `IXMLDOMSelection`, `IXSLTemplate`, `IXSLProcessor`, `IMXNamespaceManager`, `IXMLDOMSchemaCollection`, `IXMLHTTPRequest`, `IObjectSafety`, `ISupportErrorInfo`, `IDispatchEx`, `IConnectionPointContainer`.
- Win32/OLE helpers: `CoCreateInstance`, `IStream`/`ISequentialStream`, `CreateFileA`/`WriteFile`, `SAFEARRAY`, `VARIANT`, `BSTR`.
- Wine test harness patterns: `ok`, `todo_wine`, helper macros like `_bstr_`, `_variantbstr_`, `EXPECT_REF`, `EXPECT_PARSE_ERROR`, `free_bstrs()`.

### Integration role
- Acts as executable spec for Wine’s `msxml3` behavior against native MSXML contracts.
- Encodes subtle cross-version expectations (`DOMDocument`, `DOMDocument2/3/4/6`, `FreeThreadedDOMDocument`, schema cache behavior, namespace-as-attributes behavior).
- Guards regressions in parser/DOM interop and COM automation surfaces (`IDispatchEx`, enum semantics, event hookup).

### Risks and fragile areas observed
- Heavy `todo_wine` coverage marks known divergence; these are high-risk regression zones.
- Many tests depend on exact out-param state after failure (`NULL` vs untouched sentinel), easy to break in refactors.
- Reference-count assertions are strict and include shared/independent enumerator identity rules.
- Cross-document node moves and namespace serialization are nuanced and version-sensitive.
- Encoding/path loading tests include URL normalization, `%` decoding, and codepage edge cases.
- Chunk ends mid-function (`test_load_with_site`), so surrounding setup/cleanup and final expectations are incomplete in this view.

### Study notes
- Treat this file as a compatibility matrix, not just unit tests.
- Key patterns to learn:
  - `S_FALSE` often means “valid call, empty result” (with null out pointer).
  - `E_INVALIDARG` is used consistently for null required outputs/invalid variants.
  - Selection enumerators can share or not share cursor/state depending on acquisition path (`QI` vs `_newEnum`).
  - Namespace behavior differs between APIs (`getNamedItem` vs `getQualifiedItem`) and version families.
- For future research in chunk 3, continue from:
  - completion of `test_load_with_site`
  - remaining COM-site/security/query-service interaction checks and any final compatibility blocks.

### Chunk 3: `chunk-cac78e3802c6-00003-of-00003`

## CHUNK Notes: `sources/gaming/wine/dlls/msxml3/tests/domdoc.c` (bytes `524288-652414`)

### Purpose
This chunk is the closing third of `domdoc.c`, focused on **behavioral conformance tests** for MSXML DOM APIs in Wine. It stress-tests edge cases for node text/data mutation, namespace handling, XML declaration behavior, DTD/properties, and COM interface exposure.

### Important symbols and configuration
- Test entry structs:
- `validate_on_parse_test_t`, `validate_on_parse_tests[]` validate version-specific `ValidateOnParse` behavior across `CLSID_DOMDocument*` variants.
- High-signal test functions in this chunk:
- `test_validate_on_parse_values`, `test_put_text`, `test_get_parentNode`, `test_removeAttributeNode`
- `test_comment`, `test_pi`, `test_text`, `test_cdata` (CharacterData API matrix: `substringData`, `appendData`, `insertData`, `deleteData`, `replaceData`)
- `test_xmldecl_attributes`, `test_setAttribute`, `test_default_namespace`, `test_prohibitdtd`, `test_dtd_validation`, `test_doctype`, `test_entityref`
- Property/config knobs exercised:
- `"ValidateOnParse"`, `"ProhibitDTD"`, `"SelectionLanguage"`, `preserveWhiteSpace`
- Uses many `todo_wine`/`broken(...)` checks to encode known divergence from native Windows.

### Dependencies
- COM + MSXML interfaces: `IXMLDOMDocument(2)`, `IXMLDOMNode`, `IXMLDOMElement`, `IXMLDOMText`, `IXMLDOMComment`, `IXMLDOMCDATASection`, `IXMLDOMProcessingInstruction`, `IXMLDOMDocumentFragment`, `IXMLDOMDocumentType`, `IXMLDOMParseError`, etc.
- CLSIDs for versioned DOM implementations (`DOMDocument`, `DOMDocument2`, `DOMDocument30/40/60`).
- Wine test harness macros/helpers: `ok`, `todo_wine`, `win_skip`, `broken`, `check_interface`, `_bstr_`, `_variantbstr_`, `create_document`, `is_clsid_supported`, `free_bstrs`.

### Integration role
- `START_TEST(domdoc)` at chunk end wires this file into Wine’s test runner.
- This chunk both adds new targeted tests and shows **execution order** of the full `domdoc` suite.
- Acts as regression guard for parser/DOM compatibility and version-specific semantics.

### Risks and fragility points
- Platform/version variability is explicit (`broken(hr == E_FAIL)`, Win8 skips, many `todo_wine` assertions).
- Heavy newline normalization assumptions (`\r\n` vs `\n`) can cause false regressions.
- Namespace mutation cases are subtle and easy to mis-implement (`xmlns:*` updates, in-use namespace constraints).
- Tests rely on precise HRESULTs and exact serialized XML strings, so small serializer changes may break many assertions.

### Study notes
- Clone/reload semantics are important: cloned docs inherit some properties (`ValidateOnParse`, `ProhibitDTD`), and reloading a document does not invalidate all observed object/property expectations in the same way across objects.
- CharacterData APIs across `Text/Comment/CDATA` are intentionally compared for consistency; invalid-arg behavior is a major compatibility surface.
- XML declaration PI (`<?xml ...?>`) has special treatment: attribute map edits affect `get_text`, but emitted `get_xml` enforces canonical constraints (not all map attrs survive serialization).
