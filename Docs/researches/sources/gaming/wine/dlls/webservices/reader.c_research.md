# Research: sources/gaming/wine/dlls/webservices/reader.c

Source group: `group-019616-0e286a6b06ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/webservices/reader.c`

**Purpose**
- Core implementation of Wine’s `WS_XML_READER` for the `webservices` DLL.
- Parses XML in both text and binary WS encodings, builds/traverses an internal node tree, and exposes Win32 Web Services APIs (`WsReadNode`, `WsReadType`, `WsSetInput`, `WsMoveReader`, etc.).
- Performs typed deserialization from XML text nodes/attributes into WS runtime types (ints, bools, datetime, GUID, strings, bytes, structs, unions, faults).

**Important symbols / configuration**
- `struct reader`: central state (magic guard, lock, read buffer pointers, parser state machine, namespace prefix table, dictionaries, properties, input mode/encoding).
- Reader property system: `reader_props[]` + `prop_*()` (`MAX_DEPTH`, `MAX_ATTRIBUTES`, `MAX_NAMESPACES`, charset, stream quotas, etc.).
- Parser state enum: `READER_STATE_*` drives legal transitions.
- Node model utilities: `alloc_node`, `destroy_nodes`, `dup_tree`, `read_insert_*`, `find_parent`, movement helpers (`move_to_*`).
- Encoding paths:
  - Text XML path (`read_*_text`).
  - Binary XML record path (`read_*_bin`) via `RECORD_*` tags.
- Type conversion pipeline:
  - String parsers (`str_to_int64`, `str_to_double`, `str_to_guid`, `str_to_datetime`, etc.).
  - `read_type_*` handlers per `WS_TYPE`.
  - Mapping/orchestration in `read_type()` for attribute/element/content mapping.
- Input setup:
  - `WsSetInput` for buffer/stream + text/binary encoding.
  - `WsSetInputToBuffer` for `WS_XML_BUFFER`.
  - Charset detection + UTF-16LE to UTF-8 conversion helpers.

**Dependencies**
- Internal Wine headers/utilities: `webservices_private.h`, list helpers (`wine/list.h`), debug macros, XML/dictionary helpers (`alloc_xml_string`, `add_xml_string`, etc.), heap allocators (`ws_alloc`).
- Win32 APIs: critical sections, NLS conversion (`MultiByteToWideChar`, `WideCharToMultiByte`), HRESULT/error codes.
- Binary XML constants/types and WS public API contracts from `webservices.h`.

**Integration role**
- Acts as the read-side engine for SOAP/XML handling in Wine Web Services.
- Consumed by higher-level channel/message code for:
  - Pull-style token navigation.
  - Structured payload deserialization into C structs.
  - Fault parsing (`WS_FAULT_TYPE`) and XML buffer round-tripping (`WsReadXmlBuffer`).

**Risks / limitations visible in code**
- Many explicit `FIXME`/`E_NOTIMPL` paths (e.g., `WsGetXmlAttribute` stub, partial description handling, unsupported mappings/options/types).
- XML name validation is marked incomplete (`read_isnamechar`), so standards compliance may be partial.
- Robustness risks in very large/complex docs: many realloc/growth paths, recursive tree duplication (`dup_tree`), and stateful traversal complexity.
- Some behavior intentionally “quirky” (e.g., empty UTF-8 text buffer pointer handling) and may be compatibility-sensitive.
- Error argument (`WS_ERROR *error`) is often ignored with `FIXME`, so diagnostics may be weaker than native behavior.

**Study notes**
- Read this file as 5 layers: input buffering/charset -> token/node parser -> tree navigation -> typed conversion -> public API wrappers.
- For debugging parse issues, start from `WsSetInput` + `read_node()` dispatch and track `reader->state` + `reader->current`.
- For typed read bugs, follow `WsReadType` -> `read_type` -> specific `read_type_*` -> `text_to_*` / `str_to_*`.
- For binary XML issues, inspect `RECORD_*` switch cases in `read_element_bin`, `read_attribute_bin`, `read_text_bin`.

---

## FILE: `sources/gaming/wine/dlls/webservices/sock.h`

**Purpose**
- Small internal header declaring socket/network helpers used by the webservices transport/channel layer.

**Important symbols / configuration**
- `winsock_init(void)`: Winsock startup/init hook.
- `resolve_hostname(const WCHAR *, USHORT, struct sockaddr *, int *, int)`: hostname/service resolution API.
- `channel_accept_tcp(...)`, `channel_accept_udp(...)`: accept incoming socket connections and bind them to `WS_CHANNEL`.

**Dependencies**
- Includes `ws2tcpip.h` for socket types (`SOCKET`, `sockaddr`, etc.).
- Uses `WS_CHANNEL` type from webservices headers (included transitively elsewhere).

**Integration role**
- Bridge between low-level WinSock sockets and higher-level WS channel objects.
- Supports server-side accept/resolution flow for TCP/UDP transports.

**Risks / study notes**
- Header-only view; behavior, timeouts, security checks, and error mapping are in implementation file(s) not shown here.
- Verify caller-side synchronization/lifetime expectations around `HANDLE` arguments in accept helpers when reviewing implementation.

