# Research: sources/gaming/wine/dlls/msxml3/tests/xmlparser.idl

Source group: `group-019206-8dd7578e0b08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msxml3/tests/schema.c`
- **Purpose**: Comprehensive Wine conformance tests for MSXML3 schema behavior (`IXMLDOMSchemaCollection`, `IXMLDOMDocument2` schema attachment, XDR datatype coercion, validation outcomes, COM/IDispatchEx semantics).
- **Important symbols/config**:
  - Inline XDR/XSD/XML fixtures (`xdr_schema*_*`, `szDatatypeXDR`, `szDatatypeXML`, `szOpenSeq*`).
  - Helpers: `get_refcount()`, `_bstr_()/free_bstrs()`, `_variantdoc_()`, object factories (`create_document*`, `create_cache*`).
  - Test blocks: `test_schema_refs`, `test_collection_refs`, `test_length`, `test_collection_content`, `test_XDR_schemas`, `test_XDR_datatypes`, `test_dispex`.
  - Datatype expectation table: `xdr_datatypes_data[]` drives typed-value assertions.
- **Dependencies**: COM (`CoCreateInstance`, `IUnknown` refcounting), MSXML interfaces, Wine test macros (`ok`, `todo_wine`, `win_skip`), VARIANT/BSTR lifecycle correctness.
- **Integration role**: Defines expected compatibility surface for Wine MSXML3 against legacy Microsoft behavior, including undocumented edge cases (e.g., `remove` on missing namespace returns `S_OK`).
- **Risks/fragility**:
  - Heavy reliance on exact HRESULT/refcount semantics; small implementation changes can break many assertions.
  - `todo_wine` markers indicate known behavior gaps; updating implementation may require re-baselining tests.
  - Shared BSTR pool (`alloced_bstrs[256]`) is bounded and assumes test discipline.
- **Study notes**:
  - Good reference for schema attach/detach ownership semantics (`putref_schemas`/`get_schemas` ref effects).
  - Documents real-world XDR typed conversion expectations more concretely than MSDN-era docs.

## `sources/gaming/wine/dlls/msxml3/tests/xmldoc.c`
- **Purpose**: Broad legacy `IXMLDocument` / `IXMLDocument2` object model tests (DOM-like tree access, element/attribute behavior, persistence, charset/version/doctype metadata, parser node-type handling).
- **Important symbols/config**:
  - Utility functions: `create_xml_file`, `create_stream_on_file`, `load_document`, `check_interface`.
  - Coverage spans: object QI map, `createElement`, `IPersistStreamInit`, element tree mutation, collection enumeration (`IEnumVARIANT`), XML declaration metadata, comments/PI/CDATA handling.
  - Fixture blobs `doc_data1..doc_data12` target specific parser/features.
- **Dependencies**: COM + MSXML old interfaces (`IXMLDocument`, `IXMLElement`, `IXMLElementCollection`, `IXMLAttribute`, `IPersistStreamInit`), file I/O for temporary `bank.xml`.
- **Integration role**: Locks behavior for old XML COM APIs still used by legacy Windows apps; validates compatibility details distinct from modern `IXMLDOMDocument`.
- **Risks/fragility**:
  - Many `todo_wine` and version-specific notes (e.g., SP7 behavior) encode historical quirks.
  - Tests depend on uppercase normalization and specific parser tokenization behavior.
  - Temporary file creation/deletion can fail in constrained environments.
- **Study notes**:
  - Useful map of where API returns `S_FALSE` vs `E_FAIL` vs `E_INVALIDARG`.
  - Highlights that object instances returned by getters are often wrappers/copies, not identity-stable handles.

## `sources/gaming/wine/dlls/msxml3/tests/xmlparser.c`
- **Purpose**: Minimal sanity tests for `IXMLParser` (parser creation, flags, node factory set/get, basic argument validation, parser state).
- **Important symbols/config**:
  - Stub `IXMLNodeFactory` implementation (`thenodefactory`) with static vtable; methods mostly `E_NOTIMPL`.
  - `create_test()` validates `GetFlags/SetFlags`, `GetFactory/SetFactory`, `SetInput(NULL)`, parser idle state.
- **Dependencies**: `CLSID_XMLParser30`, interfaces from `xmlparser.h` generated via IDL, COM init.
- **Integration role**: Smoke-test layer ensuring XML parser COM surface exists and basic control path contracts are stable.
- **Risks/fragility**:
  - Extremely shallow functional coverage; parser correctness beyond state/config is not tested here.
  - Stub factory refcount is fake/static (intentional for test simplicity).
- **Study notes**:
  - Good starting point for expanding parser behavior tests (e.g., `Run`, `PushData`, error propagation via `IXMLNodeFactory::Error`).

## `sources/gaming/wine/dlls/msxml3/tests/xmlparser.idl`
- **Purpose**: IDL contract for legacy MSXML parser/node-factory interfaces, enums, parser flags/states, error codes, and parser-related coclasses.
- **Important symbols/config**:
  - Core interfaces: `IXMLNodeFactory`, `IXMLNodeSource`, `IXMLParser`.
  - Large enum sets: `XML_NODE_TYPE`, `XML_NODE_SUBTYPE`, `XML_ERROR_CODE`, `XML_PARSER_FLAGS`, `XML_PARSER_STATE`, events.
  - Struct: `XML_NODE_INFO` event payload.
  - Coclasses: `XMLParser`, `XMLParser26`, `XMLParser30`, and `XMLView`.
- **Dependencies**: Imports `unknwn.idl`, `objidl.idl`, `oaidl.idl`; drives generated headers/proxies used by tests and implementation.
- **Integration role**: Authoritative ABI definition for parser/XMLView COM interactions across modules.
- **Risks/fragility**:
  - Any enum/value mismatch breaks binary compatibility and test expectations.
  - Error code constants are compatibility-critical and reused in tests (`XML_E_INVALIDENCODING`, `XML_E_INVALID_VERSION`, etc.).
- **Study notes**:
  - Central reference for understanding magic HRESULT values seen in `xmldoc.c`/`schema.c`.

## `sources/gaming/wine/dlls/msxml3/tests/xmlview.c`
- **Purpose**: Tests XMLView ActiveX/component behavior, especially interface aggregation and XSL-transformed HTML rendering via `IPersistMoniker`.
- **Important symbols/config**:
  - `test_QueryInterface()` checks expected interfaces (`IPersistMoniker`, `IPersistHistory`, `IOleCommandTarget`, `IOleObject`, `IHTMLDocument`) and aggregation identity.
  - `test_Load()` loads `res://.../xml/xmlview.xml`, listens for HTML ready-state via `IConnectionPoint`, then compares rendered `outerHTML` against canonical `xmlview_html`.
  - `html_src_compare()` normalizes minor formatting/case differences.
- **Dependencies**: `mshtml`, `urlmon` (`CreateURLMoniker` dynamically resolved), COM event sink (`IDispatch`), resource URL loading, `xmlparser.h` for `CLSID_XMLView`.
- **Integration role**: Bridges msxml + mshtml integration path; validates XML+XSL processing produces expected HTML DOM output.
- **Risks/fragility**:
  - Asynchronous message loop dependency (`GetMessage` until `loaded`) can hang if events fail.
  - Output comparison may be sensitive to HTML serialization changes.
  - Requires `CreateURLMoniker`; otherwise test is skipped.
- **Study notes**:
  - Demonstrates end-to-end transform verification through hosted HTML document rather than raw transform API calls.

## `sources/gaming/wine/dlls/msxml3/tests/xmlview.xml`
- **Purpose**: XML input fixture for XMLView XSL transformation test.
- **Important symbols/config**:
  - Processing instruction links stylesheet: `<?xml-stylesheet type="text/xsl" href="xmlview.xsl"?>`.
  - Data model: `<test><field><title>...`.
- **Dependencies**: Consumed by `xmlview.c` through `res://` loading; requires sibling `xmlview.xsl`.
- **Integration role**: Stable source payload used to assert transform pipeline correctness.
- **Risks/fragility**:
  - Any structural/text changes break expected HTML in `xmlview.c`.
- **Study notes**:
  - Minimal but sufficient fixture for deterministic table rendering checks.

## `sources/gaming/wine/dlls/msxml3/tests/xmlview.xsl`
- **Purpose**: XSLT stylesheet used by XMLView test to transform `xmlview.xml` into HTML table markup.
- **Important symbols/config**:
  - XSLT 1.0 stylesheet, template match on `/`, loop `xsl:for-each select="test/field"`.
  - Emits `<h2>Generated HTML</h2>` and table rows for title/value.
- **Dependencies**: Referenced by `xmlview.xml`; output validated by `xmlview.c` against `xmlview_html`.
- **Integration role**: Defines expected transform semantics for XMLView rendering path.
- **Risks/fragility**:
  - Whitespace/casing/structure changes may fail strict-ish output comparison.
- **Study notes**:
  - Good micro-fixture for testing XSL application and HTML host serialization behavior together.

