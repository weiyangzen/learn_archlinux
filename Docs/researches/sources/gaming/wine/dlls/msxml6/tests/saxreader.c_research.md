# Research: sources/gaming/wine/dlls/msxml6/tests/saxreader.c

Source group: `group-019211-b1f8a68c6c78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msxml6/tests/saxreader.c`

**Purpose**
- Large conformance/regression test suite for MSXML6 SAX stack in Wine: `SAXXMLReader60`, `MXXMLWriter60`, and `SAXAttributes60`.
- Verifies COM identity/QI behavior, SAX callback sequencing, parser features/properties, writer serialization behavior, attribute APIs, and edge/error handling.

**Important symbols/configuration**
- Event capture/comparison framework: `CH` enum, `call_entry`, `attribute_entry`, `call_sequence`, `ok_sequence_()`, `compare_attributes()`.
- Test handlers/stubs:
  - `contentHandler` (`ISAXContentHandlerVtbl`) records parse callbacks.
  - `errorHandler` (`ISAXErrorHandlerVtbl`) captures fatal errors.
  - `saxlexicalhandler` for lexical events (CDATA start/end).
  - `sink` for VB SAX handler path (`IVBSAXContentHandler`).
- Global test coordination: `expectCall`, `locator`, `g_reader`, and expected call-sequence tables (`content_handler_test*`, `cdata_test*`, etc.).
- Feature/property coverage includes:
  - SAX features: `namespaces`, `namespace-prefixes`, `exhaustive-errors`, invalid `normalize-line-breaks`.
  - SAX properties: `xmldecl-version`, `xmldecl-encoding`, `max-xml-size`, `max-element-depth`.
  - Writer properties: encoding/version/standalone/indent/BOM/omit declaration/escaping/output sink behavior.

**Dependencies**
- Windows/COM + MSXML6 interfaces (`msxml6.h`, `msxml6did.h`, `ole2.h`, `ocidl.h`, `dispex.h`).
- Wine test framework (`wine/test.h`) and `todo_wine`/`broken()` compatibility markers.
- COM class availability checked dynamically via `get_class_support_data()`.

**Integration role**
- Acts as high-signal behavioral contract for Wine’s msxml6 implementation across parser, writer, and attribute objects.
- Encodes Windows-version quirks and known deviations via `todo_wine`, preventing accidental regressions while allowing incremental compatibility work.
- Exercises multiple input channels (`BSTR`, `SAFEARRAY`, `IStream`, file URL), which is important for app compatibility.

**Risks / fragile points**
- Heavy reliance on exact line/column and callback chunking; parser internals can break expectations without semantic regression.
- Uses global mutable state (`g_reader`, `locator`, expected pointer) and manual memory management (`BSTR` arrays, dynamic attribute arrays), increasing test fragility.
- Extensive `todo_wine` blocks indicate known mismatches; behavior shifts can flip tests unexpectedly.
- Some tests intentionally probe crash-prone null-arg scenarios but keep them in disabled `if (0)` blocks.

**Study notes**
- Start from `START_TEST(saxreader)` to map execution order.
- Understand the callback verifier first (`set_expected_seq()`, `get_expected_ret()`, `ok_sequence_()`), then read per-feature tests.
- Use this file as reference for expected SAX/MSXML edge behavior: namespace attribute visibility, newline normalization effects, and writer flush/encoding semantics.

---

## FILE: `sources/gaming/wine/dlls/msxml6/tests/schema.c`

**Purpose**
- Focused test suite for `XMLSchemaCache60` / `IXMLDOMSchemaCollection(2)` behavior in MSXML6 under Wine.
- Covers regex-based schema validation, interface exposure, stubbed/unimplemented methods, `IDispatchEx` behavior, and `validateOnLoad`.

**Important symbols/configuration**
- Core helpers: `create_document()`, `create_cache()`, `validate_regex_document()`.
- Static schema fixture: `xsd_schema1_xml` and URI `x-schema:test1.xsd`.
- Main tests:
  - `test_regex()` for XML Schema regex escapes/unicode/surrogate cases.
  - `test_get()` and `test_remove()` to assert `E_NOTIMPL`/stub semantics.
  - `test_ifaces()` for QI surface (including CLSID-as-IID behavior).
  - `test_dispex()` and shared `test_obj_dispex()` for dispatch-ex contract.
  - `test_validate_on_load()` default property checks.

**Dependencies**
- COM/MSXML6 (`CLSID_DOMDocument60`, `CLSID_XMLSchemaCache60`, DOM/schema interfaces).
- Wine test framework and `dispex.h`.

**Integration role**
- Validates that Wine’s schema cache implementation matches expected MSXML6 COM surface and schema-validation pathways used by DOM documents.
- Complements SAX tests by asserting schema-cache object model and validation interactions (`putref_schemas`, `validate`).

**Risks / notable issues**
- In `test_regex()`, call uses `tests->regex/tests->input` instead of the loop variable `test->...`; this likely weakens coverage by repeatedly validating only the first case.
- Some APIs are expected stubs (`E_NOTIMPL`) in v6; future implementation changes require synchronized test updates.
- Buffer-based `swprintf` path in `validate_regex_document()` assumes bounded input size.

**Study notes**
- Read `validate_regex_document()` first: it shows full schema association flow (load XML/schema, add to cache, attach cache to DOM, validate).
- `test_ifaces()` and `test_dispex()` are useful COM-surface checklists when implementing or refactoring schema cache classes.


