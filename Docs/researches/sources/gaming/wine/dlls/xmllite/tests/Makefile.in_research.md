# Research: sources/gaming/wine/dlls/xmllite/tests/Makefile.in

Source group: `group-019901-b126f27ea5c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/xmllite/tests/Makefile.in`

### Purpose
Build manifest for XMLLite test DLL in Wine’s test framework.

### Important symbols/config
- `TESTDLL = xmllite.dll`: binds this test set to the xmllite module.
- `IMPORTS = xmllite ole32`: test binaries link against XMLLite and COM/OLE runtime.
- `SOURCES = reader.c writer.c`: two test executables/units define reader and writer behavior coverage.

### Dependencies
- Wine test infrastructure and build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
- Runtime dependency on COM stream/object plumbing from `ole32`.

### Integration role
- Entry point for including XML reader/writer compliance tests in repository-wide Wine test runs.

### Risks
- Minimal file-level risk; misconfigured imports/sources would silently drop coverage or fail build linkage.

### Study notes
- Useful as quick map of test surface: parser (`reader.c`) and serializer (`writer.c`) are intentionally separated.


## FILE: `sources/gaming/wine/dlls/xmllite/tests/reader.c`

### Purpose
Comprehensive behavioral conformance tests for `IXmlReader` and related input/resolver APIs, including parsing correctness, state machine transitions, namespace handling, encoding, pointer stability, and historical-version compatibility.

### Important symbols/configuration
- Helper infrastructure:
- `create_stream_on_data()`, `set_input_string()`: in-memory input stream setup.
- Assertion helpers: `read_node`, `reader_value/name/prefix/namespace/qname`, `TEST_READER_STATE*`, `TEST_READER_POSITION*`, `TEST_DEPTH*`.
- GUID definition: `IID_IXmlReaderInput` manually declared for input probing.
- Compatibility scaffolding:
- `broken(...)`, `todo_wine`, `todo_wine_if(...)` are heavily used to encode known Windows-version divergence.
- IID probing machinery:
- `testinput` fake `IUnknown` logs queried IIDs in `input_iids`; validates `SetInput` interface selection order.

### Dependencies
- COM/OLE interfaces: `IUnknown`, `IStream`, `ISequentialStream`, custom `IXmlResolver`.
- XMLLite APIs: `CreateXmlReader`, `CreateXmlReaderInputWithEncodingName/CodePage`, reader properties/methods.
- Wine test macros (`ok`, `win_skip`, `todo_wine`, contexts).

### Integration role
- Acts as executable specification for Wine’s XML reader implementation.
- Guards regressions across:
- node-type decoding (`Element`, `Text`, `CDATA`, PI, comments, DTD, declaration),
- namespace/prefix/attribute navigation semantics,
- error HRESULT mapping (`WC_E_*`, `NC_E_*`, `SC_E_MAXELEMENTDEPTH`),
- state transitions (`Initial/Interactive/Error/EOF/Closed`),
- stream/pending behavior and line/column tracking.

### Risks
- High fragility due to version-conditional expectations and pointer-identity checks.
- Uses undocumented/quirky behavior (`IID_IXmlReaderInput` private-vtable note), so upstream/native changes can invalidate tests.
- Some assertions intentionally permit multiple outcomes; can mask subtle regressions if overused.
- Large monolithic file increases maintenance cost and cognitive load.

### Study notes
- Start with lifecycle tests: `test_reader_create`, `test_readerinput`, `test_reader_state`.
- Then parse families: declaration/comment/PI/element/attribute/text/CDATA/DTD.
- Pay attention to deep semantic tests:
- `test_string_pointers()` (pointer reuse/identity contracts),
- `test_max_element_depth()` (security/limits behavior),
- `test_read_pending()` (async/incomplete stream handling),
- `test_attribute_by_name()` and namespace URI matrix tests.


## FILE: `sources/gaming/wine/dlls/xmllite/tests/writer.c`

### Purpose
Extensive conformance tests for `IXmlWriter` and `IXmlWriterOutput`: creation, output encoding, serialization rules, namespace emission, escaping, formatting, state-machine errors, and reader-to-writer transfer methods.

### Important symbols/configuration
- Core helpers:
- `writer_set_output()`, `writer_set_property()`, `check_output()` / `check_output_raw()`.
- `check_writer_state()` systematically verifies consistent error-state behavior across many `Write*` APIs.
- Custom test doubles:
- `teststream` (`ISequentialStream`) captures write sizes (`g_write_len`) for flush semantics.
- `testoutput` fake `IUnknown` for output wrapper behavior.
- Defined GUID: `IID_IXmlWriterOutput` for interface probing.
- Property coverage:
- `ByteOrderMark`, `Indent`, `OmitXmlDeclaration`, `ConformanceLevel`.
- Encoding/output coverage:
- `CreateXmlWriterOutputWithEncodingName/CodePage`, invalid encoding path (`MX_E_ENCODING`), UTF-16 BOM behavior.

### Dependencies
- XMLLite writer + reader APIs (reader also used for `WriteNode`, `WriteNodeShallow`, `WriteAttributes` tests).
- COM stream infrastructure (`IStream`, `HGLOBAL` backing).
- Wine test framework macros and TODO/broken handling.

### Integration role
- Defines expected serialized wire format and API contracts for Wine XML writer.
- Validates behavior for:
- element/attribute emission and namespace declaration rules,
- special nodes (PI, comments, CDATA, doctype),
- raw/string/chars/entity/surrogate handling and character validity,
- flushing/rebinding outputs and end-document behavior,
- copy/transform paths from `IXmlReader` (`WriteNode*`, `WriteAttributes`).

### Risks
- Output string assertions are exact and numerous; small formatting/escaping changes can produce broad test fallout.
- Stateful API tests are order-sensitive; failure in one phase may cascade in debugging.
- Some `todo_wine` expectations indicate known mismatches that can hide incomplete parity.
- Invalid-encoding and undocumented edge behavior are subtly platform-dependent.

### Study notes
- Read in this order:
1. `test_writer_create`, `test_writer_state`, `test_writeroutput` (object and state model).
2. Structural write ops (`WriteStartElement`, `WriteElementString`, `WriteAttributeString`, end ops).
3. Content ops (`WriteString`, `WriteRaw*`, `WriteChars`, CDATA/comments/entities).
4. Interop ops (`WriteAttributes`, `WriteNode`, `WriteNodeShallow`).
- `check_writer_state()` is the quickest map of global state-machine invariants after an error.

