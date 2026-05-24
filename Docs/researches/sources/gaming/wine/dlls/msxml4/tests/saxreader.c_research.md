# Research: sources/gaming/wine/dlls/msxml4/tests/saxreader.c

Source group: `group-019208-b4de9ff03310`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msxml4/tests/Makefile.in`

**Purpose**
- Declares the `msxml4.dll` Wine test module build for this directory.

**Important symbols/configuration**
- `TESTDLL = msxml4.dll`: binds tests to MSXML4 test DLL target.
- `IMPORTS = oleaut32 ole32`: explicit COM/OLE automation runtime dependencies.
- `SOURCES = domdoc.c saxreader.c schema.c`: test coverage split across DOM, SAX/MXWriter, and schema cache behavior.

**Dependencies**
- Wine test infrastructure build rules plus COM/OLE libraries (`ole32`, `oleaut32`).

**Integration role**
- Entry point for wiring these three test sources into Wine’s test harness for `dlls/msxml4`.

**Risks**
- Missing/incorrect imports would fail link/runtime COM/BSTR usage.
- Source list controls coverage; omissions silently reduce regression detection.

**Study notes**
- Use this file first to map the test surface area and runtime library assumptions.

---

## `sources/gaming/wine/dlls/msxml4/tests/domdoc.c`

**Purpose**
- Validates MSXML4 DOMDocument behavior, especially namespace/attribute semantics and a few core DOMDocument properties/methods.

**Important symbols/configuration**
- BSTR helpers: `_bstr_()` / `free_bstrs()` manage temporary allocations across assertions.
- `attrtests[]`: matrix for `createNode(NODE_ATTRIBUTE, name, uri)` expectations (`prefix`, `namespaceURI`).
- Main test units:
- `test_create_attribute()`: namespace edge cases for attribute creation and attachment.
- `test_namespaces_as_attributes()`: verifies how `get_attributes()` exposes normal attrs vs namespace declarations.
- `test_get_ownerDocument()`, `test_get_parentNode()`: API contract checks, including `E_INVALIDARG`, `S_FALSE`.
- `test_prohibitdtd()`: verifies default `ProhibitDTD` property value.
- Uses `todo_wine`/`broken(...)` for known platform/service-pack divergences.

**Dependencies**
- COM activation of `CLSID_DOMDocument40`.
- Interfaces: `IXMLDOMDocument2`, `IXMLDOMNode`, `IXMLDOMElement`, `IXMLDOMNamedNodeMap`.
- Wine test macros (`ok`, `todo_wine`, `broken`, `win_skip`).

**Integration role**
- Regression guard for DOM namespace handling compatibility in Wine’s msxml4 implementation, with explicit tolerance for known Windows variation.

**Risks**
- Tests rely on subtle historical behavior (service-pack differences); brittle if implementation intentionally normalizes behavior.
- Manual BSTR lifecycle requires discipline; leaks/overruns would corrupt later assertions.
- `todo_wine` expectations can mask real improvements/regressions if not revisited.

**Study notes**
- Focus on namespace declaration attributes (`xmlns`, `xmlns:prefix`) vs regular attributes; this file encodes practical compatibility rules.
- Compare with referenced `msxml[36]` tests for cross-version behavioral intent.

---

## `sources/gaming/wine/dlls/msxml4/tests/saxreader.c`

**Purpose**
- Comprehensive conformance/regression suite for MSXML4 SAX reader (`SAXXMLReader40`), MX writer (`MXXMLWriter40`), and SAX attributes (`SAXAttributes40`) across COM, SAX events, VB bindings, properties/features, encodings, and output semantics.

**Important symbols/configuration**
- Event model:
- `CH` enum + `call_entry`/`attribute_entry`/`call_sequence`: records actual callbacks and compares to expected traces.
- `ok_sequence_()` and helpers (`test_saxstr`, `compare_attributes`) perform deep callback and payload validation.
- Stub handlers:
- Custom `ISAXContentHandler`, `ISAXErrorHandler`, `ISAXLexicalHandler`, `ISAXDeclHandler`, `IStream`, plus VB sink (`IVBSAXContentHandler`), used to force/test edge behavior.
- Large expected-sequence tables (e.g., namespace on/off, CDATA, PI, char data normalization, encoding-specific sequences).
- Major test groups:
- SAX reader parse inputs (`BSTR`, `SAFEARRAY`, `IStream`, URL, DOMDocument), feature toggles, properties (`lexical-handler`, `declaration-handler`, `xmldecl-*`, `max-xml-size`), exhaustive/normalize-line-breaks behavior, encoding handling.
- MX writer behavior: default properties, start/end element validation, escaping rules, comments/CDATA/PI/DTD emission, flushing/output stream semantics, indentation, encoding transitions.
- SAXAttributes (`IMXAttributes`/`ISAXAttributes`) QI surface and add/clear/query behavior.
- COM `IDispatchEx` checks for VB-facing objects.
- `todo_wine` and `broken(...)` mark known deviations.

**Dependencies**
- COM CLSIDs: `CLSID_SAXXMLReader40`, `CLSID_MXXMLWriter40`, `CLSID_SAXAttributes40`, plus some DOM integration.
- Interfaces across native and VB SAX variants (`ISAX*`, `IVBSAX*`, `IMXWriter`, `IMXAttributes`, `IDispatchEx`).
- File/stream APIs and OLE automation types (`VARIANT`, `BSTR`, `SAFEARRAY`).

**Integration role**
- High-value compatibility safety net for Wine msxml4 parser/writer stack; catches regressions in event ordering, namespace interpretation, encoding conversion, and COM automation contract details.

**Risks**
- Very stateful harness (global expected sequence, global reader/locator, shared buffers) can make failures cascade and diagnosis noisy.
- Extensive `todo_wine` means some failing behavior is intentionally tolerated; may hide regressions in nearby logic.
- Platform-version quirks are encoded directly; behavior changes in Windows baselines can age assertions.
- Manual allocation/cleanup is complex (BSTRs, attribute arrays, call logs); leaks or stale pointers can create flaky failures.

**Study notes**
- Start with the event capture/compare framework (`call_entry`, `ok_sequence_`) before diving into individual tests.
- Group reading by subsystem (`test_saxreader_*`, `test_mxwriter_*`, `test_mxattr_*`) to map API surface.
- Pay attention to namespace and encoding cases; they carry most compatibility nuance.

---

## `sources/gaming/wine/dlls/msxml4/tests/schema.c`

**Purpose**
- Tests MSXML4 schema cache/document validation behavior, including regex patterns, cache operations, and mixed XDR/XSD collection content.

**Important symbols/configuration**
- Embedded schema fixtures:
- XSD: `xsd_schema{1,2,3}_xml` + URIs.
- XDR: `xdr_schema{1,2}_xml` + URIs.
- Helpers:
- `_bstr_()`/`free_bstrs()`, `_variantdoc_()`, `create_document()`, `create_cache()`.
- `validate_regex_document()`: builds XML+schema from format strings, loads both, adds schema to cache, attaches cache via `putref_schemas`, calls `validate()`.
- Core tests:
- `test_regex()`: escaped punctuation, Unicode escape handling (including surrogate pair), quantifier compatibility case.
- `test_get()`: `IXMLDOMSchemaCollection2_get()` null/non-null argument behavior.
- `test_remove()`: add/remove semantics and cache length changes.
- `test_validate_on_load()`: default `validateOnLoad` expectations.
- `test_collection_content()`: adding mixed XDR/XSD schemas and validating namespace list uniqueness/length.

**Dependencies**
- COM classes `CLSID_DOMDocument40`, `CLSID_XMLSchemaCache40`.
- Interfaces `IXMLDOMDocument2`, `IXMLDOMSchemaCollection`, `IXMLDOMSchemaCollection2`, `IXMLDOMParseError`.

**Integration role**
- Verifies schema-cache API and validation interoperability for Wine msxml4, including legacy XDR + XSD coexistence behavior.

**Risks**
- Regex behavior may vary by underlying XML/regex engine versions; one case explicitly notes version-sensitive behavior.
- Dynamic XML/schema string composition uses fixed buffer (`WCHAR buffer[1024]`), safe for current inputs but size-sensitive if extended.
- Some error paths are asserted but not deeply differentiated beyond HRESULT/status.

**Study notes**
- `validate_regex_document()` is the central integration path (schema load -> cache add -> document attach -> validate).
- Mixed XDR/XSD acceptance in one cache is a key compatibility expectation encoded here.

