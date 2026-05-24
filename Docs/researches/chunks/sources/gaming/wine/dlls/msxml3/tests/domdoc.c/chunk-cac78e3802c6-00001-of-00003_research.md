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
