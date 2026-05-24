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
