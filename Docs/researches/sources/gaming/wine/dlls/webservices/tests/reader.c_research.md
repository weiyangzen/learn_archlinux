# Research: sources/gaming/wine/dlls/webservices/tests/reader.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/webservices/tests/reader.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/webservices/tests/reader.c/chunk-08865ef9001c-00001-of-00002_research.md` |
| 2 | 262144-303972 | `Docs/researches/chunks/sources/gaming/wine/dlls/webservices/tests/reader.c/chunk-08865ef9001c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-08865ef9001c-00001-of-00002`

## CHUNK Notes — `sources/gaming/wine/dlls/webservices/tests/reader.c` (bytes 0–262144)

### Purpose
This chunk is a large Wine conformance test suite for `webservices` XML reader/writer behavior.  
It validates Win32 Web Services API semantics (`Ws*`) for argument validation, parser state transitions, type decoding, namespace handling, binary XML decoding, and heap/error object behavior.

### Important symbols/configuration
- **Static XML/byte fixtures**: `data1..data10`, many `test*` arrays for UTF-8/UTF-16/BOM, malformed XML, entities, binary XML records, dictionary records.
- **Core helpers**:
  - `set_input()`, `set_input_bin()` for reader input setup.
  - `set_output()`, `check_output_buffer()` for writer/buffer verification.
  - `prepare_type_test()`, `prepare_struct_type_test()`, `prepare_namespace_test()` for repeatable test state setup.
  - `read_text_node()` helper for binary text-node assertions.
- **Conformance markers**:
  - `todo_wine` / `todo_wine_if(...)` / `broken(...)` highlight known Wine-vs-Windows mismatches and version differences.
- **Broad API coverage in this chunk**:
  - Error/heap lifecycle: `WsCreateError`, `WsResetError`, `WsCreateHeap`, `WsAlloc`, `WsResetHeap`.
  - Reader lifecycle/navigation: `WsCreateReader`, `WsSetInput`, `WsSetInputToBuffer`, `WsFillReader`, `WsMoveReader`, `WsSkipNode`, `WsGet/SetReaderPosition`.
  - Parsing primitives: `WsReadNode`, `WsReadStartElement`, `WsReadEndElement`, `WsReadToStartElement`, CDATA/comments/entities.
  - Typed reads: `WsReadType` for bool/integer/enum/guid/bytes/string/WS_UNIQUE_ID/QName/fault/datetime/double.
  - Structured mapping: `WS_STRUCT_DESCRIPTION`, `WS_FIELD_DESCRIPTION`, field mappings (element/attribute/text/repeating), optional/nillable/default/range options.
  - Attribute/namespace helpers: `WsFindAttribute`, `WsGetXmlAttribute`, `WsGetNamespaceFromPrefix`, `WsReadAttribute`, `WsReadQualifiedName`.
  - Binary XML + dictionaries: record decoding, built-in dictionary checks (`WsGetDictionary`), out-of-range dictionary ID errors.

### Dependencies
- Headers: `windows.h`, `rpc.h`, `webservices.h`, `wine/test.h`.
- Relies heavily on Wine test framework macros (`ok`, `todo_wine`, `broken`) and HRESULT constants (`S_OK`, `E_INVALIDARG`, `WS_E_*`).

### Integration role
This file acts as behavior-locking regression coverage for Wine’s `dlls/webservices` implementation.  
It defines expected Windows-compatible behavior at API boundaries and parser edge cases; failures indicate incompatibilities in the runtime `webservices` DLL.

### Risks / notable observations
- **Very strict behavioral assertions**: parser state machine and return codes are tightly specified; implementation changes can easily regress.
- **Known compatibility gaps**: numerous `todo_wine` markers indicate incomplete parity.
- **Platform/version variance baked in**: `broken(...)` allowances suggest historical Windows differences.
- **Spec edge complexity**: datetime/float/entity/binary-record tests stress tricky parsing/overflow rules and are regression-prone.
- **Chunk is partial**: ends mid-`test_WsReadXmlBuffer`; final registration/remaining tests likely in chunk 2.

### Study notes (for continuation)
- In chunk 2, confirm:
  - Completion of `test_WsReadXmlBuffer`.
  - Remaining reader/buffer/dictionary coverage.
  - Final `START_TEST(reader)` wiring and test execution order.
- For implementation work, prioritize mismatches tagged `todo_wine` in high-impact paths: namespace resolution, struct mapping edge cases, and binary dictionary decoding.

### Chunk 2: `chunk-08865ef9001c-00002-of-00002`

### `sources/gaming/wine/dlls/webservices/tests/reader.c` (chunk `08865ef9001c-00002-of-00002`)

**Purpose**
- This chunk extends Wine’s WebServices reader test suite with edge-case coverage for XML buffer reads, union/choice deserialization, float parsing, stream input behavior, empty text-field handling, and SOAP fault/error APIs.
- It verifies both success paths and exact failure codes (`E_INVALIDARG`, `E_FAIL`, `WS_E_INVALID_FORMAT`, `WS_E_QUOTA_EXCEEDED`) plus reader position/node-state transitions.

**Important symbols and configuration**
- Core test functions added/visible here:
  - `test_union_type()`
  - `test_float()`
  - `test_repeating_element_choice()`
  - `test_empty_text_field()`
  - `test_stream_input()` with `read_callback()`
  - `test_description_type()`
  - `test_WsAddErrorString()`
  - `test_WsSetFaultErrorProperty()`
  - `test_WsGetFaultErrorDetail()`
- Key schema/type descriptors:
  - `WS_UNION_DESCRIPTION`, `WS_UNION_FIELD_DESCRIPTION`, `WS_STRUCT_DESCRIPTION`, `WS_FIELD_DESCRIPTION`
  - Field mappings like `WS_ELEMENT_CHOICE_FIELD_MAPPING`, `WS_REPEATING_ELEMENT_CHOICE_FIELD_MAPPING`, `WS_TEXT_FIELD_MAPPING`, `WS_TYPE_ATTRIBUTE_FIELD_MAPPING`
- Read modes and options under test:
  - `WS_ELEMENT_CONTENT_TYPE_MAPPING`, `WS_ELEMENT_TYPE_MAPPING`
  - `WS_READ_REQUIRED_VALUE`, `WS_READ_REQUIRED_POINTER`, `WS_READ_OPTIONAL_POINTER`, `WS_READ_NILLABLE_POINTER`
- Error/fault properties:
  - `WS_ERROR_PROPERTY_STRING_COUNT`, `WS_ERROR_PROPERTY_LANGID`
  - `WS_FAULT_ERROR_PROPERTY_FAULT`, `WS_FAULT_ERROR_PROPERTY_ACTION`

**Dependencies and helpers**
- Depends heavily on helper routines defined elsewhere in file: `prepare_struct_type_test`, `prepare_type_test`, `set_input`, `check_output_buffer`.
- Uses Wine test macros (`ok`, `todo_wine`, `todo_wine_if`) and Windows/WebServices APIs (`WsCreateReader`, `WsReadType`, `WsSetFaultErrorProperty`, etc.).
- Uses heap-backed allocations (`WsCreateHeap`) and assumes correct lifetime management between reader/error/heap objects.

**Integration role**
- `START_TEST(reader)` confirms this chunk is part of a single large conformance-style suite for `webservices` reader behavior.
- These tests encode expected Microsoft API semantics; Wine implementation changes can be validated/regressed against these cases.
- `todo_wine` markers identify known behavior gaps where Wine diverges from expected/native behavior.

**Risks / fragile areas highlighted by tests**
- Float parser compatibility is strict and nuanced (`INF` accepted, `+INF` rejected, exact IEEE bit patterns checked), so parser changes can easily break compatibility.
- Choice/union mapping is sensitive to field options; invalid option combos must fail with `E_INVALIDARG`.
- Stream input path (`WsFillReader`, callback behavior, BOM handling) has quota/charset edge cases and existing `todo_wine`.
- Fault deep-copy semantics are critical: tests assert cloned nested structures and buffers, not shallow references.
- Optional/nillable fault detail reads have subtle contract differences depending on action/detail-element match.

**Study notes**
- If researching behavior parity, prioritize:
  1. `test_float()` for lexical acceptance + rounding/overflow boundaries.
  2. `test_WsSetFaultErrorProperty()` and `test_WsGetFaultErrorDetail()` for ownership/copying and action-filter semantics.
  3. `test_repeating_element_choice()` + `test_union_type()` for descriptor-driven polymorphic deserialization.
- `todo_wine` assertions are useful backlog pointers for implementation parity work.
