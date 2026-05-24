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
