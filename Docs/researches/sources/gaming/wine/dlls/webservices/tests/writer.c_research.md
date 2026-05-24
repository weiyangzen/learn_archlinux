# Research: sources/gaming/wine/dlls/webservices/tests/writer.c

Source group: `group-019619-b5c1f3bd2f1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/webservices/tests/writer.c`

**Purpose**
- Comprehensive conformance/regression test suite for Wine’s Web Services XML writer behavior (`Ws*` APIs in `webservices.h`).
- Verifies argument validation, writer state machine rules, XML/text/binary encoding output, and structured type serialization.
- Encodes many Windows-compatibility expectations, including known divergences marked with `todo_wine`.

**Important symbols / configuration**
- Helpers:
- `set_output()` sets UTF-8 text + buffer output for a writer.
- `set_input()` sets reader input from in-memory text for copy-node tests.
- `check_output()`, `check_output_buffer()`, `check_output_bin()` assert exact serialized bytes.
- `debugstr_bytes()` renders byte data safely for diagnostics.
- Test harness macros/functions:
- `ok(...)`, `todo_wine ok(...)`, `broken(...)`, `START_TEST(writer)` from `wine/test.h`.
- Major API surfaces exercised:
- Writer lifecycle/properties: `WsCreateWriter`, `WsSetOutput`, `WsSetOutputToBuffer`, `WsGetWriterProperty`, `WsFlushWriter`.
- XML structure: `WsWriteStartElement`, `WsWriteEndElement`, `WsWriteStartAttribute`, `WsWriteText`, `WsWriteNode`, `WsWriteXmlnsAttribute`.
- Typed serialization: `WsWriteType`, `WsWriteValue`, `WsWriteArray`, `WsWriteQualifiedName`, `WsWriteBytes/Chars/CharsUtf8`.
- Buffer/positioning: `WsCreateXmlBuffer`, `WsWriteXmlBuffer`, `WsMoveWriter`, `WsGetWriterPosition`, `WsSetWriterPosition`.
- Reader interop: `WsCopyNode`, `WsReadToStartElement`, `WsGetReaderNode`.
- Encodings/dictionaries:
- Text writer encoding (`WS_XML_WRITER_TEXT_ENCODING`) and binary writer encoding (`WS_XML_WRITER_BINARY_ENCODING`).
- Static/dynamic dictionary handling (`WS_XML_DICTIONARY`, `dynamicStringCallback`).

**Dependencies**
- Platform/system headers: `windows.h`, `rpc.h`, CRT (`stdio.h`, `math.h`, `float.h`).
- Web Services API types/enums from `webservices.h` (writer/reader, type descriptions, field mappings, unions, datetime, namespace/prefix machinery).
- Wine test infra (`wine/test.h`) for assertions and TODO tracking.

**Integration role**
- Acts as a behavioral contract for Wine’s `webservices` writer implementation.
- Guards compatibility for:
- XML writer state transitions and error codes (`E_INVALIDARG`, `WS_E_INVALID_OPERATION`, `WS_E_INVALID_FORMAT`, etc.).
- Serialization semantics for primitive, struct, union, repeating elements, nullable/optional fields, and datetime/double edge cases.
- Binary XML tokenization and dictionary-optimized encoding.
- Reader-writer interop paths (`WsCopyNode`, xml-buffer copy/move/position APIs).
- `todo_wine` marks implementation gaps without turning CI red, guiding incremental parity work.

**Risks / fragile areas highlighted by tests**
- Stateful API ordering is strict; many operations fail unless writer is in the exact correct node/state.
- Floating-point and datetime serialization can vary by architecture/OS/timezone (`todo64`, `broken(...)` branches).
- Namespace/prefix correctness is subtle (scope, duplicates, conflicts, attribute ordering).
- Dictionary callback behavior can mask errors (callback returning `WS_E_OTHER` still leads to fallback encoding paths).
- Binary encoding expected bytes are highly exact; small implementation changes can break many assertions.
- Tests include reused writers with repeated `WsSetOutput*` calls; implementation must reset internal state correctly.

**Study notes**
- Good entry points: `test_WsCreateWriter`, `test_WsSetOutput`, `test_WsWriteStartElement`, `test_WsWriteType`.
- For structured serialization logic, focus on:
- `test_basic_type`, `test_simple_struct_type`, `test_complex_struct_type`, `test_union_type`, `test_repeating_element`, `test_repeating_element_choice`.
- For advanced protocol behavior, focus on:
- `test_binary_encoding`, `test_dictionary`, `test_text_types_binary`, `test_stream_output`.
- `START_TEST(writer)` gives intended execution order and effectively a coverage map of writer features.

